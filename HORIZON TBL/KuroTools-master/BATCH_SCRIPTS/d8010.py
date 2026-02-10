from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d8010",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_04_0009",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_04_0010",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_NO",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SETARM",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SHOW",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EFFECT_PLAY_ATTACH",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_PA",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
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
	name= "EVENT_END_BTL",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_10_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_10_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_10_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_10_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GM_BEGIN",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "GM_END",
	input_args  = [],
	output_args = [],
	b0= 0x1,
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
	name= "LPST_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "LP_Switch02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MP_SPOT_056",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MP_SPOT_057",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJECT_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_ERASE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_LOAD",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(0.0)],
	b0= 0x1,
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
	name= "SB_04_CC_BTL_00A",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_04_CC_BTL_00A_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "TK_CAELA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_CODY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_CAELA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_CODY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "avoice_play",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "camera_behind_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "camera_fov",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_atari_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_vibrate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)],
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
	name= "chr_change_skin",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_look_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_animeclip_frame_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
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
	name= "effect_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "event_set_que",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_skip_enable",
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
	name= "fade_wait_capture",
	input_args  = [],
	output_args = [],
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
	name= "global_work",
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
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_wait_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "map_set_minimap_node_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_wait_delay_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_scale",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "rand",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_blur_level",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_global_work",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_battle_bgmset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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

#-------------------------
#original file addr: 0x1168c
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
#original file addr: 0x1169e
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
#original file addr: 0x116b4
    set_current_function("reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag

    Command("Cmd_system_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x116ca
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
#original file addr: 0x116e0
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
#original file addr: 0x1170a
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
#original file addr: 0x11725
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
#original file addr: 0x11740
    set_current_function("chr_look_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_dir

    Command("Cmd_characters_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11765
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
#original file addr: 0x11785
    set_current_function("chr_look_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_pos

    Command("Cmd_characters_06", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x117af
    set_current_function("chr_look_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_reset

    Command("Cmd_characters_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x117ca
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
#original file addr: 0x117fe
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
#original file addr: 0x11814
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
#original file addr: 0x1182f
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
#original file addr: 0x11859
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
#original file addr: 0x11883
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
#original file addr: 0x118a8
    set_current_function("camera_lookat")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat

    Command("Cmd_camera_00", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x118d7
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
#original file addr: 0x11906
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
#original file addr: 0x1192b
    set_current_function("camera_fov")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_fov

    Command("Cmd_camera_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11950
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
#original file addr: 0x1196b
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
#original file addr: 0x11990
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
#original file addr: 0x119b5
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
#original file addr: 0x119cb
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
#original file addr: 0x119e6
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
#original file addr: 0x119f3
    set_current_function("sound_play_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se

    Command("Cmd_sound_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a2c
    set_current_function("sound_stop_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_se

    Command("Cmd_sound_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a47
    set_current_function("global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions global_work

    Command("Cmd_system_0C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a59
    set_current_function("set_global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_global_work

    Command("Cmd_system_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a74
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
#original file addr: 0x11a8a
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
#original file addr: 0x11a97
    set_current_function("rand")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions rand

    Command("Cmd_system_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11aae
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
#original file addr: 0x11ac4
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
#original file addr: 0x11ada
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
#original file addr: 0x11af5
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
#original file addr: 0x11b1f
    set_current_function("map_obj_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_wait_animeclip

    Command("Cmd_map_16", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11b3a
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
#original file addr: 0x11b55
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
#original file addr: 0x11b70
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
#original file addr: 0x11b95
    set_current_function("map_set_minimap_node_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(69), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_minimap_node_enable

    Command("Cmd_map_45", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11bb5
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
#original file addr: 0x11bd0
    set_current_function("map_wait_delay_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(80), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_wait_delay_load

    Command("Cmd_map_50", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11beb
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
#original file addr: 0x11c10
    set_current_function("chr_set_animeclip_frame_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(41), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame_ratio

    Command("Cmd_characters_29", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c30
    set_current_function("chr_face")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_face

    Command("Cmd_characters_5E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c4b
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
#original file addr: 0x11c6b
    set_current_function("chr_set_stealth")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stealth

    Command("Cmd_characters_6B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c90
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
#original file addr: 0x11cab
    set_current_function("chr_show_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(137), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_show_emotion

    Command("Cmd_characters_89", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11cdf
    set_current_function("EMO_PA")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11d1e
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11d5d
    set_current_function("chr_change_skin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(158), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_change_skin

    Command("Cmd_characters_9E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11d7d
    set_current_function("camera_vibrate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_vibrate

    Command("Cmd_camera_17", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11dbb
    set_current_function("camera_set_atari_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_atari_enable

    Command("Cmd_camera_26", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11dd1
    set_current_function("camera_behind_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_behind_chr

    Command("Cmd_camera_2C", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11df7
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
#original file addr: 0x11e17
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
#original file addr: 0x11e46
    set_current_function("TALK_END")
    add_struct(
	id = 81,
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
#original file addr: 0x11e8f
    set_current_function("GM_BEGIN")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventBegin', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_BEGIN

    CallFunctionFromAnotherScript("system", "OnGeneralEventBegin", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11eb3
    set_current_function("GM_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnGeneralEventEnd', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions GM_END

    CallFunctionFromAnotherScript("system", "OnGeneralEventEnd", [INT(1), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11ed7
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
#original file addr: 0x11ef6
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
#original file addr: 0x11f1d
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_END_BTL

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("btl_start", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunctionFromAnotherScript("system", "OnEventEndBattleStart", [])
    CallFunction("event_set_que", [LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11f7e
    set_current_function("EVENT_FINALIZE")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventFinalize', UNDEF(0x0)],
    )

#Instructions EVENT_FINALIZE

    CallFunctionFromAnotherScript("system", "OnEventFinalize", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11f96
    set_current_function("EVENT_NEXT")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_NEXT

    CallFunctionFromAnotherScript("system", "OnEventNext", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11fba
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
#original file addr: 0x11fc3
    set_current_function("event_skip_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

#Instructions event_skip_enable

    Command("Cmd_event_1A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11fd0
    set_current_function("event_entry_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_entry_chr

    Command("Cmd_event_1D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11ff0
    set_current_function("event_set_que")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_set_que

    Command("Cmd_event_28", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1200b
    set_current_function("fade_wait_capture")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions fade_wait_capture

    Command("Cmd_unknown_1_event_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12018
    set_current_function("mes_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_close_wait

    Command("Cmd_text_09", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1202e
    set_current_function("mes_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_coordinate

    Command("Cmd_text_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12053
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
#original file addr: 0x12078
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
#original file addr: 0x12098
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
#original file addr: 0x120c2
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
#original file addr: 0x120d8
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
#original file addr: 0x120ea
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
#original file addr: 0x120fc
    set_current_function("effect_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_load

    Command("Cmd_unknown_5_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12121
    set_current_function("effect_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_play

    Command("Cmd_unknown_5_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12150
    set_current_function("effect_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_chr

    Command("Cmd_unknown_5_07", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121a7
    set_current_function("effect_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_alpha

    Command("Cmd_unknown_5_14", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121d1
    set_current_function("sound_stop_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_bgm

    Command("Cmd_sound_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121ec
    set_current_function("sound_play_battle_bgmset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_battle_bgmset

    Command("Cmd_sound_2A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12211
    set_current_function("portrait_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create

    Command("Cmd_portraits_00", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12245
    set_current_function("portrait_show")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_show

    Command("Cmd_portraits_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1225b
    set_current_function("portrait_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_alpha

    Command("Cmd_portraits_05", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12280
    set_current_function("portrait_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_pos

    Command("Cmd_portraits_07", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x122aa
    set_current_function("portrait_set_scale")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_scale

    Command("Cmd_portraits_08", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x122d4
    set_current_function("screen_dof_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_enable

    Command("Cmd_unknown_8_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x122ea
    set_current_function("screen_dof_set_blur_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_blur_level

    Command("Cmd_unknown_8_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1230a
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
#original file addr: 0x1232f
    set_current_function("avoice_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_play

    Command("Cmd_activevoice_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12346
    set_current_function("CROSS_FADE")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CROSS_FADE

    CallFunction("fade_in", [LoadVar("PARAM_0"), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12386
    set_current_function("DOF_ON")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_3')

    Label("Loc_2")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_3")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12434
    set_current_function("CHR_HEAD_YES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headyes', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_YES

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headyes', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1246a
    set_current_function("CHR_HEAD_NO")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headno', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_NO

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headno', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124a0
    set_current_function("CHR_SETARM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(101), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(101), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(100), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(100), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(110), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(110), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(103), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(103), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(113), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(113), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(125), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(125), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(158), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(158), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(153), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniHamakiSmokeEff', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_SETARM

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_4")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_2"), INT(15)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_2"), INT(3)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_2"), INT(6)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_2"), INT(10)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_2"), INT(5)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_2"), INT(11)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("PARAM_2"), INT(9)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("PARAM_2"), INT(63)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_2"), INT(62)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_2"), INT(107)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("PARAM_2"), INT(12)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_2"), INT(13)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("PARAM_2"), INT(7)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("PARAM_2"), INT(14)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("PARAM_2"), INT(101)))
    Command("SetAnimation", [INT(101), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(101), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("PARAM_2"), INT(100)))
    Command("SetAnimation", [INT(100), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(100), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_2"), INT(110)))
    Command("SetAnimation", [INT(110), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(110), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_2"), INT(103)))
    Command("SetAnimation", [INT(103), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(103), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("PARAM_2"), INT(113)))
    Command("SetAnimation", [INT(113), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(113), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("PARAM_2"), INT(124)))
    Command("SetAnimation", [INT(124), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("PARAM_2"), INT(125)))
    Command("SetAnimation", [INT(125), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(125), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("PARAM_2"), INT(112)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("PARAM_2"), INT(17)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("PARAM_2"), INT(18)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("PARAM_2"), INT(19)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("PARAM_2"), INT(158)))
    Command("SetAnimation", [INT(158), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(158), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("PARAM_2"), INT(159)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("PARAM_2"), INT(149)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("PARAM_2"), INT(151)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("PARAM_2"), INT(152)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_39")

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_2"), INT(153)))
    Command("SetAnimation", [INT(153), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(153), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_2"), INT(104)))
    Command("SetAnimation", [INT(104), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEff', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_41")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_2"), INT(20)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_2"), INT(22)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_2"), INT(21)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_2"), INT(23)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("PARAM_2"), INT(24)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_5')

    Label("Loc_46")

    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniEvBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_5")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13429
    set_current_function("CHR_SHOW")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_SHOW

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13468
    set_current_function("CHR_ERASE")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_ERASE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x134a7
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x134e9
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_SHOW

    CallFunction("portrait_set_pos", [LoadVar("PARAM_3"), INT(1024), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [LoadVar("PARAM_3")])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(1.0), LoadVar("PARAM_2"), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_1"), INT(0), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), INT(1), INT(1), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x135d4
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13604
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions EFFECT_PLAY_ATTACH

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), or1(INT(3), INT(256))])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1369b
    set_current_function("Init")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d8010', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d8010', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_d8010'])
    CallFunction("map_load_mons_table", ['t_mon_d8010'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x136ce
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(2), UNDEF(0x0), INT(2829), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2829), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(2), UNDEF(0x0), INT(2830), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['HealObj02', UNDEF(0x0), INT(2), UNDEF(0x0), INT(2831), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(2), INT(2829), INT(0)])
    CallFunction("set_flag", [INT(2829)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(2), INT(2830), INT(0)])
    CallFunction("map_set_heal_obj", ['HealObj02', INT(2), INT(2831), INT(0)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1378e
    set_current_function("LPST_setting")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['LP_Switch02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("map_set_lookpoint_enable", ['LP_Switch00', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch01', INT(1)])
    CallFunction("map_set_lookpoint_enable", ['LP_Switch02', INT(1)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_47", LoadResult(0))

    Label("Loc_47")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13804
    set_current_function("OBJECT_setting")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'up', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'down', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'wait1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'up', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'down', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'wait1', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_obj_play_animeclip", ['EV_switch00', 'up', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_elevator02', 'wait', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c1', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c2', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c3', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c4', INT(512)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(31), INT(0)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(10), INT(0)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_48", LoadResult(0))
    CallFunction("flag", [INT(2685)])
    JumpWhenFalse("Loc_49", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['EV_switch00', 'down', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_elevator02', 'wait1', INT(0), INT(1), INT(0)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c1', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c2', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c3', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c4', INT(512)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(10), INT(1)])
    JUMP('Loc_48')

    Label("Loc_49")

    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(31), INT(1)])

    Label("Loc_48")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13a5a
    set_current_function("LP_Switch00")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Take the elevator to Section L1?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Yes', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'No', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-10.737998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.84600067138672), UNDEF(0x0), FLOAT(299.469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), FLOAT(-8.284000396728516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.173995971679688), UNDEF(0x0), FLOAT(289.261962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), FLOAT(-8.208999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(22.333999633789062), UNDEF(0x0), FLOAT(268.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65052), UNDEF(0x0), FLOAT(-9.815998077392578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(18.84600067138672), UNDEF(0x0), FLOAT(316.406005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.677000045776367), UNDEF(0x0), FLOAT(3.5279998779296875), UNDEF(0x0), FLOAT(19.4219970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9579997062683105), UNDEF(0x0), FLOAT(-12.12399673461914), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.800994873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.322999954223633), UNDEF(0x0), FLOAT(9.305000305175781), UNDEF(0x0), FLOAT(23.22100067138672), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.241996765136719), UNDEF(0x0), FLOAT(-7.923999786376953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.800994873046875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator00', UNDEF(0x0), 'up', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41242), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40928), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'd8000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-263.52490234375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch00

    CallFunction("GM_BEGIN", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Pegar o elevador para a Seção L1?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Sim', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Não', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_50", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_51')

    Label("Loc_50")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_51")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_52", equal(LoadResult(0), INT(0)))
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-10.737998962402344), FLOAT(0.0), FLOAT(20.84600067138672), FLOAT(299.469970703125)])
    CallFunction("chr_set_pos", [INT(65050), FLOAT(-8.284000396728516), FLOAT(0.0), FLOAT(20.173995971679688), FLOAT(289.261962890625)])
    CallFunction("chr_set_pos", [INT(65051), FLOAT(-8.208999633789062), FLOAT(0.0), FLOAT(22.333999633789062), FLOAT(268.906982421875)])
    CallFunction("chr_set_pos", [INT(65052), FLOAT(-9.815998077392578), FLOAT(0.0), FLOAT(18.84600067138672), FLOAT(316.406005859375)])
    CallFunction("camera_set_atari_enable", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(-6.677000045776367), FLOAT(3.5279998779296875), FLOAT(19.4219970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.9579997062683105), FLOAT(-12.12399673461914), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(25.800994873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.322999954223633), FLOAT(9.305000305175781), FLOAT(23.22100067138672), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.241996765136719), FLOAT(-7.923999786376953), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(25.800994873046875), INT(3), INT(3), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_elevator00', 'up', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41242), FLOAT(-2.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-8.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_set_atari_enable", [INT(1)])
    CallFunction("sound_play_se", [INT(40928), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    Command("Cmd_map_00", ['d8000', FLOAT(0.0), FLOAT(0.0), FLOAT(-263.52490234375), FLOAT(180.0)])
    JUMP('Loc_52')

    Label("Loc_52")

    CallFunction("GM_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1407f
    set_current_function("LP_Switch01")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Take the elevator to Section L3?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Yes', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'No', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(42.03900146484375), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(305.9039306640625), UNDEF(0x0), FLOAT(270.4530029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65050), UNDEF(0x0), FLOAT(44.68499755859375), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(305.281982421875), UNDEF(0x0), FLOAT(242.92498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65051), UNDEF(0x0), FLOAT(43.70098876953125), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(308.9739990234375), UNDEF(0x0), FLOAT(246.90899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65052), UNDEF(0x0), FLOAT(45.989990234375), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(307.8380126953125), UNDEF(0x0), FLOAT(220.469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(43.826995849609375), UNDEF(0x0), FLOAT(9.17300033569336), UNDEF(0x0), FLOAT(306.118896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.06098937988281), UNDEF(0x0), FLOAT(-172.12799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.198997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(47.490997314453125), UNDEF(0x0), FLOAT(9.994998931884766), UNDEF(0x0), FLOAT(304.9239501953125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.06098937988281), UNDEF(0x0), FLOAT(172.07196044921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.268997192382812), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator01', UNDEF(0x0), 'down', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41242), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(34153), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40928), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'd8020', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(2892), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch01

    CallFunction("GM_BEGIN", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Pegar o elevador para a Seção L3?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Sim', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Não', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_53", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_54')

    Label("Loc_53")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_54")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_55", equal(LoadResult(0), INT(0)))
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(42.03900146484375), INT(8), FLOAT(305.9039306640625), FLOAT(270.4530029296875)])
    CallFunction("chr_set_pos", [INT(65050), FLOAT(44.68499755859375), INT(8), FLOAT(305.281982421875), FLOAT(242.92498779296875)])
    CallFunction("chr_set_pos", [INT(65051), FLOAT(43.70098876953125), INT(8), FLOAT(308.9739990234375), FLOAT(246.90899658203125)])
    CallFunction("chr_set_pos", [INT(65052), FLOAT(45.989990234375), INT(8), FLOAT(307.8380126953125), FLOAT(220.469970703125)])
    CallFunction("camera_lookat", [FLOAT(43.826995849609375), FLOAT(9.17300033569336), FLOAT(306.118896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(37.06098937988281), FLOAT(-172.12799072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.198997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(47.490997314453125), FLOAT(9.994998931884766), FLOAT(304.9239501953125), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(42.06098937988281), FLOAT(172.07196044921875), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.268997192382812), INT(3), INT(3), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_elevator01', 'down', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41242), FLOAT(-2.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-8.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("flag", [INT(34153)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    CallFunction("sound_play_se", [INT(40928), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    Command("Cmd_map_00", ['d8020'])
    JUMP('Loc_57')

    Label("Loc_56")

    CallFunction("EVENT_NEXT", [INT(2892), INT(0)])

    Label("Loc_57")

    JUMP('Loc_55')

    Label("Loc_55")

    CallFunction("GM_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1469e
    set_current_function("LP_Switch02")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40927), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'up', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_switch00', UNDEF(0x0), 'down', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(183.6929931640625), UNDEF(0x0), FLOAT(10.904998779296875), UNDEF(0x0), FLOAT(282.555908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.540000915527344), UNDEF(0x0), FLOAT(-53.32598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.518997192382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(183.35894775390625), UNDEF(0x0), FLOAT(10.907997131347656), UNDEF(0x0), FLOAT(282.0809326171875), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.527999877929688), UNDEF(0x0), FLOAT(-56.322998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.516998291015625), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(176.82598876953125), UNDEF(0x0), FLOAT(7.151998519897461), UNDEF(0x0), FLOAT(271.302001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.400997161865234), UNDEF(0x0), FLOAT(11.430999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.112998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(176.73699951171875), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(271.3189697265625), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.324996948242188), UNDEF(0x0), FLOAT(10.840999603271484), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.152000427246094), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41242), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'up', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0), 'down', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40910), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c1', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c2', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c3', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['EV_elevator02_c4', UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2685), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(31), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(38010), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Switch02

    CallFunction("GM_BEGIN", [])
    CallFunction("wait", [INT(1)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c1', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c2', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c3', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c4', INT(512)])
    CallFunction("sound_play_se", [INT(40927), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("flag", [INT(2685)])
    JumpWhenFalse("Loc_58", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['EV_switch00', 'up', INT(0), INT(1), INT(0)])
    JUMP('Loc_59')

    Label("Loc_58")

    CallFunction("map_obj_play_animeclip", ['EV_switch00', 'down', INT(0), INT(1), INT(0)])

    Label("Loc_59")

    CallFunction("wait", [INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("flag", [INT(2685)])
    JumpWhenFalse("Loc_60", LoadResult(0))
    CallFunction("camera_lookat", [FLOAT(183.6929931640625), FLOAT(10.904998779296875), FLOAT(282.555908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.540000915527344), FLOAT(-53.32598876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.518997192382812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(183.35894775390625), FLOAT(10.907997131347656), FLOAT(282.0809326171875), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.527999877929688), FLOAT(-56.322998046875), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.516998291015625), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(2), INT(3), INT(-1)])
    JUMP('Loc_61')

    Label("Loc_60")

    CallFunction("camera_lookat", [FLOAT(176.82598876953125), FLOAT(7.151998519897461), FLOAT(271.302001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.400997161865234), FLOAT(11.430999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.112998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(176.73699951171875), FLOAT(7.0), FLOAT(271.3189697265625), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.324996948242188), FLOAT(10.840999603271484), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.152000427246094), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(2), INT(3), INT(-1)])

    Label("Loc_61")

    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41242), FLOAT(-2.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-6.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("flag", [INT(2685)])
    JumpWhenFalse("Loc_62", LoadResult(0))
    CallFunction("map_obj_play_animeclip", ['EV_elevator02', 'up', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['EV_elevator02', INT(0)])
    JUMP('Loc_63')

    Label("Loc_62")

    CallFunction("map_obj_play_animeclip", ['EV_elevator02', 'down', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['EV_elevator02', INT(0)])

    Label("Loc_63")

    CallFunction("sound_play_se", [INT(40910), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.2999999523162842)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("flag", [INT(2685)])
    JumpWhenFalse("Loc_64", LoadResult(0))
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c1', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c2', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c3', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c4', INT(512)])
    CallFunction("reset_flag", [INT(2685)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(31), INT(1)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(10), INT(0)])
    JUMP('Loc_65')

    Label("Loc_64")

    CallFunction("map_obj_set_flag", ['EV_elevator02_c1', INT(512)])
    CallFunction("map_obj_set_flag", ['EV_elevator02_c2', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c3', INT(512)])
    CallFunction("map_obj_reset_flag", ['EV_elevator02_c4', INT(512)])
    CallFunction("set_flag", [INT(2685)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(31), INT(0)])
    CallFunction("map_set_minimap_node_enable", [INT(38010), INT(10), INT(1)])

    Label("Loc_65")

    CallFunction("GM_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14e90
    set_current_function("TK_npc_setting_CAELA")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(32439), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E[1]#M[2]#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_CAELA

    CallFunction("flag", [INT(32439)])
    JumpWhenFalse("Loc_66", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E[1]#M[2]#B_0'])

    Label("Loc_66")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14ed0
    set_current_function("TK_npc_setting_CODY")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(32439), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '#E[1]#M[2]#B_0', UNDEF(0x0)],
    )

#Instructions TK_npc_setting_CODY

    CallFunction("flag", [INT(32439)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    CallFunction("chr_face", [INT(65534), '#E[1]#M[2]#B_0'])

    Label("Loc_67")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14f10
    set_current_function("TK_CAELA")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(32437), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<k>...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Second Lieutenant Kaela is passed out.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_CAELA

    CallFunction("flag", [INT(32437)])
    JumpWhenFalse("Loc_68", LoadResult(0))
    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    Command("Cmd_text_06", [INT(120), '<k>...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>A Segundo-Tenente Kaela está desmaiada.'])
    CallFunction("wait_prompt", [])

    Label("Loc_68")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14fa7
    set_current_function("TK_CODY")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(32437), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.15899658203125), UNDEF(0x0), FLOAT(6.093999862670898), UNDEF(0x0), FLOAT(61.63299560546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(49.24598693847656), UNDEF(0x0), FLOAT(-61.29399108886719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9649996757507324), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<k>...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Warrant Officer Cody is passed out.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_CODY

    CallFunction("flag", [INT(32437)])
    JumpWhenFalse("Loc_69", LoadResult(0))
    CallFunction("TALK_BEGIN_CAM", [INT(0), FLOAT(1.1999998092651367), FLOAT(-1.0)])
    CallFunction("camera_lookat", [FLOAT(52.15899658203125), FLOAT(6.093999862670898), FLOAT(61.63299560546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(49.24598693847656), FLOAT(-61.29399108886719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9649996757507324), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(29.0), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(147), '<k>...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>O Subtenente Cody está desmaiado.'])
    CallFunction("wait_prompt", [])

    Label("Loc_69")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x150f2
    set_current_function("EV_04_10_00")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1028), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.19999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.924999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_4_08', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_4_08_01', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_4_08_02', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_041', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(503), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(504), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(505), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(506), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(507), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.52198791503906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.037994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.58099365234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(53.94099426269531), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.04499816894531), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.44999694824219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(45.79899597167969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.446990966796875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(44.78099060058594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.6199951171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.0159912109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(51.024993896484375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.45098876953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(54.97499084472656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(46.45599365234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.27899169921875), UNDEF(0x0), FLOAT(6.046998977661133), UNDEF(0x0), FLOAT(44.050994873046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.537994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(45.44099426269531), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.49598693847656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.42698669433594), UNDEF(0x0), FLOAT(181.52996826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.485992431640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.07398986816406), UNDEF(0x0), FLOAT(177.62396240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(55.66400146484375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(65.72799682617188), UNDEF(0x0), FLOAT(187.38299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(59.6719970703125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(63.14698791503906), UNDEF(0x0), FLOAT(196.5419921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(51.38800048828125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(64.74298095703125), UNDEF(0x0), FLOAT(176.14794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(46.64898681640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.66600036621094), UNDEF(0x0), FLOAT(164.9129638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(57.511993408203125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(69.05697631835938), UNDEF(0x0), FLOAT(188.79095458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(48.62199401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(71.15298461914062), UNDEF(0x0), FLOAT(173.63995361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.438995361328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.141998291015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.438995361328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.037994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.90699768066406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(53.94099426269531), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.602996826171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.44999694824219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.28399658203125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.446990966796875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.593994140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.6199951171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.972991943359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(51.024993896484375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.17999267578125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(54.97499084472656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.90199279785156), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.27899169921875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.444000244140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.537994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.20399475097656), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(204.59796142578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(162.845947265625), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.83099365234375), UNDEF(0x0), FLOAT(7.2649993896484375), UNDEF(0x0), FLOAT(51.75498962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4169998168945312), UNDEF(0x0), FLOAT(167.42095947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7939996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.00099182128906), UNDEF(0x0), FLOAT(7.334999084472656), UNDEF(0x0), FLOAT(51.80198669433594), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.6440000534057617), UNDEF(0x0), FLOAT(161.79400634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7969999313354492), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(38010), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39616), UNDEF(0x0), 'So you came, after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39617), UNDEF(0x0), "Not that it's any real surprise.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.04399108886719), UNDEF(0x0), FLOAT(7.1529998779296875), UNDEF(0x0), FLOAT(54.37300109863281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.507999420166016), UNDEF(0x0), FLOAT(-1.9829998016357422), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.532999038696289), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.04399108886719), UNDEF(0x0), FLOAT(7.1529998779296875), UNDEF(0x0), FLOAT(54.37300109863281), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.613999366760254), UNDEF(0x0), FLOAT(8.301998138427734), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.532999038696289), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.037994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.90699768066406), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(53.94099426269531), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.602996826171875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.44999694824219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.28399658203125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.446990966796875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.593994140625), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.683990478515625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.79399108886719), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(51.024993896484375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.17999267578125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(54.97499084472656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.90199279785156), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.27899169921875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.444000244140625), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.537994384765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.20399475097656), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(51.97698974609375), UNDEF(0x0), FLOAT(7.267000198364258), UNDEF(0x0), FLOAT(51.47599792480469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5369997024536133), UNDEF(0x0), FLOAT(156.8809814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9539999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Second Lieutenant Kaela...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'And Warrant Officer Cody... So you two were', UNDEF(0x0), INT(10), UNDEF(0x0), 'waiting for us.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.037994384765625), UNDEF(0x0), FLOAT(7.559999465942383), UNDEF(0x0), FLOAT(51.582000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.244998931884766), UNDEF(0x0), FLOAT(151.615966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.488999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'Been a couple days. Your backup really saved our', UNDEF(0x0), INT(10), UNDEF(0x0), 'asses over at the memorial park.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'Only makes this little standoff that much more', UNDEF(0x0), INT(10), UNDEF(0x0), 'awkward on both ends, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.608001708984375), UNDEF(0x0), FLOAT(7.511999130249023), UNDEF(0x0), FLOAT(61.00299072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.865999698638916), UNDEF(0x0), FLOAT(44.32899475097656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.747999668121338), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39618), UNDEF(0x0), "Heh... At least you can say you're sticking to", UNDEF(0x0), INT(10), UNDEF(0x0), 'your guns.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39619), UNDEF(0x0), "The fact remains that we're keeping civilians under", UNDEF(0x0), INT(10), UNDEF(0x0), "false imprisonment, even IF one of them's the", UNDEF(0x0), INT(10), UNDEF(0x0), "president's daughter.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39620), UNDEF(0x0), "In that respect, it's the CID that's changed its tune.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#L[1]#G[4]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39621), UNDEF(0x0), "We might've had more principles back when we were", UNDEF(0x0), INT(10), UNDEF(0x0), 'operating undercover as spies in the Empire.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.39799499511719), UNDEF(0x0), FLOAT(7.069999694824219), UNDEF(0x0), FLOAT(50.02099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.17299997806549072), UNDEF(0x0), FLOAT(15.691997528076172), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1359996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.39799499511719), UNDEF(0x0), FLOAT(7.069999694824219), UNDEF(0x0), FLOAT(50.02099609375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5239996910095215), UNDEF(0x0), FLOAT(18.462997436523438), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1359996795654297), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<K>So you'll admit that much, yet block our path anyway.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Is your sense of duty as Calvardian soldiers and', UNDEF(0x0), INT(10), UNDEF(0x0), 'intelligence agents just that strong?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.47599792480469), UNDEF(0x0), FLOAT(7.455999374389648), UNDEF(0x0), FLOAT(61.36000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.366999626159668), UNDEF(0x0), FLOAT(35.80400085449219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2569999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#L[1]#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#L[1]#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39622), UNDEF(0x0), "That's part of it, but my brother and I owe President", UNDEF(0x0), INT(10), UNDEF(0x0), "Gramheart a lot for all he's done for us.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39623), UNDEF(0x0), 'Such as overlooking how we were manipulated back', UNDEF(0x0), INT(10), UNDEF(0x0), 'during the illusory coup, for starters.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.49598693847656), UNDEF(0x0), FLOAT(7.546998977661133), UNDEF(0x0), FLOAT(60.96699523925781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.531000137329102), UNDEF(0x0), FLOAT(-26.263999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3329997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>Heh... Fair enough.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#L[1]#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#L[1]#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39624), UNDEF(0x0), 'As much as I hold former President Rocksmith in', UNDEF(0x0), INT(10), UNDEF(0x0), 'high regard, a debt is a debt. And I have to admit,', UNDEF(0x0), INT(10), UNDEF(0x0), 'President Gramheart is an incredible man.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#L_0#G[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39625), UNDEF(0x0), 'The more I worked with him, the surer I grew that he', UNDEF(0x0), INT(10), UNDEF(0x0), "isn't acting out of self-interest.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39626), UNDEF(0x0), "It's for that reason that I asked Division Chief Kilika", UNDEF(0x0), INT(10), UNDEF(0x0), "to serve as Mr. Rocksmith's bodyguard in my", UNDEF(0x0), INT(10), UNDEF(0x0), 'absence.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.05400085449219), UNDEF(0x0), FLOAT(7.279998779296875), UNDEF(0x0), FLOAT(60.75299072265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11499997973442078), UNDEF(0x0), FLOAT(167.18896484375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5979995727539062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.91499328613281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.472991943359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(51.87599182128906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.9219970703125), UNDEF(0x0), FLOAT(5.352998733520508), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.60499572753906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.28999328613281), UNDEF(0x0), FLOAT(357.81201171875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.61698913574219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.795989990234375), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(51.55299377441406), UNDEF(0x0), FLOAT(7.423999786376953), UNDEF(0x0), FLOAT(49.31098937988281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.163999557495117), UNDEF(0x0), FLOAT(-154.91400146484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4769997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.03399658203125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.610992431640625), UNDEF(0x0), FLOAT(354.8819580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.4949951171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.42999267578125), UNDEF(0x0), FLOAT(182.5799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.485992431640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.07398986816406), UNDEF(0x0), FLOAT(175.36700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'I see... This would explain why she elected to step', UNDEF(0x0), INT(10), UNDEF(0x0), 'away from this affair.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.128997802734375), UNDEF(0x0), FLOAT(7.494998931884766), UNDEF(0x0), FLOAT(50.63600158691406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5230000019073486), UNDEF(0x0), FLOAT(150.47900390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7709999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'She, too, was exploited during the incident back in', UNDEF(0x0), INT(10), UNDEF(0x0), 'March... The resulting shame may be a factor as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'But even without the Flying Swallow, you guys are', UNDEF(0x0), INT(10), UNDEF(0x0), 'still itching to throw down, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.46099853515625), UNDEF(0x0), FLOAT(7.454999923706055), UNDEF(0x0), FLOAT(61.30400085449219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.011999130249023), UNDEF(0x0), FLOAT(-10.880996704101562), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1770000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.490997314453125), UNDEF(0x0), FLOAT(7.456998825073242), UNDEF(0x0), FLOAT(61.30699157714844), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.011999130249023), UNDEF(0x0), FLOAT(-10.880996704101562), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1770000457763672), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#L[1]#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#L[1#100w0[autoL0]]#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39627), UNDEF(0x0), "That's right. We'll do everything in our power to", UNDEF(0x0), INT(10), UNDEF(0x0), 'stop you!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGourei', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.9739990234375), UNDEF(0x0), FLOAT(7.14900016784668), UNDEF(0x0), FLOAT(61.53199768066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.929999828338623), UNDEF(0x0), FLOAT(-0.9069998264312744), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.071000099182129), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.9739990234375), UNDEF(0x0), FLOAT(7.025999069213867), UNDEF(0x0), FLOAT(61.53199768066406), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.10999870300293), UNDEF(0x0), FLOAT(5.9589996337890625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.243000030517578), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.99800109863281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.472991943359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(51.58399963378906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.65399169921875), UNDEF(0x0), FLOAT(5.352998733520508), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.05499267578125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.49699401855469), UNDEF(0x0), FLOAT(354.8819580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.623992919921875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.81098937988281), UNDEF(0x0), FLOAT(357.81201171875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.81498718261719), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.9010009765625), UNDEF(0x0), FLOAT(353.407958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.65998840332031), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.79499816894531), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(50.51899719238281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.00599670410156), UNDEF(0x0), FLOAT(10.197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(55.485992431640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.81599426269531), UNDEF(0x0), FLOAT(350.0189208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.31700134277344), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.470001220703125), UNDEF(0x0), FLOAT(3.2360000610351562), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.68798828125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.82598876953125), UNDEF(0x0), FLOAT(6.967998504638672), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41435), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41052), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.998992919921875), UNDEF(0x0), FLOAT(7.119998931884766), UNDEF(0x0), FLOAT(51.98799133300781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.125), UNDEF(0x0), FLOAT(11.430000305175781), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.154998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.998992919921875), UNDEF(0x0), FLOAT(7.119998931884766), UNDEF(0x0), FLOAT(51.98799133300781), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.812000274658203), UNDEF(0x0), FLOAT(-10.455997467041016), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.241996765136719), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.718994140625), UNDEF(0x0), FLOAT(7.510000228881836), UNDEF(0x0), FLOAT(48.01799011230469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9790000915527344), UNDEF(0x0), FLOAT(-121.39999389648438), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5739998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.446990966796875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(60.62199401855469), UNDEF(0x0), FLOAT(182.5799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.81498718261719), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.9010009765625), UNDEF(0x0), FLOAT(353.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.006988525390625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(46.933990478515625), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Special operations forces in white... The very best', UNDEF(0x0), INT(10), UNDEF(0x0), 'they have to offer, it appears.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Heehee. Don't think I'll be able to get the drop on", UNDEF(0x0), INT(10), UNDEF(0x0), 'them like I did the last bunch.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.28999328613281), UNDEF(0x0), FLOAT(7.368000030517578), UNDEF(0x0), FLOAT(60.516998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), FLOAT(-34.050994873046875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7219996452331543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.99800109863281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.472991943359375), UNDEF(0x0), FLOAT(359.993896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(51.87199401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.62599182128906), UNDEF(0x0), FLOAT(6.979999542236328), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.097991943359375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.33699035644531), UNDEF(0x0), FLOAT(354.1820068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.55999755859375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.805999755859375), UNDEF(0x0), FLOAT(356.7969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.93598937988281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.91600036621094), UNDEF(0x0), FLOAT(351.659912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(51.98899841308594), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.54798889160156), UNDEF(0x0), FLOAT(3.104999542236328), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(50.39898681640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.98799133300781), UNDEF(0x0), FLOAT(13.11199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(55.62799072265625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.71299743652344), UNDEF(0x0), FLOAT(347.0360107421875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(51.98399353027344), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(47.33799743652344), UNDEF(0x0), FLOAT(5.261999130249023), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(50.6510009765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.48799133300781), UNDEF(0x0), FLOAT(9.491996765136719), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E[3#250w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39628), UNDEF(0x0), "I won't claim we're in the right, here. In the end,", UNDEF(0x0), INT(10), UNDEF(0x0), "that's just a matter of perspective.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(46.82099914550781), UNDEF(0x0), FLOAT(7.354000091552734), UNDEF(0x0), FLOAT(61.60198974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3209996223449707), UNDEF(0x0), FLOAT(42.24598693847656), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1469993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), 'Alpha Unit Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62993), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39629), UNDEF(0x0), "We're the Republic's civil servants and her soldiers.", UNDEF(0x0), INT(10), UNDEF(0x0), "So long as that's true, there's no cause to falter.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), 'Alpha Unit Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62992), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39630), UNDEF(0x0), 'We simply follow the leader elected by the people', UNDEF(0x0), INT(10), UNDEF(0x0), 'and carry out our duty to protect national security.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.87998962402344), UNDEF(0x0), FLOAT(7.365999221801758), UNDEF(0x0), FLOAT(51.800994873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.913000106811523), UNDEF(0x0), FLOAT(-169.7559814453125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6919994354248047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.4949951171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.506988525390625), UNDEF(0x0), FLOAT(182.5799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.485992431640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.07398986816406), UNDEF(0x0), FLOAT(180.302978515625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Heh... Least your heart's in the right place.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'I suspect they have undergone an intensive version of', UNDEF(0x0), INT(10), UNDEF(0x0), "Marduk's training program.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Then we'll need to be on the lookout for them using", UNDEF(0x0), INT(10), UNDEF(0x0), 'shard commands and coordinating with those mechs!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'D-Does that mean you learned combat tactics from', UNDEF(0x0), INT(10), UNDEF(0x0), 'my brother—Kasim Al-Fayed?!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.56599426269531), UNDEF(0x0), FLOAT(7.292999267578125), UNDEF(0x0), FLOAT(60.83799743652344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.189999580383301), UNDEF(0x0), FLOAT(25.43000030517578), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5469999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39631), UNDEF(0x0), 'That we did. He drilled the basics of localized warfare', UNDEF(0x0), INT(10), UNDEF(0x0), 'right into our heads.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39632), UNDEF(0x0), "<S5>And now, it's the end of the road for", UNDEF(0x0), INT(10), UNDEF(0x0), 'you, spriggan!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39633), UNDEF(0x0), "<S5>Troops, Formation Delta! Let's bring", UNDEF(0x0), INT(10), UNDEF(0x0), 'a swift end to this!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Alpha Unit Members', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_0#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40407), UNDEF(0x0), "<S6>Ma'am, yes, ma'am!", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_10_00

    CallFunction("EVENT_BEGIN", [INT(1028)])
    CallFunction("camera_lookat", [subtract(FLOAT(181.0), FLOAT(128.5)), add(FLOAT(-5.799999237060547), INT(13)), add(FLOAT(-222.0), INT(270)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.19999885559082), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.924999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_4_08'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_4_08_01'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_4_08_02'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_041', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr9990', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(120), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(147), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(120), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(147), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62990), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62991), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62992), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62993), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62994), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62995), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(120), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(501), INT(147), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(502), INT(62990), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(503), INT(62991), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(504), INT(62992), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(505), INT(62993), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(506), INT(62994), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(507), INT(62995), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(0.0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvUdegumiFLoop', INT(0)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvWait2Loop', INT(0)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniBtlWait', INT(0)])
    Command("SetAnimation", [INT(62990), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniBtlWait', INT(0)])
    Command("SetAnimation", [INT(62991), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniBtlWait', INT(0)])
    Command("SetAnimation", [INT(62992), INT(3), 'AniAttachWeapon', INT(0)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniBtlWait', INT(0)])
    Command("SetAnimation", [INT(62993), INT(3), 'AniAttachWeapon', INT(0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(120), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(147), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(49.52198791503906), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(52.037994384765625), FLOAT(6.0), FLOAT(48.58099365234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(53.94099426269531), FLOAT(6.0), FLOAT(48.04499816894531), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.44999694824219), FLOAT(6.0), FLOAT(45.79899597167969), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.446990966796875), FLOAT(6.0), FLOAT(44.78099060058594), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.6199951171875), FLOAT(6.0), FLOAT(47.0159912109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(51.024993896484375), FLOAT(6.0), FLOAT(47.45098876953125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(54.97499084472656), FLOAT(6.0), FLOAT(46.45599365234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(52.27899169921875), FLOAT(6.046998977661133), FLOAT(44.050994873046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(51.537994384765625), FLOAT(6.0), FLOAT(45.44099426269531), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.49598693847656), FLOAT(6.0), FLOAT(61.42698669433594), FLOAT(181.52996826171875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.485992431640625), FLOAT(6.0), FLOAT(61.07398986816406), FLOAT(177.62396240234375)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(55.66400146484375), FLOAT(6.0), FLOAT(65.72799682617188), FLOAT(187.38299560546875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(59.6719970703125), FLOAT(6.0), FLOAT(63.14698791503906), FLOAT(196.5419921875)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(51.38800048828125), FLOAT(6.0), FLOAT(64.74298095703125), FLOAT(176.14794921875)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(46.64898681640625), FLOAT(6.0), FLOAT(61.66600036621094), FLOAT(164.9129638671875)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(57.511993408203125), FLOAT(6.0), FLOAT(69.05697631835938), FLOAT(188.79095458984375)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(48.62199401855469), FLOAT(6.0), FLOAT(71.15298461914062), FLOAT(173.63995361328125)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(51.438995361328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(61.141998291015625), FLOAT(180.0)])
    CallFunction("CHR_ERASE", [INT(40000)])
    CallFunction("CHR_ERASE", [LoadVar("VAR_0")])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(51.438995361328125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(52.037994384765625), FLOAT(6.0), FLOAT(50.90699768066406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(53.94099426269531), FLOAT(6.0), FLOAT(50.602996826171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(53.44999694824219), FLOAT(6.0), FLOAT(49.28399658203125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(54.446990966796875), FLOAT(6.0), FLOAT(48.593994140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(52.6199951171875), FLOAT(6.0), FLOAT(49.972991943359375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(51.024993896484375), FLOAT(6.0), FLOAT(50.17999267578125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(54.97499084472656), FLOAT(6.0), FLOAT(49.90199279785156), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(52.27899169921875), FLOAT(6.0), FLOAT(48.444000244140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(51.537994384765625), FLOAT(6.0), FLOAT(49.20399475097656), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_70"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(0), LoadResult(0)])

    Label("Loc_70")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_71"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(2), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_72"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(3), LoadResult(0)])

    Label("Loc_72")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_73"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(4), LoadResult(0)])

    Label("Loc_73")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_74"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(5), LoadResult(0)])

    Label("Loc_74")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_75"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(6), LoadResult(0)])

    Label("Loc_75")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_76"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(10), LoadResult(0)])

    Label("Loc_76")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_77"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(11), LoadResult(0)])

    Label("Loc_77")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_78"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(12), LoadResult(0)])

    Label("Loc_78")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_79"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(19), LoadResult(0)])

    Label("Loc_79")

    CallFunction("chr_turn_to", [INT(120), FLOAT(204.59796142578125), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(147), FLOAT(162.845947265625), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62990), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62991), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62992), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62993), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62994), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62995), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(120), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(147), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(52.83099365234375), FLOAT(7.2649993896484375), FLOAT(51.75498962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.4169998168945312), FLOAT(167.42095947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7939996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.00099182128906), FLOAT(7.334999084472656), FLOAT(51.80198669433594), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.6440000534057617), FLOAT(161.79400634765625), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7969999313354492), INT(6), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(6), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(38010)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(120), 'Voz'])
    Command("Cmd_text_06", [INT(120), '<#E_2#M_2#B_0>', INT(11), INT(39616), 'Então vocês vieram, afinal de contas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(120), ''])
    CallFunction("chr_set_display_name", [INT(147), 'Voz'])
    Command("Cmd_text_06", [INT(147), '<#E_2#M_2#B_0>', INT(11), INT(39617), 'Não que seja realmente uma surpresa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(147), ''])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(53.04399108886719), FLOAT(7.1529998779296875), FLOAT(54.37300109863281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.507999420166016), FLOAT(-1.9829998016357422), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.532999038696289), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.04399108886719), FLOAT(7.1529998779296875), FLOAT(54.37300109863281), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.613999366760254), FLOAT(8.301998138427734), FLOAT(3.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.532999038696289), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(5), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_stop_move", [INT(10), INT(0)])
    CallFunction("chr_stop_move", [INT(11), INT(0)])
    CallFunction("chr_stop_move", [INT(12), INT(0)])
    CallFunction("chr_stop_move", [INT(19), INT(0)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniWait', INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(52.037994384765625), FLOAT(6.0), FLOAT(50.90699768066406), INT(0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(53.94099426269531), FLOAT(6.0), FLOAT(50.602996826171875), INT(0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.44999694824219), FLOAT(6.0), FLOAT(49.28399658203125), INT(0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.446990966796875), FLOAT(6.0), FLOAT(48.593994140625), INT(0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.683990478515625), FLOAT(6.0), FLOAT(49.79399108886719), INT(0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(51.024993896484375), FLOAT(6.0), FLOAT(50.17999267578125), INT(0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(54.97499084472656), FLOAT(6.0), FLOAT(49.90199279785156), INT(0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(52.27899169921875), FLOAT(6.0), FLOAT(48.444000244140625), INT(0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(51.537994384765625), FLOAT(6.0), FLOAT(49.20399475097656), INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_turn_to_chr", [INT(2), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(3), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(4), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(5), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(6), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(10), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(11), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(12), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(19), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(120), INT(0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(147), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(120), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(51.97698974609375), FLOAT(7.267000198364258), FLOAT(51.47599792480469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5369997024536133), FLOAT(156.8809814453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9539999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(19)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Segunda-Tenente Kaela...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvTemune', INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'E o Subtenente Cody... Então vocês dois estavam', INT(10), 'nos esperando.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.037994384765625), FLOAT(7.559999465942383), FLOAT(51.582000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.244998931884766), FLOAT(151.615966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.488999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Faz uns dias. O reforço de vocês salvou nossa', INT(10), 'pele lá no parque memorial.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_A#B_0>', 'Só deixa esse pequeno impasse muito mais', INT(10), 'constrangedor para ambos os lados, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(52.608001708984375), FLOAT(7.511999130249023), FLOAT(61.00299072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.865999698638916), FLOAT(44.32899475097656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.747999668121338), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(147), '#E[1]#M_A#B_0'])
    CallFunction("chr_look_dir", [INT(147), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(147), '<#E[1]#M_A#B_0>', INT(11), INT(39618), 'Heh... Pelo menos dá pra dizer que vocês mantêm', INT(10), 'suas convicções.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(147), INT(0), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(147), '<#E_0#M_2#B_0>', INT(11), INT(39619), 'O fato é que estamos mantendo civis em', INT(10), 'cárcere privado, mesmo QUE uma delas seja a', INT(10), 'filha do presidente.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvUdegumiFTeburi', INT(-1)])
    Command("Cmd_text_06", [INT(120), '<#E_0#M_2#B_0>', INT(11), INT(39620), 'Nesse aspecto, foi o CID que mudou o discurso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(120), '<#L[1]#G[4]#M_0#B_0>', INT(11), INT(39621), 'Talvez tivéssemos mais princípios quando', INT(10), 'operávamos disfarçados como espiões no Império.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(50.39799499511719), FLOAT(7.069999694824219), FLOAT(50.02099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.17299997806549072), FLOAT(15.691997528076172), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1359996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(50.39799499511719), FLOAT(7.069999694824219), FLOAT(50.02099609375), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5239996910095215), FLOAT(18.462997436523438), FLOAT(1.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1359996795654297), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(20), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(120), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvWait2', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E[1]#M_2#B_0>', '<K>Então você admite isso, mas bloqueia nosso caminho mesmo assim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0>', '<K>O senso de dever de vocês como soldados e agentes', INT(10), 'de inteligência de Calvard é tão forte assim?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.47599792480469), FLOAT(7.455999374389648), FLOAT(61.36000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.366999626159668), FLOAT(35.80400085449219), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2569999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(120), '#L[1]#G[2]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(120), INT(-10), INT(20), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvUdegumiFEnd', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(120), '<#L[1]#G[2]#M_0#B_0>', INT(11), INT(39622), 'Isso é parte, mas meu irmão e eu devemos muito', INT(10), 'ao Presidente Gramheart por tudo que ele fez por nós.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(120), INT(0), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(120), '<#E_8#M_0#B_0>', INT(11), INT(39623), 'Como relevar o fato de termos sido manipulados', INT(10), 'durante o golpe ilusório, pra começar.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(52.49598693847656), FLOAT(7.546998977661133), FLOAT(60.96699523925781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.531000137329102), FLOAT(-26.263999938964844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3329997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(147), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvWait', INT(0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<KR>Heh... Justo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(147), '#L[1]#G[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(147), INT(-20), INT(0), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvTemune', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(147), '<#L[1]#G[1]#M_2#B_0>', INT(11), INT(39624), 'Por mais que eu tenha grande estima pelo ex-presidente', INT(10), 'Rocksmith, dívida é dívida. E tenho que admitir,', INT(10), 'o Presidente Gramheart é um homem incrível.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(147), '<#L_0#G[5]#M_4#B_0>', INT(11), INT(39625), 'Quanto mais eu trabalhava com ele, mais certeza tinha', INT(10), 'de que ele não está agindo por interesse próprio.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(147), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(147), INT(0), INT(0), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvTemuneEnd', INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(147), '<#E_2#M_2#B_0>', INT(11), INT(39626), 'É por essa razão que pedi à Chefe de Divisão Kilika', INT(10), 'para servir como guarda-costas do Sr. Rocksmith na minha', INT(10), 'ausência.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(52.05400085449219), FLOAT(7.279998779296875), FLOAT(60.75299072265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.11499997973442078), FLOAT(167.18896484375), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5979995727539062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.91499328613281), FLOAT(6.0), FLOAT(51.472991943359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(51.87599182128906), FLOAT(6.0), FLOAT(50.9219970703125), FLOAT(5.352998733520508)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.60499572753906), FLOAT(6.0), FLOAT(49.28999328613281), FLOAT(357.81201171875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.61698913574219), FLOAT(6.0), FLOAT(49.795989990234375), FLOAT(1.5799999237060547)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_4#M_2#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd', INT(-1)])
    CallFunction("EMO_PA", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(4), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(6), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(10), '#E_4#M_2#B_0'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvWait2End', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_PA", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("EMO_PA", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(19), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(51.55299377441406), FLOAT(7.423999786376953), FLOAT(49.31098937988281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.163999557495117), FLOAT(-154.91400146484375), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4769997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.03399658203125), FLOAT(6.0), FLOAT(50.610992431640625), FLOAT(354.8819580078125)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.4949951171875), FLOAT(6.0), FLOAT(61.42999267578125), FLOAT(182.5799560546875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.485992431640625), FLOAT(6.0), FLOAT(61.07398986816406), FLOAT(175.36700439453125)])
    CallFunction("chr_face", [INT(19), '#E[3]#M_2#B_0'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvUdegumiF', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(19), '<#E[3]#M_2#B_0>', 'Entendo... Isso explicaria por que ela decidiu', INT(10), 'se afastar desse assunto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(54.128997802734375), FLOAT(7.494998931884766), FLOAT(50.63600158691406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.5230000019073486), FLOAT(150.47900390625), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7709999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("chr_face", [INT(19), '#E_0#M_2#B_0'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Ela também foi explorada durante o incidente em', INT(10), 'março... A vergonha resultante pode ser um fator também.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2', INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0>', 'Mas mesmo sem a Andorinha Voadora, vocês ainda', INT(10), 'estão doidos pra cair na porrada, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.46099853515625), FLOAT(7.454999923706055), FLOAT(61.30400085449219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.011999130249023), FLOAT(-10.880996704101562), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1770000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.490997314453125), FLOAT(7.456998825073242), FLOAT(61.30699157714844), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.011999130249023), FLOAT(-10.880996704101562), FLOAT(4.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1770000457763672), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(20), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("chr_face", [INT(120), '#L[1]#G[3]#M_2#B_0'])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvHuan', INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(120), '<#L[1#100w0[autoL0]]#G[3]#M_2#B_0>', INT(11), INT(39627), 'Isso mesmo. Faremos tudo ao nosso alcance para', INT(10), 'parar vocês!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvGourei', INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_lookat", [FLOAT(52.9739990234375), FLOAT(7.14900016784668), FLOAT(61.53199768066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.929999828338623), FLOAT(-0.9069998264312744), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.071000099182129), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(52.9739990234375), FLOAT(7.025999069213867), FLOAT(61.53199768066406), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.10999870300293), FLOAT(5.9589996337890625), FLOAT(4.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.243000030517578), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(5), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.99800109863281), FLOAT(6.0), FLOAT(51.472991943359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(51.58399963378906), FLOAT(6.0), FLOAT(50.65399169921875), FLOAT(5.352998733520508)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.05499267578125), FLOAT(6.0), FLOAT(50.49699401855469), FLOAT(354.8819580078125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.623992919921875), FLOAT(6.0), FLOAT(48.81098937988281), FLOAT(357.81201171875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.81498718261719), FLOAT(6.0), FLOAT(47.9010009765625), FLOAT(353.407958984375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.65998840332031), FLOAT(6.0), FLOAT(49.79499816894531), FLOAT(1.5799999237060547)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(50.51899719238281), FLOAT(6.0), FLOAT(50.00599670410156), FLOAT(10.197998046875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(55.485992431640625), FLOAT(6.0), FLOAT(49.81599426269531), FLOAT(350.0189208984375)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(52.31700134277344), FLOAT(6.0), FLOAT(47.470001220703125), FLOAT(3.2360000610351562)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(51.68798828125), FLOAT(6.0), FLOAT(48.82598876953125), FLOAT(6.967998504638672)])
    CallFunction("chr_face", [INT(147), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(147), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(62990), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62991), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62992), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62993), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62994), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62995), FLOAT(1.0), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62990), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62991), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62992), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62993), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62994), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62995), FLOAT(0.8999998569488525), INT(0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41435), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(62995), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_set_stealth", [INT(62990), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_stealth", [INT(62991), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_set_stealth", [INT(62994), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_set_stealth", [INT(62992), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_stealth", [INT(62993), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(0.0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvGoureiEnd', INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("SetAnimation", [INT(120), INT(2), 'AniBtlArmed', FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41052), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_play_battle_bgmset", [INT(20), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(52.998992919921875), FLOAT(7.119998931884766), FLOAT(51.98799133300781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.125), FLOAT(11.430000305175781), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.154998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(52.998992919921875), FLOAT(7.119998931884766), FLOAT(51.98799133300781), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.812000274658203), FLOAT(-10.455997467041016), FLOAT(4.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.241996765136719), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlArmed', INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(54.718994140625), FLOAT(7.510000228881836), FLOAT(48.01799011230469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.9790000915527344), FLOAT(-121.39999389648438), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5739998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.446990966796875), FLOAT(6.0), FLOAT(60.62199401855469), FLOAT(182.5799560546875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.81498718261719), FLOAT(6.0), FLOAT(47.9010009765625), FLOAT(353.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(52.006988525390625), FLOAT(6.0), FLOAT(46.933990478515625), FLOAT(5.0)])
    CallFunction("chr_reset_dynamic_bone", [INT(5), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(12), INT(10), INT(1)])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', 'Forças de operações especiais de branco... A elite', INT(10), 'que eles têm a oferecer, ao que parece.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_2#M_0#B_0>', 'Hihi. Não acho que vou conseguir pegar eles', INT(10), 'de surpresa como fiz com o último grupo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.28999328613281), FLOAT(7.368000030517578), FLOAT(60.516998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.5), FLOAT(-34.050994873046875), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7219996452331543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.99800109863281), FLOAT(6.0), FLOAT(51.472991943359375), FLOAT(359.993896484375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(51.87199401855469), FLOAT(6.0), FLOAT(50.62599182128906), FLOAT(6.979999542236328)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.097991943359375), FLOAT(6.0), FLOAT(50.33699035644531), FLOAT(354.1820068359375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.55999755859375), FLOAT(6.0), FLOAT(48.805999755859375), FLOAT(356.7969970703125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.93598937988281), FLOAT(6.0), FLOAT(47.91600036621094), FLOAT(351.659912109375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(51.98899841308594), FLOAT(6.0), FLOAT(49.54798889160156), FLOAT(3.104999542236328)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(50.39898681640625), FLOAT(6.0), FLOAT(49.98799133300781), FLOAT(13.11199951171875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(55.62799072265625), FLOAT(6.0), FLOAT(49.71299743652344), FLOAT(347.0360107421875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(51.98399353027344), FLOAT(6.0), FLOAT(47.33799743652344), FLOAT(5.261999130249023)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(50.6510009765625), FLOAT(6.0), FLOAT(48.48799133300781), FLOAT(9.491996765136719)])
    CallFunction("chr_turn_to_chr", [INT(0), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(2), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(3), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(4), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(5), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(6), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(10), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(11), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(12), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(19), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_face", [INT(120), '#E[3]#M_2#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(120), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(120), '<#E[3#250w2[autoE2]]#M_2#B_0>', INT(11), INT(39628), 'Não vou dizer que estamos certos aqui. No fim,', INT(10), 'isso é apenas uma questão de perspectiva.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(46.82099914550781), FLOAT(7.354000091552734), FLOAT(61.60198974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.3209996223449707), FLOAT(42.24598693847656), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1469993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_display_name", [INT(62993), 'Membro da Unidade Alfa'])
    Command("Cmd_text_06", [INT(62993), '<#E_0#M_0#B_0>', INT(11), INT(39629), 'Somos servidores públicos da República e seus soldados.', INT(10), 'Enquanto isso for verdade, não há motivo para hesitar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62992), 'Membro da Unidade Alfa'])
    Command("Cmd_text_06", [INT(62992), '<#E_0#M_0#B_0>', INT(11), INT(39630), 'Nós simplesmente seguimos o líder eleito pelo povo', INT(10), 'e cumprimos nosso dever de proteger a segurança nacional.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("camera_lookat", [FLOAT(52.87998962402344), FLOAT(7.365999221801758), FLOAT(51.800994873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.913000106811523), FLOAT(-169.7559814453125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6919994354248047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.4949951171875), FLOAT(6.0), FLOAT(61.506988525390625), FLOAT(182.5799560546875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.485992431640625), FLOAT(6.0), FLOAT(61.07398986816406), FLOAT(180.302978515625)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', 'Heh... Pelo menos o coração de vocês está no lugar certo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Suspeito que eles tenham passado por uma versão', INT(10), 'intensiva do programa de treinamento da Marduk.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Então precisaremos ficar atentos a eles usando', INT(10), 'comandos de shard e coordenando com esses mechas!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0>', 'I-Isso significa que vocês aprenderam táticas de', INT(10), 'combate com meu irmão — Kasim Al-Fayed?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(52.56599426269531), FLOAT(7.292999267578125), FLOAT(60.83799743652344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.189999580383301), FLOAT(25.43000030517578), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5469999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(147), '<#E_2#M_4#B_0>', INT(11), INT(39631), 'Aprendemos sim. Ele gravou o básico da guerra', INT(10), 'localizada direto nas nossas cabeças.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(147), '<#E_6#M_6#B_0>', INT(11), INT(39632), '<S5>E agora, é o fim da linha para', INT(10), 'você, spriggan!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(120), '<#E_6#M_2#B_0>', INT(11), INT(39633), '<S5>Tropas, Formação Delta! Vamos acabar', INT(10), 'logo com isso!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), FLOAT(0.0), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_display_name", [INT(62990), 'Membros da Unidade Alfa'])
    Command("Cmd_text_06", [INT(62990), '<#E_0#M_6#B_0>', INT(11), INT(40407), '<S6>Senhora, sim, senhora!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(62990), ''])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1afce
    set_current_function("EV_04_10_00_END")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_04_10_00', UNDEF(0x0), 'btl_EV_04_10_00', UNDEF(0x0)],
    )

#Instructions EV_04_10_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_EV_04_10_00', 'btl_EV_04_10_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1affe
    set_current_function("EV_04_10_01")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(1029), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.19999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.924999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0760b', UNDEF(0x0), 'chr0760c_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0760b', UNDEF(0x0), 'chr0760c_c01_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0760b', UNDEF(0x0), 'chr0760c_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0760b', UNDEF(0x0), 'chr0760c_c01_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'mon2005_c10', UNDEF(0x0), 'mon2005_c10_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'mon2005_c10', UNDEF(0x0), 'mon2005_c10_10', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), 'chr0330_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.99800109863281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.23899841308594), UNDEF(0x0), FLOAT(359.991943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(51.67298889160156), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.46598815917969), UNDEF(0x0), FLOAT(9.21099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.230987548828125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.102996826171875), UNDEF(0x0), FLOAT(351.7669677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.6510009765625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.886993408203125), UNDEF(0x0), FLOAT(356.159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(55.253997802734375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.68199157714844), UNDEF(0x0), FLOAT(348.3519287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.37098693847656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.03498840332031), UNDEF(0x0), FLOAT(3.3809995651245117), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(49.78099060058594), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.753997802734375), UNDEF(0x0), FLOAT(19.915000915527344), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(56.207000732421875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.47898864746094), UNDEF(0x0), FLOAT(340.6719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(51.41600036621094), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.50799560546875), UNDEF(0x0), FLOAT(7.429998397827148), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(50.740997314453125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.18299865722656), UNDEF(0x0), FLOAT(12.18499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.20500183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.78199768066406), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.48399353027344), UNDEF(0x0), FLOAT(184.52899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.15998840332031), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.045989990234375), UNDEF(0x0), FLOAT(175.010986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(55.85899353027344), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(66.13897705078125), UNDEF(0x0), FLOAT(194.240966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(59.6719970703125), UNDEF(0x0), FLOAT(6.031000137329102), UNDEF(0x0), FLOAT(63.14698791503906), UNDEF(0x0), FLOAT(220.0989990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(50.82499694824219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(64.9329833984375), UNDEF(0x0), FLOAT(170.40997314453125), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(46.64898681640625), UNDEF(0x0), FLOAT(6.031000137329102), UNDEF(0x0), FLOAT(61.66600036621094), UNDEF(0x0), FLOAT(135.43896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(57.511993408203125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(69.05697631835938), UNDEF(0x0), FLOAT(198.07098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(48.62199401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(71.15298461914062), UNDEF(0x0), FLOAT(164.64599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(52.99699401855469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.141998291015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.32099914550781), UNDEF(0x0), FLOAT(6.98499870300293), UNDEF(0x0), FLOAT(55.31498718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4860000610351562), UNDEF(0x0), FLOAT(-14.66299819946289), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.687999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.32099914550781), UNDEF(0x0), FLOAT(6.98499870300293), UNDEF(0x0), FLOAT(55.31498718261719), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7879998683929443), UNDEF(0x0), FLOAT(-9.140998840332031), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.218999862670898), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(38010), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[7]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.96199035644531), UNDEF(0x0), FLOAT(6.546998977661133), UNDEF(0x0), FLOAT(64.51699829101562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1079998016357422), UNDEF(0x0), FLOAT(62.128997802734375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4489994049072266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Alpha Unit Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39634), UNDEF(0x0), '<W800>C-Curses...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'Alpha Unit Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40453), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39635), UNDEF(0x0), "<W800>We just can't measure up to them... And not just in", UNDEF(0x0), INT(10), UNDEF(0x0), 'terms of strength...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.904998779296875), UNDEF(0x0), FLOAT(6.2239990234375), UNDEF(0x0), FLOAT(66.4019775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.076000213623047), UNDEF(0x0), FLOAT(148.0159912109375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.98500061035156), UNDEF(0x0), FLOAT(6.312999725341797), UNDEF(0x0), FLOAT(66.4539794921875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.687000274658203), UNDEF(0x0), FLOAT(145.29595947265625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.049999237060547), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeadLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41422), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.31298828125), UNDEF(0x0), FLOAT(6.877998352050781), UNDEF(0x0), FLOAT(60.43998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.91299819946289), UNDEF(0x0), FLOAT(40.27299499511719), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#L[1]#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#L[1]#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39636), UNDEF(0x0), '<W700>You have us beat... In will and determination, too,', UNDEF(0x0), INT(10), UNDEF(0x0), 'probably...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#L[#80s6]#G[#80s5]#M_2#B[4]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39637), UNDEF(0x0), '<W600>No matter how much respect I hold for President', UNDEF(0x0), INT(10), UNDEF(0x0), 'Gramheart...that project of his just has too many', UNDEF(0x0), INT(10), UNDEF(0x0), 'unknowns...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.11299133300781), UNDEF(0x0), FLOAT(7.522998809814453), UNDEF(0x0), FLOAT(53.44898986816406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5319995880126953), UNDEF(0x0), FLOAT(132.1669921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7569999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(70), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '...Even for you, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'It would seem that only a select few know the full', UNDEF(0x0), INT(10), UNDEF(0x0), 'breadth of what it entails.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.718994140625), UNDEF(0x0), FLOAT(6.660999298095703), UNDEF(0x0), FLOAT(61.0260009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.97100067138672), UNDEF(0x0), FLOAT(44.105987548828125), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1329998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(50.27198791503906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.58599853515625), UNDEF(0x0), FLOAT(18.909996032714844), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(55.77398681640625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.334991455078125), UNDEF(0x0), FLOAT(341.6239013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#L[1]#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#L[#80s1]#G[#80s4]#M_2#B[6]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39638), UNDEF(0x0), "<W600>That's right... Mr. Kincaid is likely the only one in", UNDEF(0x0), INT(10), UNDEF(0x0), 'the CID who does...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#L_5#G[4]#M_2#B[6]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39639), UNDEF(0x0), '<W800>Maybe those of you who have some history with him', UNDEF(0x0), INT(10), UNDEF(0x0), 'will find a way to get through to the man.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#L_0#G[1]#M_2#B[4]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0211Equ0300', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv33145', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.6929931640625), UNDEF(0x0), FLOAT(6.857999801635742), UNDEF(0x0), FLOAT(61.05299377441406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.39399719238281), UNDEF(0x0), FLOAT(142.82098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40221), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41060), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.72999572753906), UNDEF(0x0), FLOAT(7.315999984741211), UNDEF(0x0), FLOAT(50.95399475097656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.471999168395996), UNDEF(0x0), FLOAT(18.666000366210938), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0689992904663086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.792999267578125), UNDEF(0x0), FLOAT(7.286998748779297), UNDEF(0x0), FLOAT(50.93199157714844), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(19.90099334716797), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.071000099182129), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(19), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.7869873046875), UNDEF(0x0), FLOAT(7.404998779296875), UNDEF(0x0), FLOAT(50.4010009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.18699836730957), UNDEF(0x0), FLOAT(-144.4549560546875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.94200134277344), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.00299072265625), UNDEF(0x0), FLOAT(3.2259998321533203), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(53.06098937988281), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.23899841308594), UNDEF(0x0), FLOAT(359.992919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(51.058990478515625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.55299377441406), UNDEF(0x0), FLOAT(7.132999420166016), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L[7]#G[0]#M_8#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L[7]#G[0]#M_8#B_0>', UNDEF(0x0), 'This is...the room where Agnès and Dominique are?!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.493988037109375), UNDEF(0x0), FLOAT(7.329999923706055), UNDEF(0x0), FLOAT(52.957000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.14999771118164), UNDEF(0x0), FLOAT(-154.89898681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4319992065429688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.18199157714844), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.59999084472656), UNDEF(0x0), FLOAT(185.4169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.15998840332031), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.045989990234375), UNDEF(0x0), FLOAT(173.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_4#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(120), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.39698791503906), UNDEF(0x0), FLOAT(6.875), UNDEF(0x0), FLOAT(60.545989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6699998378753662), UNDEF(0x0), FLOAT(18.218994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2960000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), INT(85), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[#60s3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), '<#E[3#100w2[autoE2]]#M_0#B[0#20w7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39640), UNDEF(0x0), "<W600>Yep... They're being held on Floor L3, down below,", UNDEF(0x0), INT(10), UNDEF(0x0), 'in a rest area off to one end...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[#60s1]#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Kaela... Cody...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<KR>So you planned on it going this way from the start.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(120), UNDEF(0x0), '<#E[#60s9#120w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39641), UNDEF(0x0), "<W500>Haha... Once you've safely completed your rescue...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Get some answers out of the president and the', UNDEF(0x0), INT(10), UNDEF(0x0), 'others...', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41053), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(41422), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.16400146484375), UNDEF(0x0), FLOAT(6.330999374389648), UNDEF(0x0), FLOAT(61.49299621582031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.14299774169922), UNDEF(0x0), FLOAT(109.552978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3429994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.15299987792969), UNDEF(0x0), FLOAT(6.255998611450195), UNDEF(0x0), FLOAT(61.46199035644531), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.883995056152344), UNDEF(0x0), FLOAT(110.406982421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.366999626159668), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.76399230957031), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.23899841308594), UNDEF(0x0), FLOAT(359.992919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.058990478515625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.43699645996094), UNDEF(0x0), FLOAT(8.676998138427734), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.28399658203125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.11000061035156), UNDEF(0x0), FLOAT(352.2259521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.64299011230469), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.95098876953125), UNDEF(0x0), FLOAT(356.3509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.47099304199219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.52799987792969), UNDEF(0x0), FLOAT(348.85791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.62599182128906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.358001708984375), UNDEF(0x0), FLOAT(3.2259998321533203), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(50.94099426269531), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.082000732421875), UNDEF(0x0), FLOAT(18.909996032714844), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(55.11199951171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.114990234375), UNDEF(0x0), FLOAT(341.6239013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(51.87699890136719), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.946990966796875), UNDEF(0x0), FLOAT(7.132999420166016), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.378997802734375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.75099182128906), UNDEF(0x0), FLOAT(11.631999969482422), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(147), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(53.73500061035156), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.54798889160156), UNDEF(0x0), FLOAT(185.4169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(52.15199279785156), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(61.17498779296875), UNDEF(0x0), FLOAT(173.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(120), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(147), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(120), UNDEF(0x0), '#E[1]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(147), UNDEF(0x0), '#E[1]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(52.01799011230469), UNDEF(0x0), FLOAT(6.303998947143555), UNDEF(0x0), FLOAT(60.572998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.608999252319336), UNDEF(0x0), FLOAT(160.86297607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8629999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(51.88299560546875), UNDEF(0x0), FLOAT(6.303998947143555), UNDEF(0x0), FLOAT(60.519989013671875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.608999252319336), UNDEF(0x0), FLOAT(160.86297607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8629999160766602), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldEnd', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.56700134277344), UNDEF(0x0), FLOAT(7.396999359130859), UNDEF(0x0), FLOAT(51.084991455078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09700000286102295), UNDEF(0x0), FLOAT(-147.449951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4509997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(53.00799560546875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.23199462890625), UNDEF(0x0), FLOAT(1.6889996528625488), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(53.300994873046875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "...You could tell they weren't fully on board with", UNDEF(0x0), INT(10), UNDEF(0x0), "what's going on.", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_2#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Indeed. Yet at the same time, it is evident that they', UNDEF(0x0), INT(10), UNDEF(0x0), 'place much trust in the president.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.87300109863281), UNDEF(0x0), FLOAT(7.472999572753906), UNDEF(0x0), FLOAT(52.24800109863281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6059999465942383), UNDEF(0x0), FLOAT(-29.761993408203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9659996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(117.9749755859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), '<K>We could take all day splitting moral hairs about', UNDEF(0x0), INT(10), UNDEF(0x0), 'this... Better to keep the focus on Agnès and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Dominique.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Yeah, especially after we left everyone behind slinkin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'our way to this point.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Hey, Renne. How much further till wherever those', UNDEF(0x0), INT(10), UNDEF(0x0), "gals are bein' kept?", UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(51.70599365234375), UNDEF(0x0), FLOAT(7.323999404907227), UNDEF(0x0), FLOAT(51.20899963378906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.130000114440918), UNDEF(0x0), FLOAT(-135.96795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2059998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.967987060546875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(53.23199462890625), UNDEF(0x0), FLOAT(144.77899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.058990478515625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.43699645996094), UNDEF(0x0), FLOAT(20.12299346923828), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(54.339996337890625), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.11000061035156), UNDEF(0x0), FLOAT(323.2799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(53.77299499511719), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.95098876953125), UNDEF(0x0), FLOAT(348.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(54.6409912109375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(49.52799987792969), UNDEF(0x0), FLOAT(342.7669677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.62599182128906), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(50.358001708984375), UNDEF(0x0), FLOAT(7.620998382568359), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(50.61698913574219), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(52.082000732421875), UNDEF(0x0), FLOAT(12.785999298095703), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(55.45599365234375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(51.114990234375), UNDEF(0x0), FLOAT(343.6658935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.17799377441406), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.946990966796875), UNDEF(0x0), FLOAT(25.683998107910156), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(51.42399597167969), UNDEF(0x0), FLOAT(7.168998718261719), UNDEF(0x0), FLOAT(51.194000244140625), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHold', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We're approximately halfway there. This floor still", UNDEF(0x0), INT(10), UNDEF(0x0), 'has quite a bit more to it, though.', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.73699951171875), UNDEF(0x0), FLOAT(6.963998794555664), UNDEF(0x0), FLOAT(44.98799133300781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.910999298095703), UNDEF(0x0), FLOAT(-1.3529996871948242), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2059993743896484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(53.49699401855469), UNDEF(0x0), FLOAT(6.963998794555664), UNDEF(0x0), FLOAT(45.0260009765625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.910999298095703), UNDEF(0x0), FLOAT(-1.3529996871948242), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2059993743896484), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(22.45599365234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(52.97898864746094), UNDEF(0x0), FLOAT(11.629997253417969), UNDEF(0x0), FLOAT(99.04998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>We do have a means of suppressing time's advance,", UNDEF(0x0), INT(10), UNDEF(0x0), 'but let us make haste nevertheless.', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyu', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), '<KR>Right! Back to pushing our way through!', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_10_01

    CallFunction("EVENT_BEGIN", [INT(1029)])
    CallFunction("camera_lookat", [subtract(FLOAT(181.0), FLOAT(128.5)), add(FLOAT(-5.799999237060547), INT(13)), add(FLOAT(-222.0), INT(270)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.19999885559082), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.924999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(120), '', '', INT(0)])
    CallFunction("chr_create", [INT(147), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0760b', 'chr0760c_10', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0760b', 'chr0760c_c01_10', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0760b', 'chr0760c_10', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0760b', 'chr0760c_c01_10', INT(0)])
    CallFunction("chr_create", [INT(40455), 'mon2005_c10', 'mon2005_c10_10', INT(0)])
    CallFunction("chr_create", [INT(40456), 'mon2005_c10', 'mon2005_c10_10', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr9990', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(120), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(147), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40000), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(147), 'chr0330_c00', INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(2), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(3), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(4), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(5), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(6), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(10), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(11), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(12), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(19), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(120), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(147), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40451), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40452), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40453), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40454), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40455), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40456), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvBtlDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvDeadLoop', INT(0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvBtlDeadLoop', INT(0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(120), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(147), '#E_6#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.99800109863281), FLOAT(6.0), FLOAT(53.23899841308594), FLOAT(359.991943359375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(51.67298889160156), FLOAT(6.0), FLOAT(52.46598815917969), FLOAT(9.21099853515625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.230987548828125), FLOAT(6.0), FLOAT(52.102996826171875), FLOAT(351.7669677734375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.6510009765625), FLOAT(6.0), FLOAT(50.886993408203125), FLOAT(356.159912109375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(55.253997802734375), FLOAT(6.0), FLOAT(49.68199157714844), FLOAT(348.3519287109375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.37098693847656), FLOAT(6.0), FLOAT(50.03498840332031), FLOAT(3.3809995651245117)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(49.78099060058594), FLOAT(6.0), FLOAT(51.753997802734375), FLOAT(19.915000915527344)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(56.207000732421875), FLOAT(6.0), FLOAT(51.47898864746094), FLOAT(340.6719970703125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(51.41600036621094), FLOAT(6.0), FLOAT(48.50799560546875), FLOAT(7.429998397827148)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(50.740997314453125), FLOAT(6.0), FLOAT(50.18299865722656), FLOAT(12.18499755859375)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(53.20500183105469), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.78199768066406), FLOAT(6.0), FLOAT(61.48399353027344), FLOAT(184.52899169921875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.15998840332031), FLOAT(6.0), FLOAT(61.045989990234375), FLOAT(175.010986328125)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(55.85899353027344), FLOAT(6.0), FLOAT(66.13897705078125), FLOAT(194.240966796875)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(59.6719970703125), FLOAT(6.031000137329102), FLOAT(63.14698791503906), FLOAT(220.0989990234375)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(50.82499694824219), FLOAT(6.0), FLOAT(64.9329833984375), FLOAT(170.40997314453125)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(46.64898681640625), FLOAT(6.031000137329102), FLOAT(61.66600036621094), FLOAT(135.43896484375)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(57.511993408203125), FLOAT(6.0), FLOAT(69.05697631835938), FLOAT(198.07098388671875)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(48.62199401855469), FLOAT(6.0), FLOAT(71.15298461914062), FLOAT(164.64599609375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(52.99699401855469), FLOAT(6.0), FLOAT(61.141998291015625), FLOAT(180.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(40000)])
    CallFunction("CHR_ERASE", [LoadVar("VAR_0")])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("chr_turn_to_chr", [INT(0), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(2), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(3), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(4), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(5), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(6), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(10), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(11), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(12), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(19), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(2), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(3), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(4), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(5), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(6), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(10), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(11), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(12), LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_chr", [INT(19), LoadVar("VAR_0"), INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_turn_to_chr", [INT(120), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(147), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40451), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40452), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40453), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40454), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40455), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(40456), INT(40000), INT(0), INT(0), INT(3)])
    CallFunction("camera_lookat", [FLOAT(53.32099914550781), FLOAT(6.98499870300293), FLOAT(55.31498718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.4860000610351562), FLOAT(-14.66299819946289), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.687999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.32099914550781), FLOAT(6.98499870300293), FLOAT(55.31498718261719), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7879998683929443), FLOAT(-9.140998840332031), FLOAT(3.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.218999862670898), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(0)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniBtlDead', INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(38010)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniBtlDead', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvBtlDead', INT(-1)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvBtlDead', FLOAT(0.5), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(120), '#E[3]#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvBtlDead', FLOAT(0.5), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(147), '#E[7]#M[F]#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(50.96199035644531), FLOAT(6.546998977661133), FLOAT(64.51699829101562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1079998016357422), FLOAT(62.128997802734375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4489994049072266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("chr_set_display_name", [INT(40451), 'Membro da Unidade Alfa'])
    Command("Cmd_text_06", [INT(40451), '<#E_0#M_0#B_0>', INT(11), INT(39634), '<W800>M-Maldição...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40453), INT(80), INT(0), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(40453), 'Membro da Unidade Alfa'])
    Command("Cmd_text_06", [INT(40453), '<#E_0#M_0#B_0>', INT(11), INT(39635), '<W800>Não conseguimos nos comparar a eles... E não só em', INT(10), 'termos de força...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(55.904998779296875), FLOAT(6.2239990234375), FLOAT(66.4019775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.076000213623047), FLOAT(148.0159912109375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(55.98500061035156), FLOAT(6.312999725341797), FLOAT(66.4539794921875), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.687000274658203), FLOAT(145.29595947265625), FLOAT(3.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.049999237060547), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(3), INT(3), INT(-1)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvDeadLoop', INT(0)])
    CallFunction("chr_look_dir", [INT(147), INT(60), INT(0), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41422), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_look_reset", [INT(40451), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(40452), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(40453), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(40454), FLOAT(0.0)])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvTaore1', INT(0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniEvTaore2', INT(0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniEvTaore3', INT(0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvTaore1', INT(0)])
    Command("SetAnimation", [INT(40451), INT(3), 'AniDetachWeapon', INT(0)])
    Command("SetAnimation", [INT(40452), INT(3), 'AniDetachWeapon', INT(0)])
    Command("SetAnimation", [INT(40453), INT(3), 'AniDetachWeapon', INT(0)])
    Command("SetAnimation", [INT(40454), INT(3), 'AniDetachWeapon', INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(52.31298828125), FLOAT(6.877998352050781), FLOAT(60.43998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.91299819946289), FLOAT(40.27299499511719), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(147), '#L[1]#G[1]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(147), INT(80), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(147), '<#L[1]#G[1]#M_2#B_0>', INT(11), INT(39636), '<W700>Vocês nos venceram... Em vontade e determinação,', INT(10), 'provavelmente...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(147), '<#L[#80s6]#G[#80s5]#M_2#B[4]>', INT(11), INT(39637), '<W600>Não importa o quanto eu respeite o Presidente', INT(10), 'Gramheart... esse projeto dele simplesmente tem', INT(10), 'muitas incógnitas...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.11299133300781), FLOAT(7.522998809814453), FLOAT(53.44898986816406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.5319995880126953), FLOAT(132.1669921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7569999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(120), INT(70), INT(0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '...Até pra você, é?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Parece que apenas alguns poucos sabem a', INT(10), 'extensão total do que isso envolve.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.718994140625), FLOAT(6.660999298095703), FLOAT(61.0260009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.97100067138672), FLOAT(44.105987548828125), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1329998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(50.27198791503906), FLOAT(6.0), FLOAT(51.58599853515625), FLOAT(18.909996032714844)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(55.77398681640625), FLOAT(6.0), FLOAT(51.334991455078125), FLOAT(341.6239013671875)])
    CallFunction("chr_look_chr", [INT(0), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(120), INT(0)])
    CallFunction("chr_set_flag", [INT(120), INT(16)])
    CallFunction("chr_face", [INT(120), '#L[1]#G[4]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(120), INT(80), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(120), '<#L[#80s1]#G[#80s4]#M_2#B[6]>', INT(11), INT(39638), '<W600>Isso mesmo... O Sr. Kincaid é provavelmente o único no', INT(10), 'CID que sabe...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(120), '<#L_5#G[4]#M_2#B[6]>', INT(11), INT(39639), '<W800>Talvez aqueles de vocês que têm história com ele', INT(10), 'encontrem um jeito de chegar no homem.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(120), '#L_0#G[1]#M_2#B[4]'])
    Command("SetAnimation", [INT(120), INT(3), 'AniAttachEqu0211Equ0300', INT(0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEv33145', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(53.6929931640625), FLOAT(6.857999801635742), FLOAT(61.05299377441406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(34.39399719238281), FLOAT(142.82098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(120), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(120), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40221), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41060), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(50.72999572753906), FLOAT(7.315999984741211), FLOAT(50.95399475097656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.471999168395996), FLOAT(18.666000366210938), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0689992904663086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(50.792999267578125), FLOAT(7.286998748779297), FLOAT(50.93199157714844), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.0), FLOAT(19.90099334716797), FLOAT(-1.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.071000099182129), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(4), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("chr_look_chr", [INT(120), INT(19), INT(1)])
    CallFunction("chr_look_dir", [INT(120), INT(15), INT(-10), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_reset", [INT(19), INT(1)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvDisarm', INT(-1)])
    CallFunction("wait", [INT(2)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvPhoneLook', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(2), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(3), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(4), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(5), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(6), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(10), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(11), INT(19), INT(1)])
    CallFunction("chr_look_chr", [INT(12), INT(19), INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(50.7869873046875), FLOAT(7.404998779296875), FLOAT(50.4010009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.18699836730957), FLOAT(-144.4549560546875), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.25), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.94200134277344), FLOAT(6.0), FLOAT(50.00299072265625), FLOAT(3.2259998321533203)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(53.06098937988281), FLOAT(6.0), FLOAT(53.23899841308594), FLOAT(359.992919921875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(51.058990478515625), FLOAT(6.0), FLOAT(48.55299377441406), FLOAT(7.132999420166016)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(19), '#L[7]#G[0]#M_8#B_0'])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(19), '<#L[7]#G[0]#M_8#B_0>', 'Essa é... a sala onde a Agnès e a Dominique estão?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(52.493988037109375), FLOAT(7.329999923706055), FLOAT(52.957000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.14999771118164), FLOAT(-154.89898681640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4319992065429688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.18199157714844), FLOAT(6.0), FLOAT(61.59999084472656), FLOAT(185.4169921875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.15998840332031), FLOAT(6.0), FLOAT(61.045989990234375), FLOAT(173.906982421875)])
    CallFunction("chr_face", [INT(120), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(147), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(19), INT(120), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(4), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_chr", [INT(0), INT(120), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(10), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_4#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(12), '#E_4#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(120), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(52.39698791503906), FLOAT(6.875), FLOAT(60.545989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6699998378753662), FLOAT(18.218994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2960000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(120), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(120), INT(0)])
    CallFunction("chr_look_dir", [INT(147), INT(85), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(147), '#E[#60s3]#M_0#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(147), '<#E[3#100w2[autoE2]]#M_0#B[0#20w7]>', INT(11), INT(39640), '<W600>Sim... Elas estão presas no Andar L3, lá embaixo,', INT(10), 'em uma área de descanso num dos cantos...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(147), '#E[#60s1]#M_0#B[7]'])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0>', '<K>Kaela... Cody...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E[1]#M_0#B_0>', '<KR>Então vocês planejaram que fosse assim desde o começo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(120), '<#E[#60s9#120w8[autoE8]]#M_0#B_0>', INT(11), INT(39641), '<W500>Haha... Assim que vocês completarem o resgate em segurança...', INT(10), 'Arranquem algumas respostas do presidente e dos', INT(10), 'outros...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5999999046325684)])
    CallFunction("sound_play_se", [INT(41053), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41422), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(52.16400146484375), FLOAT(6.330999374389648), FLOAT(61.49299621582031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.14299774169922), FLOAT(109.552978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3429994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(52.15299987792969), FLOAT(6.255998611450195), FLOAT(61.46199035644531), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.883995056152344), FLOAT(110.406982421875), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.366999626159668), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(3), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.76399230957031), FLOAT(6.0), FLOAT(53.23899841308594), FLOAT(359.992919921875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(52.058990478515625), FLOAT(6.0), FLOAT(52.43699645996094), FLOAT(8.676998138427734)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.28399658203125), FLOAT(6.0), FLOAT(52.11000061035156), FLOAT(352.2259521484375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.64299011230469), FLOAT(6.0), FLOAT(50.95098876953125), FLOAT(356.3509521484375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.47099304199219), FLOAT(6.0), FLOAT(49.52799987792969), FLOAT(348.85791015625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.62599182128906), FLOAT(6.0), FLOAT(50.358001708984375), FLOAT(3.2259998321533203)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(50.94099426269531), FLOAT(6.0), FLOAT(52.082000732421875), FLOAT(18.909996032714844)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(55.11199951171875), FLOAT(6.0), FLOAT(51.114990234375), FLOAT(341.6239013671875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(51.87699890136719), FLOAT(6.0), FLOAT(48.946990966796875), FLOAT(7.132999420166016)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(51.378997802734375), FLOAT(6.0), FLOAT(50.75099182128906), FLOAT(11.631999969482422)])
    CallFunction("chr_turn_to_chr", [INT(0), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(2), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(3), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(4), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(5), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(6), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(10), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(11), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(12), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(19), LoadVar("VAR_0"), INT(0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(147), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(147), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvPhoneHoldLoop', INT(0)])
    CallFunction("chr_set_pos", [INT(120), FLOAT(53.73500061035156), FLOAT(6.0), FLOAT(61.54798889160156), FLOAT(185.4169921875)])
    CallFunction("chr_set_pos", [INT(147), FLOAT(52.15199279785156), FLOAT(6.0), FLOAT(61.17498779296875), FLOAT(173.906982421875)])
    CallFunction("chr_look_reset", [INT(120), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(147), FLOAT(0.0)])
    Command("SetAnimation", [INT(120), INT(2), 'AniEvTaore3', INT(0)])
    Command("SetAnimation", [INT(147), INT(2), 'AniEvTaore1', INT(0)])
    Command("SetAnimation", [INT(120), INT(3), 'AniDetachWeapon', INT(0)])
    Command("SetAnimation", [INT(147), INT(3), 'AniDetachWeapon', INT(0)])
    CallFunction("chr_face", [INT(120), '#E[1]#M[2]#B_0'])
    CallFunction("chr_face", [INT(147), '#E[1]#M[2]#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(52.01799011230469), FLOAT(6.303998947143555), FLOAT(60.572998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.608999252319336), FLOAT(160.86297607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8629999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(51.88299560546875), FLOAT(6.303998947143555), FLOAT(60.519989013671875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.608999252319336), FLOAT(160.86297607421875), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8629999160766602), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvPhoneHoldEnd', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlDisarm', INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(53.56700134277344), FLOAT(7.396999359130859), FLOAT(51.084991455078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.09700000286102295), FLOAT(-147.449951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4509997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(53.00799560546875), FLOAT(6.0), FLOAT(53.23199462890625), FLOAT(1.6889996528625488)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(53.300994873046875), INT(0), INT(0), INT(3)])
    CallFunction("CHR_ERASE", [INT(3)])
    Command("Cmd_text_06", [INT(4), '<#E[1]#M_2#B_0>', '...Dava pra ver que eles não concordavam totalmente', INT(10), 'com o que está acontecendo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_0#M_2#B[7]'])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvTemune', INT(-1)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'De fato. Mas ao mesmo tempo, é evidente que eles', INT(10), 'depositam muita confiança no presidente.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.87300109863281), FLOAT(7.472999572753906), FLOAT(52.24800109863281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.6059999465942383), FLOAT(-29.761993408203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9659996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(3)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvWait2Loop', INT(0)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(117.9749755859375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(3), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosi', INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B[3]>', '<K>Podíamos passar o dia todo discutindo a moral disso...', INT(10), 'Melhor manter o foco na Agnès e na', INT(10), 'Dominique.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'É, especialmente depois que deixamos todo mundo pra trás', INT(10), 'esgueirando nosso caminho até aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(19), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Ei, Renne. Quanto falta até onde aquelas', INT(10), 'garotas estão presas?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(51.70599365234375), FLOAT(7.323999404907227), FLOAT(51.20899963378906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.130000114440918), FLOAT(-135.96795654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2059998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(52.967987060546875), FLOAT(6.0), FLOAT(53.23199462890625), FLOAT(144.77899169921875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(52.058990478515625), FLOAT(6.0), FLOAT(52.43699645996094), FLOAT(20.12299346923828)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(54.339996337890625), FLOAT(6.0), FLOAT(52.11000061035156), FLOAT(323.2799072265625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(53.77299499511719), FLOAT(6.0), FLOAT(50.95098876953125), FLOAT(348.865966796875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(54.6409912109375), FLOAT(6.0), FLOAT(49.52799987792969), FLOAT(342.7669677734375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(52.62599182128906), FLOAT(6.0), FLOAT(50.358001708984375), FLOAT(7.620998382568359)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(50.61698913574219), FLOAT(6.0), FLOAT(52.082000732421875), FLOAT(12.785999298095703)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(55.45599365234375), FLOAT(6.0), FLOAT(51.114990234375), FLOAT(343.6658935546875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(52.17799377441406), FLOAT(6.0), FLOAT(48.946990966796875), FLOAT(25.683998107910156)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(51.42399597167969), FLOAT(7.168998718261719), FLOAT(51.194000244140625), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvPhoneHold', INT(0)])
    CallFunction("wait", [INT(2)])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', 'Estamos mais ou menos na metade do caminho. Mas este andar', INT(10), 'ainda tem bastante chão pela frente.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(53.73699951171875), FLOAT(6.963998794555664), FLOAT(44.98799133300781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.910999298095703), FLOAT(-1.3529996871948242), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2059993743896484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(53.49699401855469), FLOAT(6.963998794555664), FLOAT(45.0260009765625), INT(15), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.910999298095703), FLOAT(-1.3529996871948242), FLOAT(-0.0), INT(15), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2059993743896484), INT(15), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(15), INT(3), INT(-1)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(22.45599365234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(52.97898864746094), FLOAT(11.629997253417969), FLOAT(99.04998779296875), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi', INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<K>Temos meios de suprimir o avanço do tempo,', INT(10), 'mas vamos nos apressar mesmo assim.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyu', INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_A#B_0>', '<KR>Certo! Bora voltar a abrir caminho!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1fd4b
    set_current_function("EV_04_10_01_END")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(53.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(48.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.19999885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_10_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(53.0), FLOAT(6.0), FLOAT(48.0), FLOAT(0.0)])
    CallFunction("camera_rotate", [FLOAT(6.19999885559082), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1fdc3
    set_current_function("SB_04_CC_BTL_00A")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2891), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40254), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_04_CC_BTL_00A

    CallFunction("EVENT_BEGIN", [INT(2891)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40254), FLOAT(-8.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(40254), FLOAT(0.5)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1fead
    set_current_function("SB_04_CC_BTL_00A_END")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40928), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(17.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_04_CC_BTL_00A_END

    CallFunction("sound_play_se", [INT(40928), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("reset_flag", [INT(14)])
    CallFunction("reset_flag", [INT(24)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(17.0), FLOAT(180.0)])
    CallFunction("camera_behind_chr", [INT(65533), FLOAT(6.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ff9d
    set_current_function("MP_SPOT_056")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3557), UNDEF(0x0)],
    )

#Instructions MP_SPOT_056

    CallFunction("set_flag", [INT(3557)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ffbb
    set_current_function("MP_SPOT_057")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3558), UNDEF(0x0)],
    )

#Instructions MP_SPOT_057

    CallFunction("set_flag", [INT(3558)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ffd9
    set_current_function("AV_04_0009")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AV_04_0009', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(493), UNDEF(0x0)],
    )

#Instructions AV_04_0009

    CallFunction("map_event_box_set_enable", ['AV_04_0009', INT(0)])
    CallFunction("avoice_play", [INT(493), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20018
    set_current_function("AV_04_0010")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['AV_04_0009', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(494), UNDEF(0x0)],
    )

#Instructions AV_04_0010

    CallFunction("map_event_box_set_enable", ['AV_04_0009', INT(0)])
    CallFunction("avoice_play", [INT(494), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()