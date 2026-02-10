from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1000",
	varin= [['switch_on', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "CheckBrk0Respawn",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DamageFloorHit",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_BEGIN",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_TEST",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LP_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJ_SET_CHR_POS",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "OnMoveInterrupt_RASHKAR_ANNIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OnMoveResume_RASHKAR_ANNIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "Shop_RENNE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ShortMoveTest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ShortWalkTestWork",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_BEGIN_CAM",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TALK_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "TK_ANNIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_HARRY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_HARRY_MARK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MARK",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_PAULETTE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_PEOPLE000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_RASHKAR",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_RENNE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Test",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_YUME",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_AGNES",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_AIDA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ANNIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_PAULETTE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_PEOPLE000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_RASHKAR",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_RENNE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_RION",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_RIXIA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_VEHICLE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_VIOLA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_YUME",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMoveCar",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMoveCarInterrupt",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TransitionARTest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TurnWalkTest",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TurnWalkTestWork",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "begin_async",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_start",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat_chr2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_clone_and_attach",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_load_model",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_to_map_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_add",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_reset",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_is_armed",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_replace_material",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to_path",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), INT(1), INT(0), FLOAT(3.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_release_replace_material",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_dynamic_bone",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_check_function",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_dynamic_bone_move_sensitivity",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_end_turn",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_interrupt_callback",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_sensor",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_replace_material_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_stand_type",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_wind_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_setup_vehicle",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_start_eye_dart",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_get",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_eye_dart",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "end_async",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_in",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_out",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_event_box_set_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_group_reset_noload",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_mons_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_reset_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_damage_gimmick",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_pos",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_rot",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_break_obj_arts_attr",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_heal_obj",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_lookpoint_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_particle_fog_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "math_cos",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "math_sin",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_additem",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_close",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_create",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(32)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_get_cursor_pos",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_is_canceled",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_open",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(1), ''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "menu_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_transition_ar",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_intensity",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_zoc_filter_set_radius_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "talk_entry",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x7424
    set_current_function("flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions flag

    Command("Cmd_system_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7436
    set_current_function("set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_flag

    Command("Cmd_system_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x744c
    set_current_function("wait_terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_terminate

    Command("Cmd_system_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7467
    set_current_function("wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait

    Command("Cmd_system_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x747d
    set_current_function("chr_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pos

    Command("Cmd_characters_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x74a7
    set_current_function("chr_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_flag

    Command("Cmd_characters_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x74c2
    set_current_function("chr_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_flag

    Command("Cmd_characters_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x74dd
    set_current_function("chr_look_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_chr

    Command("Cmd_characters_05", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x74fd
    set_current_function("chr_move_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to

    Command("Cmd_characters_09", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7531
    set_current_function("chr_wait_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_move

    Command("Cmd_characters_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7547
    set_current_function("chr_stop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_move

    Command("Cmd_characters_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7562
    set_current_function("chr_set_move_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_easing

    Command("Cmd_characters_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7582
    set_current_function("chr_turn_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to

    Command("Cmd_characters_0E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x75ac
    set_current_function("chr_turn_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_chr

    Command("Cmd_characters_0F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x75d6
    set_current_function("chr_wait_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn

    Command("Cmd_characters_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x75ec
    set_current_function("chr_curve_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_reset

    Command("Cmd_characters_11", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7602
    set_current_function("chr_curve_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_add

    Command("Cmd_characters_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7627
    set_current_function("chr_curve_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_to

    Command("Cmd_characters_13", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x764c
    set_current_function("chr_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_alpha

    Command("Cmd_characters_15", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7671
    set_current_function("camera_rotate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate

    Command("Cmd_camera_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x76a0
    set_current_function("camera_distance")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_distance

    Command("Cmd_camera_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x76c5
    set_current_function("camera_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_wait

    Command("Cmd_camera_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x76e0
    set_current_function("fade_in")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_in

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7705
    set_current_function("fade_out")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_out

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x772a
    set_current_function("fade_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_wait

    Command("Cmd_unknown_1_event_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7740
    set_current_function("mes_message_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_message_close

    Command("Cmd_text_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x775b
    set_current_function("wait_prompt")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions wait_prompt

    Command("Cmd_text_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7768
    set_current_function("begin_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions begin_async

    Command("Cmd_system_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x777e
    set_current_function("end_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions end_async

    Command("Cmd_system_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x778b
    set_current_function("math_sin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions math_sin

    Command("Cmd_system_14", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x779d
    set_current_function("math_cos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions math_cos

    Command("Cmd_system_15", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x77af
    set_current_function("map_load_npc_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_npc_table

    Command("Cmd_map_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x77c5
    set_current_function("map_load_mons_table")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_load_mons_table

    Command("Cmd_map_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x77db
    set_current_function("map_event_box_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_event_box_set_enable

    Command("Cmd_map_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x77f6
    set_current_function("map_obj_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_play_animeclip

    Command("Cmd_map_15", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7820
    set_current_function("map_obj_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_alpha

    Command("Cmd_map_19", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7845
    set_current_function("map_obj_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(35), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_flag

    Command("Cmd_map_23", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7860
    set_current_function("map_obj_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(36), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_reset_flag

    Command("Cmd_map_24", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x787b
    set_current_function("map_obj_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_pos

    Command("Cmd_map_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x78a0
    set_current_function("map_obj_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_rot

    Command("Cmd_map_26", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x78c5
    set_current_function("map_group_reset_noload")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(48), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_group_reset_noload

    Command("Cmd_map_30", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x78db
    set_current_function("map_set_heal_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(52), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_heal_obj

    Command("Cmd_map_34", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7900
    set_current_function("map_set_particle_fog_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(53), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_enable

    Command("Cmd_map_35", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x791b
    set_current_function("map_set_particle_fog_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(54), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_particle_fog_alpha

    Command("Cmd_map_36", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7940
    set_current_function("map_set_lookpoint_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_lookpoint_enable

    Command("Cmd_map_48", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x795b
    set_current_function("map_obj_set_damage_gimmick")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(96), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_damage_gimmick

    Command("Cmd_map_60", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7985
    set_current_function("map_set_break_obj_arts_attr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_break_obj_arts_attr

    Command("Cmd_map_62", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x79a0
    set_current_function("chr_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create

    Command("Cmd_characters_1C", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x79c5
    set_current_function("chr_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_release

    Command("Cmd_characters_1D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x79db
    set_current_function("chr_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_info

    Command("Cmd_characters_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x79f2
    set_current_function("chr_move_to_chr_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(68), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_chr_pos

    Command("Cmd_characters_44", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a2b
    set_current_function("chr_stop_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(69), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_turn

    Command("Cmd_characters_45", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a41
    set_current_function("chr_attach_load_model")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_load_model

    Command("Cmd_characters_48", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a66
    set_current_function("chr_attach_clone_and_attach")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(207), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_clone_and_attach

    Command("Cmd_characters_CF", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7a8c
    set_current_function("chr_reset_dynamic_bone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(97), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_dynamic_bone

    Command("Cmd_characters_61", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7aac
    set_current_function("chr_set_dynamic_bone_move_sensitivity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_move_sensitivity

    Command("Cmd_characters_62", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ac7
    set_current_function("chr_set_talk_event")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_talk_event

    Command("Cmd_characters_6C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ae2
    set_current_function("chr_set_display_name")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(120), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_display_name

    Command("Cmd_characters_78", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7afd
    set_current_function("chr_move_to_path")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(136), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_path

    Command("Cmd_characters_88", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b36
    set_current_function("chr_set_move_sensor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(143), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_sensor

    Command("Cmd_characters_8F", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b74
    set_current_function("chr_set_stand_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(144), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stand_type

    Command("Cmd_characters_90", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b99
    set_current_function("chr_is_armed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_armed

    Command("Cmd_characters_9F", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bab
    set_current_function("chr_attach_to_map_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(160), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_to_map_obj

    Command("Cmd_characters_A0", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bd6
    set_current_function("chr_set_wind_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(162), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_wind_influence

    Command("Cmd_characters_A2", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7bfb
    set_current_function("chr_set_move_end_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_end_turn

    Command("Cmd_characters_A4", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7c25
    set_current_function("chr_set_check_function")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(170), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_check_function

    Command("Cmd_characters_AA", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7c4b
    set_current_function("chr_load_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(172), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_load_replace_material

    Command("Cmd_characters_AC", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7c6b
    set_current_function("chr_release_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_release_replace_material

    Command("Cmd_characters_AD", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7c86
    set_current_function("chr_set_replace_material_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(174), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_replace_material_enable

    Command("Cmd_characters_AE", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ca6
    set_current_function("chr_setup_vehicle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(184), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_setup_vehicle

    Command("Cmd_characters_B8", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7cc6
    set_current_function("chr_set_move_interrupt_callback")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(189), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_interrupt_callback

    Command("Cmd_characters_BD", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ce6
    set_current_function("chr_start_eye_dart")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(190), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_start_eye_dart

    Command("Cmd_characters_BE", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d10
    set_current_function("chr_stop_eye_dart")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(190), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions chr_stop_eye_dart

    Command("Cmd_characters_BE", [LoadVar("PARAM_0"), INT(0), INT(0), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d3e
    set_current_function("chr_status_get")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_get

    Command("Cmd_battlestatus_1F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d55
    set_current_function("camera_lookat_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr

    Command("Cmd_camera_0F", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d8e
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7dc7
    set_current_function("camera_rotate_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate_chr

    Command("Cmd_camera_11", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7dfb
    set_current_function("btl_start")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_start

    Command("Cmd_btl_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e1b
    set_current_function("TALK_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN

    CallFunctionFromAnotherScript("system", "OnTalkBegin", [LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e45
    set_current_function("TALK_BEGIN_CAM")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkBeginCam', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TALK_BEGIN_CAM

    CallFunctionFromAnotherScript("system", "OnTalkBeginCam", [LoadVar("PARAM_2"), INT(0), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e74
    set_current_function("TALK_END")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEndCam', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnTalkEnd', UNDEF(0x0)],
    )

#Instructions TALK_END

    CallFunction("event_get_mode", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(3)))
    CallFunctionFromAnotherScript("system", "OnTalkEndCam", [])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunctionFromAnotherScript("system", "OnTalkEnd", [])

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ebd
    set_current_function("LP_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0)],
    )

#Instructions LP_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ed5
    set_current_function("LP_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0)],
    )

#Instructions LP_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7eed
    set_current_function("EVENT_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_BEGIN

    CallFunctionFromAnotherScript("system", "OnEventBegin", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f0c
    set_current_function("EVENT_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions EVENT_END

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f33
    set_current_function("talk_entry")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions talk_entry

    Command("Cmd_event_1F", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f53
    set_current_function("event_get_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

#Instructions event_get_mode

    Command("Cmd_event_19", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f5c
    set_current_function("menu_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_create

    Command("Cmd_menu_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f81
    set_current_function("menu_additem")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_additem

    Command("AddItemToMenu", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7fa1
    set_current_function("menu_open")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_open

    Command("OpenMenu", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7fcb
    set_current_function("menu_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_close

    Command("CloseMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7fe1
    set_current_function("menu_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_wait

    Command("Cmd_menu_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7ff3
    set_current_function("menu_is_canceled")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_is_canceled

    Command("Cmd_menu_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8005
    set_current_function("menu_get_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_get_cursor_pos

    Command("Cmd_menu_08", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8017
    set_current_function("SOUND_PLAY_BGM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'sound.PlayBGM', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SOUND_PLAY_BGM

    Command("Cmd_system_03", [INT(65535), LoadVar("PARAM_0"), 'sound.PlayBGM', LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8057
    set_current_function("screen_dof_set_focus_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_range

    Command("Cmd_unknown_8_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x807c
    set_current_function("screen_transition_ar")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_transition_ar

    Command("Cmd_Auto_Fix_19_27", [LoadVar("PARAM_21"), LoadVar("PARAM_20"), LoadVar("PARAM_19"), LoadVar("PARAM_18"), LoadVar("PARAM_17"), LoadVar("PARAM_16"), LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_22", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x80fb
    set_current_function("screen_zoc_filter_set_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_param

    Command("Cmd_Auto_Fix_19_28", [LoadVar("PARAM_22"), LoadVar("PARAM_21"), LoadVar("PARAM_20"), LoadVar("PARAM_19"), LoadVar("PARAM_18"), LoadVar("PARAM_17"), LoadVar("PARAM_16"), LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_23", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x817f
    set_current_function("screen_zoc_filter_set_intensity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_intensity

    Command("Cmd_Auto_Fix_19_29", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x819f
    set_current_function("screen_zoc_filter_set_radius_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_zoc_filter_set_radius_ratio

    Command("Cmd_Auto_Fix_19_30", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x81bf
    set_current_function("OBJ_SET_CHR_POS")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions OBJ_SET_CHR_POS

    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(3)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("PARAM_0"), INT(9)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("map_obj_set_pos", [LoadVar("PARAM_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4")])
    CallFunction("map_obj_set_rot", [LoadVar("PARAM_1"), INT(0), LoadVar("VAR_5"), INT(0)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82ae
    set_current_function("Init")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['t_npc_a1000', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1000', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_a1000'])
    CallFunction("map_load_mons_table", ['t_mon_a1000'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x82e1
    set_current_function("Reinit")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'vcar020c', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'Mr. Test.', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.925998687744141), UNDEF(0x0), FLOAT(183.1529541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'a1000.TK_Test', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = ['Day', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = ['HealObj', UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['EVENT_TEST', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = ['damage_obj', UNDEF(0x0), INT(1200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'map.DamageFloorHit', UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = ['QuickArtsSwitch', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'a1000です')
    POP2(1)
    CallFunction("chr_create", [INT(40000), 'vcar020c', '', INT(0)])
    Command("Cmd_system_03", [INT(40000), INT(0), 'TestMoveCar'])
    CallFunction("chr_create", [INT(40001), 'chr9990', '', INT(0)])
    CallFunction("chr_set_display_name", [INT(40001), 'Sr. Teste.'])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(-1.0), FLOAT(0.0), FLOAT(6.925998687744141), FLOAT(183.1529541015625)])
    CallFunction("chr_set_talk_event", [INT(40001), 'a1000.TK_Test'])
    CallFunction("map_group_reset_noload", ['Day'])
    CallFunction("map_set_heal_obj", ['HealObj', INT(0), INT(150), INT(5)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch', INT(1)])
    CallFunction("map_event_box_set_enable", ['EVENT_TEST', INT(1)])
    CallFunction("map_obj_set_damage_gimmick", ['damage_obj', INT(1200), FLOAT(1.0), 'map.DamageFloorHit', INT(-1)])
    CallFunction("map_set_break_obj_arts_attr", ['QuickArtsSwitch', INT(2)])
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x848f
    set_current_function("TK_npc_setting_AIDA")
    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = ['pfog', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = ['pfog', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = ['pfog', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = ['pfog', UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(3.109999656677246), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.56399917602539), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(2.753999710083008), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(14.643997192382812), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(7.3079986572265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(20), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = ['pfog', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(9.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_AIDA


    Label("Loc_5")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("chr_is_armed", [INT(65534)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    Command("SetAnimation", [INT(65534), INT(1), 'AniDetachWeapon'])
    CallFunction("map_set_particle_fog_enable", ['pfog', INT(0)])
    JUMP('Loc_4')

    Label("Loc_3")

    Command("SetAnimation", [INT(65534), INT(1), 'AniEvArmed'])
    CallFunction("map_set_particle_fog_enable", ['pfog', INT(1)])
    CallFunction("map_set_particle_fog_alpha", ['pfog', INT(0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_particle_fog_alpha", ['pfog', INT(1), INT(5), INT(3)])

    Label("Loc_4")

    CallFunction("wait_terminate", [INT(65534), INT(1)])
    CallFunction("chr_curve_reset", [INT(65534)])
    CallFunction("chr_curve_add", [INT(65534), FLOAT(3.109999656677246), FLOAT(0.0), FLOAT(8.56399917602539)])
    CallFunction("chr_curve_add", [INT(65534), FLOAT(2.753999710083008), FLOAT(0.0), FLOAT(14.643997192382812)])
    CallFunction("chr_curve_add", [INT(65534), FLOAT(7.3079986572265625), FLOAT(0.0), FLOAT(13.299999237060547)])
    CallFunction("chr_curve_to", [INT(65534), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_move_end_turn", [INT(65534), INT(20), INT(200), INT(3), INT(1)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_move_to", [INT(65534), FLOAT(8.0), FLOAT(0.0), FLOAT(13.0), FLOAT(1.0), INT(2), INT(0)])
    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("map_set_particle_fog_alpha", ['pfog', INT(0), INT(1), INT(3)])
    CallFunction("chr_curve_reset", [INT(65534)])
    CallFunction("chr_curve_add", [INT(65534), FLOAT(9.0), FLOAT(0.0), FLOAT(13.0)])
    CallFunction("chr_curve_to", [INT(65534), INT(5), INT(3), INT(0)])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to_chr", [INT(65534), INT(65533), INT(180), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    JUMP('Loc_5')

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x881a
    set_current_function("TK_npc_setting_RIXIA")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'tram', UNDEF(0x0), 'chara_attach', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_RIXIA

    CallFunction("chr_attach_to_map_obj", [INT(65534), 'tram', 'chara_attach', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [INT(65534), FLOAT(0.0)])
    CallFunction("chr_set_wind_influence", [INT(65534), FLOAT(0.0), FLOAT(0.0), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8898
    set_current_function("TK_npc_setting_AGNES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.6510000228881836), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(26.308998107910156), UNDEF(0x0), FLOAT(74.19097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAkireLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.429999828338623), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(29.566993713378906), UNDEF(0x0), FLOAT(352.6209716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_AGNES


    Label("Loc_7")

    JumpWhenFalse("Loc_6", INT(1))
    Command("SetAnimation", [INT(65534), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(65534), FLOAT(1.6510000228881836), FLOAT(-0.0), FLOAT(26.308998107910156), FLOAT(74.19097900390625)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(10), INT(1)])
    CallFunction("wait", [INT(2)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvAkireLoop', INT(0)])
    CallFunction("chr_set_pos", [INT(65534), FLOAT(1.429999828338623), FLOAT(0.0), FLOAT(29.566993713378906), FLOAT(352.6209716796875)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(10), INT(1)])
    CallFunction("wait", [INT(2)])
    JUMP('Loc_7')

    Label("Loc_6")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x89b3
    set_current_function("TK_npc_setting_RION")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-120), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_RION


    Label("Loc_9")

    JumpWhenFalse("Loc_8", INT(1))
    CallFunction("chr_turn_to", [INT(65534), INT(30), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(65534), INT(90), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(65534), INT(120), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(65534), INT(-30), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(65534), INT(-90), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(65534), INT(-120), FLOAT(170.0), INT(32), INT(3)])
    CallFunction("chr_wait_turn", [INT(65534)])
    CallFunction("wait", [INT(1)])
    JUMP('Loc_9')

    Label("Loc_8")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8bd6
    set_current_function("TK_npc_setting_PAULETTE")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_PAULETTE

    CallFunction("chr_look_chr", [INT(65534), INT(116), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c00
    set_current_function("TK_npc_setting_YUME")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), 'equ0146', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1000), UNDEF(0x0), 'Hand', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['npc_setting.npc_free_move_pos', UNDEF(0x0), FLOAT(26.717994689941406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(23.784996032714844), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_YUME

    CallFunction("chr_attach_load_model", [INT(65534), INT(0), 'equ0146', INT(0)])
    CallFunction("chr_attach_clone_and_attach", [INT(65534), INT(0), INT(1000), 'Hand', 'hold'])
    CallFunctionFromAnotherScript("npc_setting", "npc_free_move_pos", [FLOAT(26.717994689941406), FLOAT(0.0), FLOAT(23.784996032714844), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c84
    set_current_function("TK_npc_setting_RENNE")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'map.Shop_RENNE', UNDEF(0x0), '調べる', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_RENNE

    CallFunction("chr_set_check_function", [INT(65534), 'map.Shop_RENNE', '調べる'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWait'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8cc6
    set_current_function("TK_npc_setting_PEOPLE000")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = ['OB_Isu00', UNDEF(0x0), INT(65534), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_PEOPLE000

    CallFunction("OBJ_SET_CHR_POS", ['OB_Isu00', INT(65534)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8cea
    set_current_function("TK_npc_setting_RASHKAR")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'map.OnMoveInterrupt_RASHKAR_ANNIE', UNDEF(0x0), 'map.OnMoveResume_RASHKAR_ANNIE', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Path3', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1048576), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_RASHKAR

    CallFunction("OnMoveResume_RASHKAR_ANNIE", [])

    Label("Loc_11")

    JumpWhenFalse("Loc_10", INT(1))
    CallFunction("chr_set_move_interrupt_callback", [INT(65534), 'map.OnMoveInterrupt_RASHKAR_ANNIE', 'map.OnMoveResume_RASHKAR_ANNIE'])
    CallFunction("chr_move_to_path", [INT(65534), 'Path3', FLOAT(0.7999999523162842), FLOAT(0.0), INT(1), INT(1048576), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("chr_wait_move", [INT(65534)])
    JUMP('Loc_11')

    Label("Loc_10")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d87
    set_current_function("TK_npc_setting_ANNIE")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'map.OnMoveInterrupt_RASHKAR_ANNIE', UNDEF(0x0), 'map.OnMoveResume_RASHKAR_ANNIE', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11018), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions TK_npc_setting_ANNIE

    CallFunction("OnMoveResume_RASHKAR_ANNIE", [])
    CallFunction("chr_set_move_interrupt_callback", [INT(65534), 'map.OnMoveInterrupt_RASHKAR_ANNIE', 'map.OnMoveResume_RASHKAR_ANNIE'])
    CallFunction("chr_move_to_chr_pos", [INT(65534), INT(11018), FLOAT(0.5999999046325684), FLOAT(0.0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(6), or1(INT(524288), INT(1048576))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e06
    set_current_function("OnMoveInterrupt_RASHKAR_ANNIE")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

#Instructions OnMoveInterrupt_RASHKAR_ANNIE

    CallFunction("chr_set_flag", [INT(65534), INT(256)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8e2a
    set_current_function("OnMoveResume_RASHKAR_ANNIE")
    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11015), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(11015), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions OnMoveResume_RASHKAR_ANNIE

    CallFunction("chr_reset_flag", [INT(65534), INT(256)])
    CallFunction("chr_info", [INT(65534), INT(0)])
    JumpWhenFalse("Loc_12", equal(LoadResult(0), INT(11015)))
    CallFunction("chr_look_chr", [INT(65534), INT(11018), FLOAT(0.5)])
    JUMP('Loc_13')

    Label("Loc_12")

    CallFunction("chr_look_chr", [INT(65534), INT(11015), FLOAT(0.5)])

    Label("Loc_13")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8ebe
    set_current_function("TK_npc_setting_VIOLA")
    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0), 'fc_chr5301_00', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0), 'fc_chr5301_00', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_VIOLA


    Label("Loc_15")

    JumpWhenFalse("Loc_14", INT(1))
    CallFunction("wait", [INT(1)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_load_replace_material", [INT(65534), INT(10), 'fc_chr5301_00'])
    CallFunction("end_async", [])
    CallFunction("chr_set_replace_material_enable", [INT(65534), INT(10), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_release_replace_material", [INT(65534), INT(10)])
    CallFunction("wait", [INT(1)])
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_load_replace_material", [INT(65534), INT(10), 'fc_chr5301_00'])
    CallFunction("end_async", [])
    CallFunction("chr_set_replace_material_enable", [INT(65534), INT(10), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_alpha", [INT(65534), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_release_replace_material", [INT(65534), INT(10)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_alpha", [INT(65534), INT(1), FLOAT(0.0), INT(0)])
    JUMP('Loc_15')

    Label("Loc_14")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9090
    set_current_function("TK_npc_setting_VEHICLE")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions TK_npc_setting_VEHICLE

    CallFunction("chr_setup_vehicle", [INT(65534), INT(65535), or1(INT(1), INT(2))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x90c1
    set_current_function("TK_PAULETTE")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0002999999560415745), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<k>Oh, you used the topic? ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Ummm...great!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<k>Oh, what do you want with my aunt? ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hmmm...', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<k>Sounds like a lot of childcare.', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_PAULETTE

    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    CallFunction("chr_start_eye_dart", [INT(65534), FLOAT(0.0002999999560415745), FLOAT(9.999997564591467e-05), FLOAT(0.04999999701976776), FLOAT(0.07999998331069946)])
    JumpWhenFalse("Loc_16", equal(LoadVar("PARAM_0"), INT(1)))
    Command("Cmd_text_06", [INT(65534), '<k>Ah, você usou o tópico? ', INT(10), 'Hmm... ótimo!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_17')

    Label("Loc_16")

    Command("Cmd_text_06", [INT(65534), '<k>Ah, o que você quer com a minha tia? ', INT(10), 'Hmm...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<k>Parece muita babá de criança.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_stop_eye_dart", [INT(65534)])

    Label("Loc_17")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x91cf
    set_current_function("TK_YUME")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Which songs would you like to hear?', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Enjoyable Subway Commute', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dungeon_M1', UNDEF(0x0), INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'street', UNDEF(0x0), INT(117), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Don't go", UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Okie doke!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_YUME

    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])

    Label("Loc_21")

    JumpWhenFalse("Loc_18", INT(1))
    Command("Cmd_text_06", [INT(65534), 'Quais músicas você gostaria de ouvir?'])
    CallFunction("wait_prompt", [])
    CallFunction("menu_create", [INT(0), INT(1), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Trajeto de Metrô Agradável', INT(100)])
    CallFunction("menu_additem", [INT(0), 'Dungeon_M1', INT(112)])
    CallFunction("menu_additem", [INT(0), 'rua', INT(117)])
    CallFunction("menu_additem", [INT(0), 'Não vá', INT(-2)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), or1(INT(1), INT(16)), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_19", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(-2))))
    POP(4)
    JUMP('Loc_18')
    JUMP('Loc_20')

    Label("Loc_19")

    Command("Cmd_text_06", [INT(65534), 'Okie doke!'])
    CallFunction("wait_prompt", [])
    CallFunction("SOUND_PLAY_BGM", [LoadVar("VAR_0"), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])

    Label("Loc_20")

    POP(4)
    JUMP('Loc_21')

    Label("Loc_18")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x93fa
    set_current_function("TK_RENNE")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<k>I wonder if the tea party is still on.', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_RENNE

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), '<k>Será que a festa do chá ainda está rolando?'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x944e
    set_current_function("Shop_RENNE")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'What do you want?', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Shop_RENNE

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), 'O que você quer?'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x94a2
    set_current_function("TK_HARRY")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Today is the day we'll both escape from Sheena's", UNDEF(0x0), INT(10), UNDEF(0x0), 'clutches ', UNDEF(0x0), INT(10), UNDEF(0x0), '!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_HARRY

    CallFunction("flag", [INT(151)])
    JumpWhenFalse("Loc_22", isfalse(LoadResult(0)))
    CallFunction("TK_HARRY_MARK", [])
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11050), '<#E_0#M_0#B_0>', 'Hoje é o dia em que ambos escaparemos das garras da', INT(10), 'Sheena ', INT(10), '!'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])

    Label("Loc_23")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9545
    set_current_function("TK_MARK")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Shh! ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Onee-chan will find me~!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MARK

    CallFunction("flag", [INT(151)])
    JumpWhenFalse("Loc_24", isfalse(LoadResult(0)))
    CallFunction("TK_HARRY_MARK", [])
    JUMP('Loc_25')

    Label("Loc_24")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11051), '<#E_0#M_0#B_0>', 'Shiu! ', INT(10), 'A mana vai me achar~!'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])

    Label("Loc_25")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x95dc
    set_current_function("TK_HARRY_MARK")
    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Brother Van, shh! ', UNDEF(0x0), INT(10), UNDEF(0x0), "You're gonna find me, ......!", UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Shh! ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Onee-chan will find me~!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(11050), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(11051), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11050), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Brother Van, shh! ', UNDEF(0x0), INT(10), UNDEF(0x0), "You're gonna find me, ......!", UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11051), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Shh! ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Onee-chan will find me~!', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_HARRY_MARK

    CallFunction("talk_entry", [INT(11050), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("talk_entry", [INT(11051), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11050), '<#E_0#M_0#B_0>', 'Irmão Van, shiu! ', INT(10), 'Você vai acabar me achando, ......!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11051), '<#E_0#M_0#B_0>', 'Shiu! ', INT(10), 'A mana vai me achar~!'])
    CallFunction("wait_prompt", [])
    CallFunction("set_flag", [INT(151)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x96da
    set_current_function("TK_PEOPLE000")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Huh... ', UNDEF(0x0), INT(10), UNDEF(0x0), 'My Talk icon is a little off. ', UNDEF(0x0), INT(10), UNDEF(0x0), '無様だろ…', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_PEOPLE000

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0#B_0>', 'Hã... ', INT(10), 'Meu ícone de Fala tá meio estranho. ', INT(10), 'Patético, né...'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x974c
    set_current_function("TK_RASHKAR")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Hello', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_RASHKAR

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0#B_0>', 'Olá'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x97a6
    set_current_function("TK_ANNIE")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Hello', UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_ANNIE

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0#B_0>', 'Olá'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9800
    set_current_function("LP_Switch")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = ['switch0', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['barrier', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['barrier', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['water', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = ['switch0', UNDEF(0x0), 'lock', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['barrier', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = ['barrier', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['water', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch

    CallFunction("LP_BEGIN", [])
    JumpWhenFalse("Loc_26", isfalse(Load32(0)))
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['switch0', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("map_obj_set_alpha", ['barrier', FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("map_obj_set_flag", ['barrier', INT(2048)])
    AssignVar("VAR_0", INT(1))
    STORE32(0)
    CallFunction("map_obj_set_alpha", ['water', FLOAT(0.0), FLOAT(1.0), INT(0)])
    JUMP('Loc_27')

    Label("Loc_26")

    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['switch0', 'lock', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("map_obj_set_alpha", ['barrier', FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("map_obj_reset_flag", ['barrier', INT(2048)])
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    CallFunction("map_obj_set_alpha", ['water', FLOAT(1.0), FLOAT(1.0), INT(0)])

    Label("Loc_27")

    CallFunction("LP_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x99f7
    set_current_function("TestMoveCar")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Path2', UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'map.TestMoveCarInterrupt', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions TestMoveCar

    CallFunction("chr_set_flag", [INT(65534), INT(8)])
    CallFunction("chr_set_stand_type", [INT(65534), INT(1), FLOAT(1.6999998092651367), INT(3)])

    Label("Loc_29")

    JumpWhenFalse("Loc_28", INT(1))
    CallFunction("chr_move_to_path", [INT(65534), 'Path2', INT(10), FLOAT(0.0), INT(1), INT(32), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("chr_set_move_sensor", [INT(65534), FLOAT(0.0), FLOAT(1.0), FLOAT(6.0), FLOAT(3.0), FLOAT(8.0), FLOAT(1.0), FLOAT(0.5), FLOAT(2.0)])
    CallFunction("chr_set_move_interrupt_callback", [INT(65534), 'map.TestMoveCarInterrupt', ''])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_wait_move", [INT(65534)])
    JUMP('Loc_29')

    Label("Loc_28")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9b2d
    set_current_function("TestMoveCarInterrupt")
#Instructions TestMoveCarInterrupt

    AssignVar("VAR_0", 'どけどけー！')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9b3e
    set_current_function("CheckBrk0Respawn")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

#Instructions CheckBrk0Respawn

    CallFunction("chr_status_get", [INT(65533), INT(9)])
    JumpWhenFalse("Loc_30", lowerthan(LoadResult(0), INT(30)))
    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_30")

    AssignVar("VAR_0", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9b79
    set_current_function("EVENT_TEST")
#Instructions EVENT_TEST

    AssignVar("VAR_0", 'イベントボックスに侵入')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9b8a
    set_current_function("TK_Test")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat: Shard Command Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turning gait test (Man)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turning gait test (female)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'A little mobile testing', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = ['BT_SCMD_TEST', UNDEF(0x0), 'btl_test_a1000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Test

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(20), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Combate: Teste de Comando de Shard', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Teste de marcha giratória (Homem)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de marcha giratória (mulher)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Um pequeno teste móvel', INT(4)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_31", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_32", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_33", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_34", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_35", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_36", equal(LoadResult(0), INT(3)))
    JUMP('Loc_31')

    Label("Loc_32")

    CallFunction("TALK_END", [])
    CallFunction("btl_start", ['BT_SCMD_TEST', 'btl_test_a1000', or1(INT(16), INT(512))])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_33")

    CallFunction("TurnWalkTest", [INT(0)])
    JUMP('Loc_31')

    Label("Loc_34")

    CallFunction("TurnWalkTest", [INT(1)])
    JUMP('Loc_31')

    Label("Loc_35")

    CallFunction("ShortMoveTest", [])
    JUMP('Loc_31')

    Label("Loc_36")

    CallFunction("TransitionARTest", [])
    JUMP('Loc_31')

    Label("Loc_31")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x9ddb
    set_current_function("TurnWalkTest")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0426', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5500', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0°', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '20° left', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40° left', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '70° left', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '100° left', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '140° left', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '180°left', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '20° right', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40° right', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 70°.', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 100°.', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 140°.', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '180° right', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(70), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-70), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-180), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.263999938964844), UNDEF(0x0), FLOAT(323.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0426', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5500', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0°', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '20° left', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40° left', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '70° left', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '100° left', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '140° left', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '180°left', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '20° right', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40° right', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 70°.', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 100°.', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right 140°.', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '180° right', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(70), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-70), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(-180), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.263999938964844), UNDEF(0x0), FLOAT(323.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TurnWalkTest

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(40002))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_37", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0426', '', INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(4), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniWait', FLOAT(0.0)])
    JUMP('Loc_38')

    Label("Loc_37")

    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5500', '', INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(6), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniWait', FLOAT(0.0)])

    Label("Loc_38")

    CallFunction("chr_set_pos", [INT(65533), INT(2), FLOAT(0.0), INT(2), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_lookat_chr", [INT(65533), '', FLOAT(0.0), FLOAT(1.5999999046325684), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_54")

    JumpWhenFalse("Loc_39", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), '0°', INT(0)])
    CallFunction("menu_additem", [INT(0), '20° esquerda', INT(1)])
    CallFunction("menu_additem", [INT(0), '40° esquerda', INT(2)])
    CallFunction("menu_additem", [INT(0), '70° esquerda', INT(3)])
    CallFunction("menu_additem", [INT(0), '100° esquerda', INT(4)])
    CallFunction("menu_additem", [INT(0), '140° esquerda', INT(5)])
    CallFunction("menu_additem", [INT(0), '180° esquerda', INT(6)])
    CallFunction("menu_additem", [INT(0), '20° direita', INT(10)])
    CallFunction("menu_additem", [INT(0), '40° direita', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Direita 70°.', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Direita 100°.', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Direita 140°.', INT(14)])
    CallFunction("menu_additem", [INT(0), '180° direita', INT(15)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_40", LoadResult(0))
    JUMP('Loc_39')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("VAR_2"), INT(0)))
    CallFunction("TurnWalkTestWork", [INT(0), LoadVar("VAR_1")])

    Label("Loc_41")

    JumpWhenFalse("Loc_42", equal(LoadVar("VAR_2"), INT(1)))
    CallFunction("TurnWalkTestWork", [INT(20), LoadVar("VAR_1")])

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("VAR_2"), INT(2)))
    CallFunction("TurnWalkTestWork", [INT(40), LoadVar("VAR_1")])

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("VAR_2"), INT(3)))
    CallFunction("TurnWalkTestWork", [INT(70), LoadVar("VAR_1")])

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("VAR_2"), INT(4)))
    CallFunction("TurnWalkTestWork", [INT(100), LoadVar("VAR_1")])

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("VAR_2"), INT(5)))
    CallFunction("TurnWalkTestWork", [INT(140), LoadVar("VAR_1")])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_2"), INT(6)))
    CallFunction("TurnWalkTestWork", [INT(180), LoadVar("VAR_1")])

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_2"), INT(10)))
    CallFunction("TurnWalkTestWork", [INT(-20), LoadVar("VAR_1")])

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_2"), INT(11)))
    CallFunction("TurnWalkTestWork", [INT(-40), LoadVar("VAR_1")])

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_2"), INT(12)))
    CallFunction("TurnWalkTestWork", [INT(-70), LoadVar("VAR_1")])

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_2"), INT(13)))
    CallFunction("TurnWalkTestWork", [INT(-100), LoadVar("VAR_1")])

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_2"), INT(14)))
    CallFunction("TurnWalkTestWork", [INT(-140), LoadVar("VAR_1")])

    Label("Loc_52")

    JumpWhenFalse("Loc_53", equal(LoadVar("VAR_2"), INT(15)))
    CallFunction("TurnWalkTestWork", [INT(-180), LoadVar("VAR_1")])

    Label("Loc_53")

    JUMP('Loc_54')

    Label("Loc_39")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.04599998891353607), FLOAT(0.0), FLOAT(9.263999938964844), FLOAT(323.6119384765625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(6), FLOAT(0.0), INT(10), INT(180)])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa4c0
    set_current_function("TurnWalkTestWork")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions TurnWalkTestWork

    CallFunction("chr_set_pos", [LoadVar("PARAM_0"), INT(0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_stop_turn", [LoadVar("PARAM_0")])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(256)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(4)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", FLOAT(1.0))
    CallFunction("math_cos", [multiply(FLOAT(0.01745299994945526), subtract(FLOAT(90.0), LoadVar("PARAM_1")))])
    AssignVar("VAR_3", multiply(TopVar("VAR_3"), LoadResult(0)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", FLOAT(1.0))
    CallFunction("math_sin", [multiply(FLOAT(0.01745299994945526), subtract(FLOAT(90.0), LoadVar("PARAM_1")))])
    AssignVar("VAR_4", multiply(TopVar("VAR_4"), LoadResult(0)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_55", INT(1))
    CallFunction("chr_curve_reset", [LoadVar("PARAM_0")])
    CallFunction("chr_curve_add", [LoadVar("PARAM_0"), LoadVar("VAR_2"), FLOAT(0.0), LoadVar("VAR_3")])
    JumpWhenFalse("Loc_56", greaterthan(LoadVar("PARAM_1"), INT(0)))
    CallFunction("chr_curve_add", [LoadVar("PARAM_0"), INT(4), FLOAT(0.0), INT(-1)])
    JUMP('Loc_57')

    Label("Loc_56")

    CallFunction("chr_curve_add", [LoadVar("PARAM_0"), INT(-4), FLOAT(0.0), INT(-1)])

    Label("Loc_57")

    CallFunction("chr_curve_to", [LoadVar("PARAM_0"), FLOAT(1.0), INT(1), INT(0)])
    JUMP('Loc_58')

    Label("Loc_55")

    CallFunction("chr_move_to", [LoadVar("PARAM_0"), LoadVar("VAR_2"), FLOAT(0.0), LoadVar("VAR_3"), FLOAT(1.0), INT(1), INT(0)])

    Label("Loc_58")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa709
    set_current_function("ShortMoveTest")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5329', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0.1m', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0.5m', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '1.0m', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '3.0m', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.263999938964844), UNDEF(0x0), FLOAT(323.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5329', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0.1m', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '0.5m', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '1.0m', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '3.0m', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.263999938964844), UNDEF(0x0), FLOAT(323.6119384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ShortMoveTest

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(40002))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5329', '', INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(4), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(65533), INT(2), FLOAT(0.0), INT(2), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_lookat_chr", [INT(65533), '', FLOAT(0.0), FLOAT(1.5999999046325684), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_66")

    JumpWhenFalse("Loc_59", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), '0.1m', INT(0)])
    CallFunction("menu_additem", [INT(0), '0.5m', INT(1)])
    CallFunction("menu_additem", [INT(0), '1.0m', INT(2)])
    CallFunction("menu_additem", [INT(0), '3.0m', INT(3)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_60", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_60")

    AssignVar("VAR_3", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_61", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_62", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_63", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_64", equal(LoadResult(0), INT(3)))
    JUMP('Loc_65')

    Label("Loc_61")

    CallFunction("ShortWalkTestWork", [FLOAT(0.09999999403953552), LoadVar("VAR_0")])
    JUMP('Loc_65')

    Label("Loc_62")

    CallFunction("ShortWalkTestWork", [FLOAT(0.5), LoadVar("VAR_0")])
    JUMP('Loc_65')

    Label("Loc_63")

    CallFunction("ShortWalkTestWork", [INT(1), LoadVar("VAR_0")])
    JUMP('Loc_65')

    Label("Loc_64")

    CallFunction("ShortWalkTestWork", [INT(3), LoadVar("VAR_0")])
    JUMP('Loc_65')

    Label("Loc_65")

    JUMP('Loc_66')

    Label("Loc_59")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.04599998891353607), FLOAT(0.0), FLOAT(9.263999938964844), FLOAT(323.6119384765625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(6), FLOAT(0.0), INT(10), INT(180)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xaad1
    set_current_function("ShortWalkTestWork")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions ShortWalkTestWork

    CallFunction("chr_set_pos", [LoadVar("PARAM_0"), INT(0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_stop_turn", [LoadVar("PARAM_0")])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(256)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(4)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_move_to", [LoadVar("PARAM_0"), FLOAT(0.0), FLOAT(0.0), LoadVar("PARAM_1"), FLOAT(1.0), INT(1), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xabdf
    set_current_function("TransitionARTest")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), FLOAT(182.3289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.03399999439716339), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(5.21099853515625), UNDEF(0x0), FLOAT(9.285999298095703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3239994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.06399998068809509), UNDEF(0x0), FLOAT(1.294999599456787), UNDEF(0x0), FLOAT(0.34200000762939453), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(3.615999221801758), UNDEF(0x0), FLOAT(347.0279541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.642999649047852), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(170), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.24399995803833008), UNDEF(0x0), FLOAT(2.180999755859375), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0419998168945312), UNDEF(0x0), FLOAT(343.6649169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.208000183105469), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(120.00698852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.24399995803833008), UNDEF(0x0), FLOAT(2.180999755859375), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0419998168945312), UNDEF(0x0), FLOAT(343.6649169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.208000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.09700000286102295), UNDEF(0x0), FLOAT(5.352998733520508), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.8350000381469727), UNDEF(0x0), FLOAT(10.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.822998046875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.002499999478459358), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.5729999542236328), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.515998840332031), UNDEF(0x0), FLOAT(21.069000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.602996826171875), UNDEF(0x0), FLOAT(11.199996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), FLOAT(182.3289794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.03399999439716339), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(5.21099853515625), UNDEF(0x0), FLOAT(9.285999298095703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3239994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.06399998068809509), UNDEF(0x0), FLOAT(1.294999599456787), UNDEF(0x0), FLOAT(0.34200000762939453), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(3.615999221801758), UNDEF(0x0), FLOAT(347.0279541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.642999649047852), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.940999984741211), UNDEF(0x0), FLOAT(-92.08999633789062), UNDEF(0x0), FLOAT(-13.155998229980469), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(170), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.24399995803833008), UNDEF(0x0), FLOAT(2.180999755859375), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0419998168945312), UNDEF(0x0), FLOAT(343.6649169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.208000183105469), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(120.00698852539062), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.24399995803833008), UNDEF(0x0), FLOAT(2.180999755859375), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0419998168945312), UNDEF(0x0), FLOAT(343.6649169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.208000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.09700000286102295), UNDEF(0x0), FLOAT(5.352998733520508), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.8350000381469727), UNDEF(0x0), FLOAT(10.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.822998046875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-711.93701171875), UNDEF(0x0), FLOAT(-1858.98974609375), UNDEF(0x0), FLOAT(1994.53466796875), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.002499999478459358), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-361.220947265625), UNDEF(0x0), FLOAT(-1853.86181640625), UNDEF(0x0), FLOAT(1665.53369140625), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(505), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.5729999542236328), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.515998840332031), UNDEF(0x0), FLOAT(21.069000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.602996826171875), UNDEF(0x0), FLOAT(11.199996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TransitionARTest

    CallFunction("fade_out", [FLOAT(0.19999998807907104), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(200), INT(500), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-2.940999984741211), FLOAT(-92.08999633789062), FLOAT(-13.155998229980469), FLOAT(182.3289794921875)])
    CallFunction("camera_lookat_chr2", [INT(0), '', FLOAT(0.03399999439716339), FLOAT(1.5349998474121094), FLOAT(0.06099998950958252), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(5.21099853515625), FLOAT(9.285999298095703), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3239994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(0), '', FLOAT(-0.06399998068809509), FLOAT(1.294999599456787), FLOAT(0.34200000762939453), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(3.615999221801758), FLOAT(347.0279541015625), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.642999649047852), INT(5), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("screen_transition_ar", [FLOAT(-2.940999984741211), FLOAT(-92.08999633789062), FLOAT(-13.155998229980469), INT(180), FLOAT(1.0099997520446777), FLOAT(1.0099997520446777), FLOAT(1.0099997520446777), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.19999998807907104), FLOAT(0.5), FLOAT(1.5), FLOAT(1.0), FLOAT(2.0), FLOAT(2.0), FLOAT(1.0), INT(170), INT(10), FLOAT(1.0), FLOAT(7.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(0), '', FLOAT(0.24399995803833008), FLOAT(2.180999755859375), FLOAT(1.0209999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(1.0419998168945312), FLOAT(343.6649169921875), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.208000183105469), INT(4), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_flag", [INT(0), INT(8)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-711.93701171875), FLOAT(-1858.98974609375), FLOAT(1994.53466796875), FLOAT(120.00698852539062)])
    CallFunction("camera_lookat_chr2", [INT(0), '', FLOAT(0.24399995803833008), FLOAT(2.180999755859375), FLOAT(1.0209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(1.0419998168945312), FLOAT(343.6649169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.208000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(0), '', FLOAT(-0.09700000286102295), FLOAT(5.352998733520508), FLOAT(1.3839998245239258), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(0), FLOAT(-1.8350000381469727), FLOAT(10.520000457763672), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(22.822998046875), INT(5), INT(3), INT(-1)])
    CallFunction("screen_dof_set_focus_range", [INT(200), INT(500), FLOAT(0.0), INT(3)])
    CallFunction("screen_transition_ar", [FLOAT(-361.220947265625), FLOAT(-1853.86181640625), FLOAT(1665.53369140625), INT(120), FLOAT(1.299999713897705), FLOAT(1.299999713897705), FLOAT(1.299999713897705), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.19999998807907104), FLOAT(0.5), FLOAT(1.5), FLOAT(1.0), FLOAT(2.0), FLOAT(2.0), FLOAT(1.0), INT(505), INT(30), FLOAT(1.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_zoc_filter_set_param", [FLOAT(-711.93701171875), FLOAT(-1858.98974609375), FLOAT(1994.53466796875), FLOAT(200.0), FLOAT(1.5), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(2.0), FLOAT(4.0), FLOAT(10.0), FLOAT(100.0), FLOAT(0.002499999478459358), FLOAT(5.0), INT(20), FLOAT(0.19999998807907104), FLOAT(15.0), FLOAT(4.0), FLOAT(0.0)])
    CallFunction("screen_zoc_filter_set_intensity", [FLOAT(1.0), INT(0), INT(0)])
    CallFunction("screen_zoc_filter_set_radius_ratio", [FLOAT(1.0), FLOAT(2.0), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("screen_transition_ar", [FLOAT(-361.220947265625), FLOAT(-1853.86181640625), FLOAT(1665.53369140625), INT(120), FLOAT(1.299999713897705), FLOAT(1.299999713897705), FLOAT(1.299999713897705), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(0.19999998807907104), FLOAT(0.5), FLOAT(1.5), FLOAT(1.0), FLOAT(2.0), FLOAT(2.0), FLOAT(1.0), INT(505), INT(30), FLOAT(0.0), FLOAT(6.0), INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("screen_zoc_filter_set_intensity", [FLOAT(0.0), FLOAT(0.5), INT(2)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-1.5729999542236328), FLOAT(-0.0), FLOAT(4.515998840332031), FLOAT(21.069000244140625)])
    CallFunction("camera_rotate", [FLOAT(17.602996826171875), FLOAT(11.199996948242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb46d
    set_current_function("DamageFloorHit")
#Instructions DamageFloorHit

    JumpWhenFalse("Loc_67", LoadVar("PARAM_0"))
    AssignVar("VAR_1", 'ダメージ床からのダメージ！')
    POP2(1)

    Label("Loc_67")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()