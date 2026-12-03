# Distinctness audit (Nov 27): merge-candidate classes. member -> (class representative, rule, one-line verdict). Unlisted rows = own class (keep).
M = {}
def cls(rep, rule, members):
    for n, why in members.items(): M[n] = (rep, rule, why)
cls("drive_to", "a: form / b: parameter / c: constraint", {
    "glide_to": "same BaseAt point goal; holonomic vs diff-drive is the form",
    "fly_to": "same point goal by thrust: form",
    "walk_to": "same point goal by gait: form (planned)",
    "g1_walkto": "legacy G1 re-host of walk_to: form",
    "vertical_climb": "point goal with a speed cap: parameter",
    "fly_through_window": "point goal through an aperture: clearance constraint",
    "trot_to": "walk_to with a dynamic gait: gait parameter (planned)",
    "side_step": "walk_to sideways: direction parameter (planned)",
    "brake_at_mark": "stop at a mark from a gated entry speed: drive_to with an entry-speed condition (parameter)"})
cls("dock", "a: form", {"glide_dock": "same Docked goal, holonomic form"})
cls("park", "a: form", {"glide_park": "same BasePose goal, holonomic form"})
cls("drive_path", "a: form / c: constraint", {
    "glide_path": "same BaseVisited goal, holonomic form", "waypoints": "same BaseVisited goal by thrust",
    "walk_path": "same, by gait (planned)", "orbit": "BaseVisited on a circle: path shape is a parameter",
    "glide_orbit": "circle with the heading coupled to the centre: a heading constraint added to a path (merge with orbit)",
    "drive_through_gates": "waypoint path with tight clearance: constraint",
    "follow_line": "continuous corridor instead of waypoints: path parameterisation"})
cls("climb_ramp", "a: form / c: terrain", {
    "climb_step": "relocate onto higher ground by gait (planned)", "descend_step": "climb_step reversed (planned)",
    "cross_gap": "relocate across a terrain gap (planned)",
    "terrain_follow": "path whose height profile is set by known terrain: terrain constraint (cross-form with climb_ramp)"})
cls("turn_in_place", "a: form", {"glide_turn": "same BaseYaw goal, holonomic", "yaw_turn": "same BaseYaw goal by thrust",
    "turn_on_spot": "same by stepping (planned)"})
cls("crouch", "b: parameter (translation DOF / sign)", {"stand_tall": "crouch with the opposite sign", "com_shift": "same fixed-stance posture regulation, horizontal COM DOF"})
cls("body_tilt", "b: parameter (rotation axis)", {"body_roll": "body_tilt about the roll axis", "body_yaw": "body_tilt about the yaw axis"})
cls("stand_push", "b: disturbance parameter", {"stand_on_slope": "keep standing; the disturbance is an incline", "stand_on_moving": "keep standing; the disturbance is floor motion (planned)"})
cls("recover_push", "a: form", {"g1_push": "legacy G1 push recovery (stance_step)"})
cls("hover", "b: disturbance", {"hover_gust": "hover under a gust"})
cls("land", "b: parameter (target height / motion)", {"perch": "land on a raised platform", "land_moving_pad": "land on a translating pad (moving target)"})
cls("fall_safely", "a: form", {"g1_fall": "legacy G1 fall"})
cls("strike", "a: body part / d: repetition", {"kick_object": "strike with a foot toward a zone", "tap_sequence": "several strikes in order"})
cls("throw_object", "a: form", {"g1_throw": "legacy G1 throw"})
cls("catch_object", "a: form", {"g1_catch": "legacy G1 catch"})
cls("lift_foot", "d: sequencing", {"step_in_place": "lift_foot for each foot in turn (same FeetLifted goal)"})
cls("reach", "a: form / c: constraint", {"reach_around": "reach with an obstacle to clear", "reach_while_moving": "reach with the base joining in (mobile form)",
    "finger_reach": "multi-point reach with fingertips (dex form)"})
cls("push_object", "a: body part / d: repetition", {"foot_push": "push to a target with a foot", "sweep": "push several objects into a zone (repetition)"})
cls("push_with_base", "a: form", {"glide_push": "chassis push, holonomic form", "loco_push": "push while walking (planned)"})
cls("pick_place", "a: form / c: constraint / d: repetition / subset", {
    "sort": "several pick_places", "pick_from_clutter": "pick with neighbours to avoid: clearance constraint",
    "shelf_place": "place under a ceiling (side approach): clearance constraint", "unstack": "pick from the top of a stack",
    "lift_hold": "the grasp-and-lift half of pick_place", "hold_payload": "grasp and hold at a pose: same as lift_hold",
    "g1_place": "legacy G1 place", "legged_pick": "pick_place from a legged base (planned)",
    "fetch": "pick_place with base travel (mobile form)", "deliver": "pick_place with base travel (mobile form)"})
cls("stack", "d: repetition", {"stack_tower": "stack twice"})
cls("hook_pull", "a: tool vs hooked effector", {"tool_pull": "pull an object closer with a held rake: same effect as hook_pull with a tool instead of a hook"})
cls("topple", "b: end angle of the same edge pivot", {"flip_object": "edge pivot pushed to 180 deg against a stop", "pivot_object": "edge pivot stopped leaning on a wall"})
cls("bimanual_lift", "subset", {"bimanual_carry": "bimanual_lift plus translation"})
cls("press", "a: form", {"finger_press": "fingertip form (dex)"})
cls("wipe", "b: path parameter", {"draw_line": "sliding force band along a set line instead of a distance"})
cls("carry_payload", "a: form", {"carry_load": "legged form (planned)", "g1_carry": "legacy G1 form"})
cls("open_door", "d: composition", {"legged_open_door": "open_door then walk through (planned)"})
cls("power_grasp", "a: form / b: load", {"tool_grip": "power grasp under a tool load", "g1_wrap": "legacy G1 wrap"})
cls("finger_gait", "b: mechanism of the same in-hand reorientation", {"in_hand_roll": "in-hand reorientation by rolling"})
cls("track_point", "a: level? NO - kept separate from track_target (effector vs base)", {})
WEAK = {  # kept, but the distinction is arguable
    "body_track": "COM-height trajectory tracking vs crouch's setpoint: tracking vs regulation is the only difference (same DOF, same contacts)",
    "face_target": "heading tracking vs track_point's position tracking: orientation vs position reference; same thrust, no contact",
    "square_to_wall": "end state is a contact-fixed yaw (face flush to a fence), not a position: push_object leaves yaw free; but it is a push to a wall",
    "slide_to_edge": "sliding (top contact) to an overhang that enables a grasp; a skeptic reads push_object to an edge target",
    "turn_lever": "same hinged-mechanism JointRotated effect as open_door; contact mode push vs grasp",
    "slide_rail": "same JointTranslated effect as open_drawer; contact mode push vs grasp",
    "push_wall": "sustained force by the whole aerial body vs press by an effector (base vs effector level)",
    "bimanual_rotate": "reorient (yaw) a two-arm-held object vs relocate it (bimanual_lift/carry); same squeeze contacts",
    "track_target": "effector tracking vs track_point base tracking: same tracking goal, different level",
}
# moderate tier: only form / body-part re-hosts (a), legacy G1 re-hosts and pure repetition / composition (d) are merged
MODERATE = {"glide_to", "fly_to", "walk_to", "g1_walkto", "trot_to", "glide_dock", "glide_park", "glide_path", "waypoints", "walk_path",
            "glide_turn", "yaw_turn", "turn_on_spot", "g1_push", "g1_fall", "g1_throw", "g1_catch", "kick_object", "reach_while_moving",
            "finger_reach", "foot_push", "glide_push", "loco_push", "g1_place", "legged_pick", "fetch", "deliver", "tool_pull", "finger_press",
            "carry_load", "g1_carry", "g1_wrap", "tap_sequence", "step_in_place", "sweep", "sort", "stack_tower", "legged_open_door"}
