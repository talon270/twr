//! PLAN-cancel-takeoff.md: H during a take-off roll cancels it. Below the
//! V1 stand-in the aircraft brakes to a stop on the runway, keeps it
//! occupied, leaves no phantom wake, and T taxis it off; above the cut-off
//! the pilot continues.

use twr_sim::aircraft::{CANCEL_MAX_MDM_PER_TICK, LAND_DECEL_MDM, MDM_PER_M, ROTATE_MDM_PER_TICK};
use twr_sim::airport::EdgeKind;
use twr_sim::conflict::on_runway;
use twr_sim::radio;
use twr_sim::scenario::entry;
use twr_sim::{Phase, Rule, Wake, World};

fn empty() -> World {
    let mut w = World::new(1);
    w.aircraft.clear();
    w
}

fn until(w: &mut World, max: u32, done: impl Fn(&World) -> bool) -> u32 {
    for t in 0..max {
        if done(w) {
            return t;
        }
        w.step_ticks(1);
    }
    panic!("not done after {max} ticks; incidents {:?}", w.monitor.incidents);
}

fn on_rwy(w: &World, i: usize) -> bool {
    on_runway(&w.aircraft[i], &w.airport, &w.graph).is_some()
}

/// DEP lined up on 29L from the full length, rolled to `speed`, then H.
/// Returns the world, DEP's index, and where it was when H was pressed.
fn cancelled_at(speed: u64) -> (World, usize, u64) {
    let mut w = empty();
    let d = w.add_lined_up("DEP", Wake::M, entry(&w, "29L", true).unwrap()).unwrap();
    w.takeoff(d).unwrap();
    until(&mut w, 2_000, |w| w.aircraft[d].speed_mdm >= speed);
    let at = w.aircraft[d].pos_mdm;
    w.hold(d).unwrap();
    (w, d, at)
}

#[test]
fn a_cancel_below_the_cut_off_stops_on_the_runway() {
    let (mut w, d, at) = cancelled_at(ROTATE_MDM_PER_TICK / 2);
    let v = w.aircraft[d].speed_mdm;
    assert_eq!(w.aircraft[d].phase, Phase::RejectedRoll("29L".into()));
    assert!(w.monitor.departures.iter().all(|x| x.callsign != "DEP"), "no departure record left to predict a lift-off");
    let t = until(&mut w, 5_000, |w| w.aircraft[d].speed_mdm == 0);
    let stop = w.aircraft[d].pos_mdm - at;
    // v^2 / 2d, give or take one tick of travel at the start.
    let want = v * v / (2 * LAND_DECEL_MDM);
    assert!(stop.abs_diff(want) <= v, "stopped {} m past H, expected about {} m", stop / MDM_PER_M, want / MDM_PER_M);
    assert_eq!(w.aircraft[d].phase, Phase::RejectedRoll("29L".into()), "stays rejected at rest");
    assert!(on_rwy(&w, d), "stopped on its run, still on the runway");
    let pos = w.aircraft[d].pos_mdm;
    w.step_ticks(2_000);
    assert_eq!(w.aircraft[d].pos_mdm, pos, "stays put until T");
    println!("cancel at {} m/s: {} ticks, {} m to stop", v * 20 / MDM_PER_M, t, stop / MDM_PER_M);
}

#[test]
fn above_the_cut_off_the_pilot_continues() {
    let mut w = empty();
    let d = w.add_lined_up("DEP", Wake::M, entry(&w, "29L", true).unwrap()).unwrap();
    w.takeoff(d).unwrap();
    until(&mut w, 2_000, |w| w.aircraft[d].speed_mdm > CANCEL_MAX_MDM_PER_TICK);
    let e = w.hold(d).unwrap_err();
    assert!(e.contains("too fast to stop") && e.contains("continuing"), "{e}");
    assert!(!w.verbs(d).contains(&'H'), "no H hint past the cut-off");
    until(&mut w, 5_000, |w| matches!(w.aircraft[d].phase, Phase::Departed(_)));
}

#[test]
fn a_stopped_rejected_aircraft_is_an_occupant_for_a_landing() {
    let (mut w, d, _) = cancelled_at(ROTATE_MDM_PER_TICK / 2);
    until(&mut w, 5_000, |w| w.aircraft[d].speed_mdm == 0);
    let a = w.spawn_arrival("ARR", Wake::M, "29L").unwrap();
    w.aircraft[a].pilot_ga = None;
    w.aircraft[a].cleared_to_land = true;
    w.aircraft[a].air_mdm = -(twr_sim::aircraft::LAND_MDM_PER_TICK as i64);
    w.step_ticks(1);
    let rules: Vec<Rule> = w.monitor.incidents.iter().map(|i| i.rule).collect();
    assert_eq!(rules, [Rule::Occupied], "{:?}", w.monitor.incidents);
    assert!(w.monitor.incidents[0].text.contains("DEP"), "{}", w.monitor.incidents[0].text);
}

/// The first stand T can reach from where DEP stopped, with its route.
fn taxi_off(w: &mut World, d: usize) -> u32 {
    let stands: Vec<u32> = w.airport.stands.iter().map(|s| s.node).collect();
    for to in stands {
        if let Some(r) = w.plan(d, to, &[], &[])
            && w.taxi(d, r).is_ok()
        {
            return to;
        }
    }
    panic!("no stand reachable from the stop");
}

#[test]
fn t_waits_for_the_stop_then_taxis_it_off_and_frees_the_runway() {
    let (mut w, d, _) = cancelled_at(ROTATE_MDM_PER_TICK / 2);
    assert!(!w.verbs(d).contains(&'T'), "no T while braking");
    assert!(!w.requesting(d), "braking is not a request");
    let any = w.airport.stands[0].node;
    if let Some(r) = w.plan(d, any, &[], &[]) {
        assert!(w.taxi(d, r).unwrap_err().contains("still braking"));
    }
    until(&mut w, 5_000, |w| w.aircraft[d].speed_mdm == 0);
    assert!(w.verbs(d).contains(&'T'), "T once stopped: {:?}", w.verbs(d));
    assert!(w.requesting(d), "stopped on the runway, it asks for T");
    taxi_off(&mut w, d);
    let x = w.aircraft[d].exit.clone().expect("a vacate point");
    assert!(on_rwy(&w, d), "still on the runway until the vacate point");
    // Occupied up to the vacate point, free after it.
    until(&mut w, 20_000, |w| w.aircraft[d].pos_mdm >= x.vacate_mdm);
    assert!(!on_rwy(&w, d), "off the runway past the vacate point");
    let k = w.aircraft[d].route.nodes.iter().position(|&n| n == x.node).unwrap();
    let off = &w.aircraft[d].route.edges[k];
    assert_ne!(w.airport.edges[*off as usize].kind, EdgeKind::Runway, "the edge after the last runway node is a taxiway");
    // On to the stand, or held short of the next runway on the way (29R
    // lies between 29L and most stands); never short of 29L again.
    until(&mut w, 200_000, |w| matches!(w.aircraft[d].phase, Phase::OnStand | Phase::Holding | Phase::HoldShort(_)));
    if let Phase::HoldShort(r) = &w.aircraft[d].phase {
        assert!(!r.contains("29L"), "held short of the runway it just left: {r}");
    }
    assert!(w.monitor.incidents.is_empty(), "{:?}", w.monitor.incidents);
}

#[test]
fn the_next_departure_is_not_held_for_a_phantom_wake() {
    // Control: a heavy rolling on 29L holds a light lined up behind it on
    // 29L, through the predicted lift-off. Same set-up, cancelled: no wait.
    for cancel in [false, true] {
        let mut w = empty();
        let d = w.add_lined_up("DEP", Wake::H, entry(&w, "29L", true).unwrap()).unwrap();
        w.takeoff(d).unwrap();
        w.step_ticks(100);
        if cancel {
            w.hold(d).unwrap();
        }
        let n = w.add_lined_up("NXT", Wake::L, entry(&w, "29L", false).unwrap()).unwrap();
        let wait = w.wake_wait(n);
        if cancel {
            assert_eq!(wait, None, "no wake from a cancelled roll");
        } else {
            assert!(wait.as_ref().is_some_and(|(_, who)| who == "DEP"), "control: a rolling heavy binds {wait:?}");
        }
    }
}

#[test]
fn the_radio_offers_cancel_only_during_the_roll() {
    let mut w = empty();
    let d = w.add_lined_up("DEP", Wake::M, entry(&w, "29L", true).unwrap()).unwrap();
    let before = radio::next_tokens(&w, "DEP ");
    assert!(!before.iter().any(|t| t == "CANCEL"), "lined up: no CANCEL offered {before:?}");
    assert!(radio::parse(&w, "DEP CANCEL TAKEOFF").unwrap_err().contains("not rolling"));
    w.takeoff(d).unwrap();
    w.step_ticks(20);
    let rolling = radio::next_tokens(&w, "DEP ");
    assert!(rolling.iter().any(|t| t == "CANCEL") && !rolling.iter().any(|t| t == "HOLD"), "rolling: {rolling:?}");
    assert_eq!(radio::parse(&w, "DEP CANCEL TAKEOFF").unwrap(), (d, 'H'));
    let (i, k) = radio::parse(&w, "DEP CANCEL TAKEOFF").unwrap();
    assert_eq!(k, 'H');
    w.hold(i).unwrap();
    assert!(matches!(w.aircraft[d].phase, Phase::RejectedRoll(_)));
}

#[test]
fn two_runs_of_one_cancel_match() {
    let run = || {
        let (mut w, d, _) = cancelled_at(ROTATE_MDM_PER_TICK / 3);
        until(&mut w, 5_000, |w| w.aircraft[d].speed_mdm == 0);
        (w.tick, w.aircraft[d].pos_mdm)
    };
    assert_eq!(run(), run());
}

