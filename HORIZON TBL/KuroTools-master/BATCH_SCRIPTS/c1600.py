from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "c1600",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_QSV121_0002",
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
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CN_09_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_09_00_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "EMO_ASE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_HIYAASE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_TEN",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_WAIT",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_WAIWAI_NO_SE",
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
	name= "EV_01_09_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_09_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_14_04",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_14_04_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_25_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_25_00_END",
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
	name= "MAPOBJ_DISABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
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
	name= "OBJ_DOOR_ANI",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_05_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_05_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_07_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_07_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_footprints_disable",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV121_footprints_enable",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "REINIT_MAPOBJ_GROUP_LOAD",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "REINIT_MAPOBJ_GROUP_NOLOAD",
	input_args  = [UNDEF(0x2)],
	output_args = [],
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
	name= "SHOW_EYECATCH",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "ST_Back_Ground",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Back_Ground2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_PLAY",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(1)],
	b0= 0x1,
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
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_stop",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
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
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "chr_set_animeclip_frame_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_animeclip_speed",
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
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_update",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_emotion",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_reset_allskip",
	input_args  = [],
	output_args = [],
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
	name= "game_is_shard_search",
	input_args  = [],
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
	name= "map_get_event_box_index",
	input_args  = [UNDEF(0xa)],
	output_args = [''],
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
	name= "map_group_set_noload",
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
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_voice_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
#original file addr: 0xebf8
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
#original file addr: 0xec0a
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
#original file addr: 0xec20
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
#original file addr: 0xec36
    set_current_function("reset_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag_range

    Command("Cmd_system_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xec51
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
#original file addr: 0xec7b
    set_current_function("chr_set_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rot

    Command("Cmd_characters_01", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeca0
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
#original file addr: 0xecbb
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
#original file addr: 0xecd6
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
#original file addr: 0xecfb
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
#original file addr: 0xed1b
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
#original file addr: 0xed36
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
#original file addr: 0xed6a
    set_current_function("chr_move_forward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_forward

    Command("Cmd_characters_0A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xed94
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
#original file addr: 0xedaa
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
#original file addr: 0xedc5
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
#original file addr: 0xede5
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
#original file addr: 0xee0f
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
#original file addr: 0xee25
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
#original file addr: 0xee3b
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
#original file addr: 0xee60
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
#original file addr: 0xee85
    set_current_function("chr_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_play_animeclip

    Command("Cmd_characters_17", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeeaf
    set_current_function("chr_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_speed

    Command("Cmd_characters_1B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeecf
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
#original file addr: 0xeefe
    set_current_function("camera_eye")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_eye

    Command("Cmd_camera_01", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xef2d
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
#original file addr: 0xef5c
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
#original file addr: 0xef81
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
#original file addr: 0xefa6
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
#original file addr: 0xefc1
    set_current_function("camera_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_stop

    Command("Cmd_camera_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xefd7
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
#original file addr: 0xeffc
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
#original file addr: 0xf021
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
#original file addr: 0xf037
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
#original file addr: 0xf044
    set_current_function("sound_set_voice_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_voice_volume

    Command("Cmd_sound_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf064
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
#original file addr: 0xf09d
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
#original file addr: 0xf0b8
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
#original file addr: 0xf0ce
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
#original file addr: 0xf0db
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
#original file addr: 0xf0f1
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
#original file addr: 0xf107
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
#original file addr: 0xf122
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
#original file addr: 0xf14c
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
#original file addr: 0xf167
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
#original file addr: 0xf182
    set_current_function("map_get_event_box_index")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_get_event_box_index

    Command("Cmd_map_67", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf194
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
#original file addr: 0xf1aa
    set_current_function("map_group_set_noload")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(49), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_group_set_noload

    Command("Cmd_map_31", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf1c0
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
#original file addr: 0xf1db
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
#original file addr: 0xf200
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
#original file addr: 0xf220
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
#original file addr: 0xf236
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
#original file addr: 0xf251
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
#original file addr: 0xf271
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
#original file addr: 0xf28c
    set_current_function("chr_update")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_update

    Command("Cmd_characters_80", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf2a2
    set_current_function("chr_create_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_joint_controller

    Command("Cmd_characters_81", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf2bd
    set_current_function("chr_set_joint_scl")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_scl

    Command("Cmd_characters_85", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf2f6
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
#original file addr: 0xf32a
    set_current_function("chr_wait_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(138), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_emotion

    Command("Cmd_characters_8A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf340
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf37f
    set_current_function("EMO_TEN")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf3be
    set_current_function("EMO_WAIWAI_NO_SE")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions EMO_WAIWAI_NO_SE

    CallFunction("chr_show_emotion", [INT(37), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf3fd
    set_current_function("EMO_ASE")
    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_ASE

    CallFunction("chr_show_emotion", [INT(29), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf43c
    set_current_function("EMO_WAIT")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WAIT

    CallFunction("chr_wait_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf45b
    set_current_function("chr_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_chr

    Command("Cmd_characters_8C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf48a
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
#original file addr: 0xf4aa
    set_current_function("camera_set_calc_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_calc_mode

    Command("Cmd_camera_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf4c5
    set_current_function("ST_PLAY")
    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = ['', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.StopperPlay', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ST_PLAY

    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("map_get_event_box_index", [''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunctionFromAnotherScript("system", "StopperPlay", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("VAR_3"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf515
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
#original file addr: 0xf534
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
#original file addr: 0xf55b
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
#original file addr: 0xf573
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
#original file addr: 0xf597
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
#original file addr: 0xf5a4
    set_current_function("event_reset_allskip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

#Instructions event_reset_allskip

    Command("Cmd_event_1B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf5b1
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
#original file addr: 0xf5d1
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
#original file addr: 0xf5de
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
#original file addr: 0xf5f9
    set_current_function("sound_play_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice

    Command("Cmd_sound_20", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf62d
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
#original file addr: 0xf66d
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
#original file addr: 0xf6a1
    set_current_function("portrait_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_release

    Command("Cmd_portraits_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf6b7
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
#original file addr: 0xf6cd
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
#original file addr: 0xf6f2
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
#original file addr: 0xf71c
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
#original file addr: 0xf732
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
#original file addr: 0xf752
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
#original file addr: 0xf777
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
#original file addr: 0xf78e
    set_current_function("game_is_shard_search")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

#Instructions game_is_shard_search

    Command("Cmd_achievements_17", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf797
    set_current_function("CROSS_FADE")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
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
#original file addr: 0xf7d7
    set_current_function("DOF_ON")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_0", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_1")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf885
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
#original file addr: 0xf8bb
    set_current_function("CHR_SHOW")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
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
#original file addr: 0xf8fa
    set_current_function("CHR_ERASE")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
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
#original file addr: 0xf939
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf95e
    set_current_function("REINIT_MAPOBJ_GROUP_LOAD")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_LOAD

    CallFunction("map_group_reset_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf97d
    set_current_function("REINIT_MAPOBJ_GROUP_NOLOAD")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_NOLOAD

    CallFunction("map_group_set_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf99c
    set_current_function("OBJ_DOOR_ANI")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'door.Open', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'door.Close', UNDEF(0x0)],
    )

#Instructions OBJ_DOOR_ANI

    CallFunction("map_obj_play_animeclip", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0), INT(0)])
    JumpWhenFalse("Loc_2", or3(equal(LoadVar("PARAM_1"), 'open1'), equal(LoadVar("PARAM_1"), 'open2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Open'])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_3", or3(equal(LoadVar("PARAM_1"), 'close1'), equal(LoadVar("PARAM_1"), 'close2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Close'])

    Label("Loc_3")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfa34
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_5')

    Label("Loc_4")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_5')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_5')

    Label("Loc_7")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_5")

    CallFunction("portrait_set_pos", [INT(30), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_release", [INT(30)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfc8e
    set_current_function("Init")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = ['t_npc_c1600', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = ['t_mon_c1600', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_c1600'])
    CallFunction("map_load_mons_table", ['t_mon_c1600'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfcc1
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfce8
    set_current_function("OBJECT_setting")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['QSV121_train', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['footprints', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34475), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34481), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(32105), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['QSV121_train', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['footprints', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['QSV121_1', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_02', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_03', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_04', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_05', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_06', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_07', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_08', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_09', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_10', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_11', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_12', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_13', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_14', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34479), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['QSV121_train', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['footprints', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34475), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34481), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(32105), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['QSV121_train', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['footprints', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['QSV121_1', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_02', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_03', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_04', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_05', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_06', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_07', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_08', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_09', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_10', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_11', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_12', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_13', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_14', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34479), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['c16obj12_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['QSV121_train'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['footprints'])
    CallFunction("QSV121_footprints_disable", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_8", LoadResult(0))
    CallFunction("flag", [INT(34475)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(34481)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(32105)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['QSV121_train'])
    CallFunction("REINIT_MAPOBJ_GROUP_LOAD", ['footprints'])
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['QSV121_1'])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_00', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_01', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_02', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_03', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_04', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_05', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_06', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_07', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_08', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_09', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_10', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_11', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_12', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_13', 'wait1', FLOAT(0.0)])
    CallFunction("OBJ_DOOR_ANI", ['v00dor00_14', 'wait1', FLOAT(0.0)])
    CallFunction("flag", [INT(34479)])
    JumpWhenFalse("Loc_9", LoadResult(0))
    CallFunction("QSV121_footprints_enable", [])

    Label("Loc_9")

    CallFunction("map_obj_reset_flag", ['c16obj12_00', INT(1024)])
    CallFunction("map_obj_reset_flag", ['c16obj12_01', INT(1024)])
    CallFunction("map_obj_reset_flag", ['c16obj12_02', INT(1024)])
    CallFunction("map_obj_reset_flag", ['c16obj12_03', INT(1024)])

    Label("Loc_8")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10059
    set_current_function("QSV121_footprints_enable")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_29', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_40', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_41', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_42', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_43', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_29', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_40', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_41', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_42', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_43', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions QSV121_footprints_enable

    CallFunction("map_obj_reset_flag", ['e31evt06_29', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_30', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_31', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_32', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_33', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_34', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_35', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_36', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_37', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_38', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_39', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_40', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_41', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_42', INT(1024)])
    CallFunction("map_obj_reset_flag", ['e31evt06_43', INT(1024)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101f7
    set_current_function("QSV121_footprints_disable")
    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_29', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_40', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_41', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_42', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_43', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_29', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_30', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_31', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_32', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_33', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_34', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_35', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_36', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_37', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_38', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_39', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_40', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_41', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_42', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['e31evt06_43', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions QSV121_footprints_disable

    CallFunction("map_obj_set_flag", ['e31evt06_29', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_30', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_31', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_32', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_33', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_34', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_35', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_36', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_37', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_38', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_39', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_40', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_41', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_42', INT(1024)])
    CallFunction("map_obj_set_flag", ['e31evt06_43', INT(1024)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10395
    set_current_function("EV_01_09_01")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(217), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.8369998931884766), UNDEF(0x0), FLOAT(139.10797119140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.455997467041016), UNDEF(0x0), FLOAT(-109.73098754882812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.15899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(70.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(40301), UNDEF(0x0), 'chr0730', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0730', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr5700_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0805_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr5500b', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr5505', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5510', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr5521', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5530', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5610a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), 'chr0502', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr0501', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), 'chr5551', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0), 'chr0500', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), 'chr0716_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0), 'chr0601', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), 'chr0590', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), 'chr0551_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), 'chr0530a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0), 'chr0510c', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5590a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(47.00099182128906), UNDEF(0x0), FLOAT(6.418998718261719), UNDEF(0x0), FLOAT(140.14898681640625), UNDEF(0x0), FLOAT(269.9759521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(47.42799377441406), UNDEF(0x0), FLOAT(7.2089996337890625), UNDEF(0x0), FLOAT(141.60894775390625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(47.48500061035156), UNDEF(0x0), FLOAT(7.216999053955078), UNDEF(0x0), FLOAT(140.719970703125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(47.25199890136719), UNDEF(0x0), FLOAT(6.818998336791992), UNDEF(0x0), FLOAT(139.29998779296875), UNDEF(0x0), FLOAT(269.9239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(48.13099670410156), UNDEF(0x0), FLOAT(8.035999298095703), UNDEF(0x0), FLOAT(140.3389892578125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(48.49198913574219), UNDEF(0x0), FLOAT(8.003997802734375), UNDEF(0x0), FLOAT(139.365966796875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(48.891998291015625), UNDEF(0x0), FLOAT(8.030998229980469), UNDEF(0x0), FLOAT(140.9759521484375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(18.996994018554688), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.09698486328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-21.922996520996094), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.71697998046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-7.6959991455078125), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.46600341796875), UNDEF(0x0), FLOAT(6.202999114990234), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-8.683998107910156), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.85498046875), UNDEF(0x0), FLOAT(358.56494140625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(18.84600067138672), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.552978515625), UNDEF(0x0), FLOAT(179.8719482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(38.77899169921875), UNDEF(0x0), FLOAT(2.625), UNDEF(0x0), FLOAT(138.5369873046875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(19.844993591308594), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.0269775390625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(1.3369998931884766), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.51800537109375), UNDEF(0x0), FLOAT(169.60595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(19.917999267578125), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.60400390625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(8.989997863769531), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.0050048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.49798583984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(24.03899383544922), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.573974609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), FLOAT(16.74799346923828), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.45098876953125), UNDEF(0x0), FLOAT(2.5859994888305664), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0), FLOAT(0.6489999294281006), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.43896484375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), FLOAT(21.756996154785156), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.80499267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0), FLOAT(9.340999603271484), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.6209716796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), FLOAT(16.24799346923828), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.07000732421875), UNDEF(0x0), FLOAT(174.14898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), FLOAT(16.974998474121094), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.18798828125), UNDEF(0x0), FLOAT(339.866943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), FLOAT(24.719993591308594), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.64495849609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0), FLOAT(8.115997314453125), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.51495361328125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(16.381996154785156), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.51800537109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-20.441993713378906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(145.58697509765625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.199996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40553), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40554), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40314), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40312), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40319), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Van's group headed to the nearest subway station and", UNDEF(0x0), INT(10), UNDEF(0x0), 'made their way towards Lèvre in the northwest part', UNDEF(0x0), INT(10), UNDEF(0x0), 'of the capital.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.8369998931884766), UNDEF(0x0), FLOAT(140.19195556640625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.168999671936035), UNDEF(0x0), FLOAT(-96.85397338867188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.055999755859375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.805999755859375), UNDEF(0x0), FLOAT(3.229999542236328), UNDEF(0x0), FLOAT(138.1409912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.158999443054199), UNDEF(0x0), FLOAT(52.364990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.534999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.31999206542969), UNDEF(0x0), FLOAT(2.229999542236328), UNDEF(0x0), FLOAT(137.44598388671875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(41.15599060058594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.739999771118164), UNDEF(0x0), FLOAT(2.293999671936035), UNDEF(0x0), FLOAT(144.06396484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.741999626159668), UNDEF(0x0), FLOAT(-91.13998413085938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.534999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.988998413085938), UNDEF(0x0), FLOAT(2.2609996795654297), UNDEF(0x0), FLOAT(143.822998046875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5049998760223389), UNDEF(0x0), FLOAT(-80.72897338867188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.14996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.6409912109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.3919677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.74896240234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.9219970703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.1129999160766602), UNDEF(0x0), FLOAT(139.91998291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.37896728515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(22.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(145.58697509765625), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.295997619628906), UNDEF(0x0), FLOAT(2.697999954223633), UNDEF(0x0), FLOAT(143.197998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.069000244140625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(140.90997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.034996032714844), UNDEF(0x0), FLOAT(2.5199995040893555), UNDEF(0x0), FLOAT(143.093994140625), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(17.47100067138672), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.5369873046875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'open_l', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), FLOAT(21.85699462890625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(143.6009521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), FLOAT(38.739990234375), UNDEF(0x0), FLOAT(2.604999542236328), UNDEF(0x0), FLOAT(142.10894775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), FLOAT(17.016998291015625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.94598388671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), FLOAT(16.516998291015625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.76495361328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), FLOAT(17.08899688720703), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.54296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(16.65099334716797), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.2869873046875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), FLOAT(1.0299997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), FLOAT(0.9900000095367432), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), FLOAT(0.9399998188018799), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(1.0799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(145.8609619140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.535995483398438), UNDEF(0x0), FLOAT(2.4679994583129883), UNDEF(0x0), FLOAT(144.21099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.289999008178711), UNDEF(0x0), FLOAT(-120.57998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.37399959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7769994735717773), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.9700000286102295), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0299997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0099997520446777), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0199999809265137), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.0699996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.9599997997283936), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0), FLOAT(9.340999603271484), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0), FLOAT(29.66199493408203), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.447998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40316), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(8.989997863769531), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.34295654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(28.19300079345703), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.98797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.08599853515625), UNDEF(0x0), FLOAT(2.229999542236328), UNDEF(0x0), FLOAT(144.3489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2789993286132812), UNDEF(0x0), FLOAT(-10.970996856689453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.006999969482422), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M[#60s00W+4#70s00+50100#60sW+4#70s00+50000#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+501000#60sW+4#70s00+5000#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKabemotareLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40311), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSleepSit', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(22.644996643066406), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(146.91595458984375), UNDEF(0x0), FLOAT(235.4439697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(19.89899444580078), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(146.77398681640625), UNDEF(0x0), FLOAT(145.97296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(20.593994140625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(146.62298583984375), UNDEF(0x0), FLOAT(184.5379638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(21.33300018310547), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(146.99798583984375), UNDEF(0x0), FLOAT(132.19000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(17.96399688720703), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.52996826171875), UNDEF(0x0), FLOAT(1.109999656677246), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(18.71399688720703), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.51397705078125), UNDEF(0x0), FLOAT(2.102999687194824), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(19.505996704101562), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.5369873046875), UNDEF(0x0), FLOAT(357.0089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(20.716995239257812), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(144.5), UNDEF(0x0), FLOAT(358.118896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'close_l', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.047999382019043), UNDEF(0x0), FLOAT(143.8509521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3979997634887695), UNDEF(0x0), FLOAT(71.6669921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6379995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.6479997634887695), UNDEF(0x0), FLOAT(143.5169677734375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.173999786376953), UNDEF(0x0), FLOAT(85.64999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(171.91796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(145.58697509765625), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_09_01

    CallFunction("EVENT_BEGIN", [INT(217)])
    CallFunction("camera_lookat", [subtract(FLOAT(10.132999420166016), INT(3)), FLOAT(2.8369998931884766), FLOAT(139.10797119140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.455997467041016), FLOAT(-109.73098754882812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.15899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(70.0), FLOAT(10.0)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0730', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0730', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr5700_c02', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0805_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr5500b', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr5505', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr5510', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr5521', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr5530', '', INT(0)])
    CallFunction("chr_create", [INT(40310), 'chr5610a', '', INT(0)])
    CallFunction("chr_create", [INT(40311), 'chr0502', '', INT(0)])
    CallFunction("chr_create", [INT(40312), 'chr0501', '', INT(0)])
    CallFunction("chr_create", [INT(40313), 'chr5551', '', INT(0)])
    CallFunction("chr_create", [INT(40314), 'chr0500', '', INT(0)])
    CallFunction("chr_create", [INT(40315), 'chr0716_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40316), 'chr0601', '', INT(0)])
    CallFunction("chr_create", [INT(40317), 'chr0590', '', INT(0)])
    CallFunction("chr_create", [INT(40318), 'chr0551_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40319), 'chr0530a', '', INT(0)])
    CallFunction("chr_create", [INT(40320), 'chr0510c', '', INT(0)])
    CallFunction("chr_create", [INT(40321), 'chr5590a', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vtrain000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40308), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40309), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40310), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40311), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40312), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40313), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40314), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40315), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40316), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40317), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40318), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40319), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40320), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40321), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40552), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_create_joint_controller", [INT(40551), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40551), 'world', FLOAT(0.8999998569488525), FLOAT(1.0), FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(47.00099182128906), FLOAT(6.418998718261719), FLOAT(140.14898681640625), FLOAT(269.9759521484375)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(47.42799377441406), FLOAT(7.2089996337890625), FLOAT(141.60894775390625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(47.48500061035156), FLOAT(7.216999053955078), FLOAT(140.719970703125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(47.25199890136719), FLOAT(6.818998336791992), FLOAT(139.29998779296875), FLOAT(269.9239501953125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(48.13099670410156), FLOAT(8.035999298095703), FLOAT(140.3389892578125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(48.49198913574219), FLOAT(8.003997802734375), FLOAT(139.365966796875), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(48.891998291015625), FLOAT(8.030998229980469), FLOAT(140.9759521484375), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(18.996994018554688), FLOAT(1.114999771118164), FLOAT(140.09698486328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-21.922996520996094), FLOAT(1.114999771118164), FLOAT(138.71697998046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-7.6959991455078125), FLOAT(1.114999771118164), FLOAT(141.46600341796875), FLOAT(6.202999114990234)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-8.683998107910156), FLOAT(1.114999771118164), FLOAT(141.85498046875), FLOAT(358.56494140625)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(18.84600067138672), FLOAT(1.114999771118164), FLOAT(137.552978515625), FLOAT(179.8719482421875)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(38.77899169921875), FLOAT(2.625), FLOAT(138.5369873046875), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(19.844993591308594), FLOAT(1.114999771118164), FLOAT(141.0269775390625), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(1.3369998931884766), FLOAT(1.114999771118164), FLOAT(139.51800537109375), FLOAT(169.60595703125)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(19.917999267578125), FLOAT(1.114999771118164), FLOAT(141.60400390625), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(8.989997863769531), FLOAT(1.114999771118164), FLOAT(145.0050048828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40311), subtract(FLOAT(27.212997436523438), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(142.49798583984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(24.03899383544922), FLOAT(1.114999771118164), FLOAT(144.573974609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40313), FLOAT(16.74799346923828), FLOAT(1.114999771118164), FLOAT(142.45098876953125), FLOAT(2.5859994888305664)])
    CallFunction("chr_set_pos", [INT(40314), FLOAT(0.6489999294281006), FLOAT(1.114999771118164), FLOAT(139.43896484375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40315), FLOAT(21.756996154785156), FLOAT(1.114999771118164), FLOAT(144.80499267578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40316), FLOAT(9.340999603271484), FLOAT(1.114999771118164), FLOAT(144.6209716796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40317), FLOAT(16.24799346923828), FLOAT(1.114999771118164), FLOAT(142.07000732421875), FLOAT(174.14898681640625)])
    CallFunction("chr_set_pos", [INT(40318), FLOAT(16.974998474121094), FLOAT(1.114999771118164), FLOAT(141.18798828125), FLOAT(339.866943359375)])
    CallFunction("chr_set_pos", [INT(40319), FLOAT(24.719993591308594), FLOAT(1.114999771118164), FLOAT(144.64495849609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40320), FLOAT(8.115997314453125), FLOAT(1.114999771118164), FLOAT(137.51495361328125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40321), FLOAT(16.381996154785156), FLOAT(1.114999771118164), FLOAT(141.51800537109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-20.441993713378906), FLOAT(0.0), FLOAT(145.58697509765625), FLOAT(90.0)])
    CallFunction("chr_attach_chr", [INT(40551), 'base00', INT(40552), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.199996948242188)])
    CallFunction("chr_attach_chr", [INT(40552), 'base00', INT(40553), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_attach_chr", [INT(40553), 'base00', INT(40554), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    Command("SetAnimation", [INT(40308), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40314), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40312), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40319), INT(2), 'AniSitWait', INT(0)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("CHR_ERASE", [INT(40554)])
    CallFunction("CHR_ERASE", [INT(40315)])
    CallFunction("CHR_ERASE", [INT(40316)])
    CallFunction("CHR_ERASE", [INT(40310)])
    CallFunction("CHR_ERASE", [INT(40312)])
    CallFunction("CHR_ERASE", [INT(40319)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65535), '<C1>O grupo de Van foi para a estação de metrô mais próxima e', INT(10), 'seguiu em direção a Lèvre, na parte noroeste', INT(10), 'da capital.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [subtract(FLOAT(14.99899673461914), INT(3)), FLOAT(2.8369998931884766), FLOAT(140.19195556640625), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.168999671936035), FLOAT(-96.85397338867188), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(20.055999755859375), INT(5), INT(3), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(0)])
    CallFunction("chr_move_forward", [INT(0), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(1), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(2), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(3), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(4), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(5), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(6), INT(15), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(1), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(40309), INT(50), FLOAT(0.7999999523162842), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40306), INT(50), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_forward", [INT(40307), INT(50), FLOAT(0.7999999523162842), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40309), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40306), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40307), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(1), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(2), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(3), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(4), FLOAT(0.8999998569488525), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(6), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(5), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40307), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("SOUND_PLAY_BGM", [INT(4406), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-6.0), INT(1)])
    CallFunction("chr_face", [INT(40317), '#E_0#M[#60sW+4#70s00+5010]#B_0'])
    CallFunction("EMO_WAIWAI_NO_SE", [INT(40317), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(40317)])
    CallFunction("chr_face", [INT(40321), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s00+5010]#B_0'])
    CallFunction("EMO_WAIWAI_NO_SE", [INT(40321), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(33.805999755859375), FLOAT(3.229999542236328), FLOAT(138.1409912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.158999443054199), FLOAT(52.364990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.534999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(32.31999206542969), FLOAT(2.229999542236328), FLOAT(137.44598388671875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.2170000076293945), FLOAT(41.15599060058594), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(35.0), FLOAT(5.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(3.739999771118164), FLOAT(2.293999671936035), FLOAT(144.06396484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.741999626159668), FLOAT(-91.13998413085938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.534999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.988998413085938), FLOAT(2.2609996795654297), FLOAT(143.822998046875), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.5049998760223389), FLOAT(-80.72897338867188), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("CHR_ERASE", [INT(40309)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_set_pos", [INT(0), subtract(FLOAT(27.65099334716797), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(142.14996337890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(1), subtract(FLOAT(27.040000915527344), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(141.6409912109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(2), subtract(FLOAT(27.64099884033203), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(141.3919677734375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(3), subtract(FLOAT(27.55999755859375), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(140.74896240234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(4), subtract(FLOAT(27.024993896484375), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(140.9219970703125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(5), subtract(FLOAT(27.55500030517578), FLOAT(5.5)), FLOAT(1.1129999160766602), FLOAT(139.91998291015625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(6), subtract(FLOAT(27.03899383544922), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(140.37896728515625), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("CHR_SHOW", [INT(40554)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(22.0), FLOAT(0.0), FLOAT(145.58697509765625), INT(20), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(7)])
    CallFunction("chr_turn_to", [INT(40317), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40318), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("sound_play_se", [INT(40603), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(40551)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.295997619628906), FLOAT(2.697999954223633), FLOAT(143.197998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(23.069000244140625), FLOAT(3.0), FLOAT(140.90997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.034996032714844), FLOAT(2.5199995040893555), FLOAT(143.093994140625), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(17.47100067138672), FLOAT(1.114999771118164), FLOAT(138.5369873046875), FLOAT(270.0)])
    CallFunction("chr_move_forward", [INT(40306), INT(50), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(40306), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("CHR_SHOW", [INT(40554)])
    CallFunction("CHR_SHOW", [INT(40315)])
    CallFunction("CHR_SHOW", [INT(40316)])
    CallFunction("CHR_SHOW", [INT(40310)])
    CallFunction("CHR_SHOW", [INT(40312)])
    CallFunction("CHR_SHOW", [INT(40319)])
    CallFunction("chr_play_animeclip", [INT(40551), 'open_l', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40604), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_curve_reset", [INT(40315)])
    CallFunction("chr_curve_add", [INT(40315), FLOAT(21.85699462890625), FLOAT(1.114999771118164), FLOAT(143.6009521484375)])
    CallFunction("chr_curve_add", [INT(40315), FLOAT(38.739990234375), FLOAT(2.604999542236328), FLOAT(142.10894775390625)])
    CallFunction("chr_curve_to", [INT(40315), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40313), FLOAT(17.016998291015625), FLOAT(1.114999771118164), FLOAT(145.94598388671875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_to", [INT(40317), FLOAT(16.516998291015625), FLOAT(1.114999771118164), FLOAT(145.76495361328125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_to", [INT(40318), FLOAT(17.08899688720703), FLOAT(1.114999771118164), FLOAT(145.54296875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_to", [INT(40321), FLOAT(16.65099334716797), FLOAT(1.114999771118164), FLOAT(145.2869873046875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40313), FLOAT(1.0299997329711914), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40317), FLOAT(0.9900000095367432), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40318), FLOAT(0.9399998188018799), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(40321), FLOAT(1.0799999237060547), INT(0)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_move_to", [INT(40311), subtract(FLOAT(27.212997436523438), FLOAT(5.5)), FLOAT(1.114999771118164), FLOAT(145.8609619140625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(21.535995483398438), FLOAT(2.4679994583129883), FLOAT(144.21099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.289999008178711), FLOAT(-120.57998657226562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.37399959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7769994735717773), INT(4), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(0), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(1), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(2), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(3), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(4), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(5), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_forward", [INT(6), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), FLOAT(0.9700000286102295), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(2), FLOAT(1.0299997329711914), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(3), FLOAT(1.0099997520446777), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(4), FLOAT(1.0199999809265137), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(5), FLOAT(1.0699996948242188), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(6), FLOAT(0.9599997997283936), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_curve_reset", [INT(40316)])
    CallFunction("chr_curve_add", [INT(40316), FLOAT(9.340999603271484), FLOAT(1.114999771118164), FLOAT(142.958984375)])
    CallFunction("chr_curve_add", [INT(40316), FLOAT(29.66199493408203), FLOAT(1.114999771118164), FLOAT(142.447998046875)])
    CallFunction("chr_curve_to", [INT(40316), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_curve_reset", [INT(40310)])
    CallFunction("chr_curve_add", [INT(40310), FLOAT(8.989997863769531), FLOAT(1.114999771118164), FLOAT(142.34295654296875)])
    CallFunction("chr_curve_add", [INT(40310), FLOAT(28.19300079345703), FLOAT(1.114999771118164), FLOAT(141.98797607421875)])
    CallFunction("chr_curve_to", [INT(40310), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(22.08599853515625), FLOAT(2.229999542236328), FLOAT(144.3489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2789993286132812), FLOAT(-10.970996856689453), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.006999969482422), INT(6), INT(0), INT(-1)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_face", [INT(2), '#E_0#M[#60s00W+4#70s00+50100#60sW+4#70s00+50000#0x]#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M[#60sW+4#70s00+501000#60sW+4#70s00+5000#0x]#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvKabemotareLoop', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40311), INT(2), 'AniEvSleepSit', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(22.644996643066406), FLOAT(1.114999771118164), FLOAT(146.91595458984375), FLOAT(235.4439697265625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(19.89899444580078), FLOAT(1.114999771118164), FLOAT(146.77398681640625), FLOAT(145.97296142578125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(20.593994140625), FLOAT(1.114999771118164), FLOAT(146.62298583984375), FLOAT(184.5379638671875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(21.33300018310547), FLOAT(1.114999771118164), FLOAT(146.99798583984375), FLOAT(132.19000244140625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(17.96399688720703), FLOAT(1.114999771118164), FLOAT(144.52996826171875), FLOAT(1.109999656677246)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(18.71399688720703), FLOAT(1.114999771118164), FLOAT(144.51397705078125), FLOAT(2.102999687194824)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(19.505996704101562), FLOAT(1.114999771118164), FLOAT(144.5369873046875), FLOAT(357.0089111328125)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(20.716995239257812), FLOAT(1.114999771118164), FLOAT(144.5), FLOAT(358.118896484375)])
    CallFunction("chr_update", [INT(0)])
    CallFunction("chr_update", [INT(1)])
    CallFunction("chr_update", [INT(2)])
    CallFunction("chr_update", [INT(3)])
    CallFunction("chr_update", [INT(4)])
    CallFunction("chr_update", [INT(5)])
    CallFunction("chr_update", [INT(6)])
    CallFunction("chr_look_chr", [INT(0), INT(3), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(2), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(5), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(5), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(0), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(1), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(2), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(3), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(4), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(5), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(6), INT(10), INT(1)])
    CallFunction("sound_play_se", [INT(42027), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_play_animeclip", [INT(40551), 'close_l', INT(0), INT(0), INT(0)])
    CallFunction("sound_stop_se", [INT(42027), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(40604), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [add(FLOAT(7.697999954223633), FLOAT(6.5)), FLOAT(2.047999382019043), FLOAT(143.8509521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.3979997634887695), FLOAT(71.6669921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6379995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [add(FLOAT(7.447999954223633), FLOAT(5.5)), FLOAT(2.6479997634887695), FLOAT(143.5169677734375), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.173999786376953), FLOAT(85.64999389648438), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(171.91796875), FLOAT(0.0), FLOAT(145.58697509765625), INT(30), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(15), INT(0)])
    CallFunction("sound_play_se", [INT(40602), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_play_animeclip", [INT(40551), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40552), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40313)])
    CallFunction("CHR_ERASE", [INT(40317)])
    CallFunction("CHR_ERASE", [INT(40318)])
    CallFunction("CHR_ERASE", [INT(40321)])
    CallFunction("CHR_ERASE", [INT(40311)])
    CallFunction("CHR_ERASE", [INT(40312)])
    CallFunction("CHR_ERASE", [INT(40319)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("wait", [INT(4)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x138c4
    set_current_function("EV_01_09_01_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_09_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13915
    set_current_function("EV_01_14_04")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(231), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.170997619628906), UNDEF(0x0), FLOAT(2.0749998092651367), UNDEF(0x0), FLOAT(140.7449951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.121994018554688), UNDEF(0x0), FLOAT(3.1399993896484375), UNDEF(0x0), FLOAT(136.14996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0730', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0730', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0503a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr5502', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0710b', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr0711_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0549', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr0510_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5503a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr5530a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), 'chr5520a', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0), 'chr5570', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40315), UNDEF(0x0), 'chr5570', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), 'chr0722', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0), 'chr0540', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(22.466995239257812), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.9530029296875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), FLOAT(22.238998413085938), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.324951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), FLOAT(21.60199737548828), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.970947265625), UNDEF(0x0), FLOAT(163.42596435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(22.56299591064453), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.66094970703125), UNDEF(0x0), FLOAT(0.028999999165534973), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(23.547996520996094), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.49896240234375), UNDEF(0x0), FLOAT(335.866943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(21.849998474121094), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.302978515625), UNDEF(0x0), FLOAT(22.60199737548828), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(21.160995483398438), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.802001953125), UNDEF(0x0), FLOAT(24.475997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(23.022994995117188), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.66595458984375), UNDEF(0x0), FLOAT(345.3349609375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(21.324996948242188), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.9949951171875), UNDEF(0x0), FLOAT(27.63299560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(22.203994750976562), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.6209716796875), UNDEF(0x0), FLOAT(0.3349999189376831), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(27.26599884033203), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.09698486328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-21.922996520996094), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.71697998046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(-8.695999145507812), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.46600341796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(12.376998901367188), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.552978515625), UNDEF(0x0), FLOAT(179.8719482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(16.665000915527344), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.82098388671875), UNDEF(0x0), FLOAT(1.3899998664855957), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(3.0219993591308594), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.927978515625), UNDEF(0x0), FLOAT(169.56298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(16.9219970703125), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.5689697265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(6.877998352050781), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.08697509765625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40314), UNDEF(0x0), FLOAT(0.6489999294281006), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.28997802734375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40320), UNDEF(0x0), FLOAT(2.356999397277832), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.41796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), FLOAT(12.428997039794922), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.94696044921875), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), FLOAT(10.784000396728516), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(142.14300537109375), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(17.669998168945312), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.57696533203125), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), FLOAT(3.1529998779296875), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.7099609375), UNDEF(0x0), INT(270), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(9.452999114990234), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.82098388671875), UNDEF(0x0), FLOAT(1.3899998664855957), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), FLOAT(9.709999084472656), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.5689697265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(22.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(145.54998779296875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.199996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40553), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40554), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40560), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(47.33000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(134.31500244140625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40556), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.199996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40557), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40558), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.389999389648438), UNDEF(0x0), FLOAT(2.0819997787475586), UNDEF(0x0), FLOAT(140.969970703125), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'open_l', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'open_l', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'open_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[11111110]#M[#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.436996459960938), UNDEF(0x0), FLOAT(2.4709997177124023), UNDEF(0x0), FLOAT(141.0269775390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.807999610900879), UNDEF(0x0), FLOAT(-21.81999969482422), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4140000343322754), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5289998054504395), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31051), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[1#150w0[autoE0]]#M[#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMokurei', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), '#E[#70s110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), '#E[#70s110[autoE0]]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#70s110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.57599639892578), UNDEF(0x0), FLOAT(2.0099992752075195), UNDEF(0x0), FLOAT(140.64898681640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.77599334716797), UNDEF(0x0), FLOAT(2.73799991607666), UNDEF(0x0), FLOAT(145.56500244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.321998596191406), UNDEF(0x0), FLOAT(2.304999351501465), UNDEF(0x0), FLOAT(140.61395263671875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(31052), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[5]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBye', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[5]#M[#60sW+4#70s00+5010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(-18.136993408203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(134.31500244140625), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[110[autoE0]]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.5), UNDEF(0x0), FLOAT(2.5059995651245117), UNDEF(0x0), FLOAT(137.59796142578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.241999626159668), UNDEF(0x0), FLOAT(-22.25299835205078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3999996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.814999580383301), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(127), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(-27.899993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(134.31500244140625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(21.078994750976562), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.99798583984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(20.531997680664062), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.449951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(20.584999084472656), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(20.583999633789062), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.13397216796875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(21.029998779296875), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.70794677734375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(21.18499755859375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.2249755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(21.203994750976562), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.36297607421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(149.56500244140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(145.54998779296875), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'open_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_14_04

    CallFunction("EVENT_BEGIN", [INT(231)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.170997619628906), FLOAT(2.0749998092651367), FLOAT(140.7449951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(27.121994018554688), FLOAT(3.1399993896484375), FLOAT(136.14996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(127), '', '', INT(0)])
    CallFunction("chr_create", [INT(128), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0730', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0730', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0503a', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr5502', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0710b', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr0711_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr0549', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr0510_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40310), 'chr5503a', '', INT(0)])
    CallFunction("chr_create", [INT(40312), 'chr5530a', '', INT(0)])
    CallFunction("chr_create", [INT(40313), 'chr5520a', '', INT(0)])
    CallFunction("chr_create", [INT(40314), 'chr5570', '', INT(0)])
    CallFunction("chr_create", [INT(40315), 'chr5570', '', INT(0)])
    CallFunction("chr_create", [INT(40319), 'chr0722', '', INT(0)])
    CallFunction("chr_create", [INT(40320), 'chr0540', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40560), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40555), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40556), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40557), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40558), 'vtrain000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(127), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(128), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40308), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40309), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40310), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40312), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40313), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40314), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40319), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40320), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40555), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40556), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40557), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40558), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(1), 'chr5001_c03', INT(0)])
    CallFunction("chr_face", [INT(128), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_play_animeclip", [INT(40551), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40552), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40555), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40556), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40557), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40558), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(40551), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40552), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40553), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40554), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40555), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40556), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40557), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40558), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40551), 'world', FLOAT(0.8999998569488525), FLOAT(1.0), FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_scl", [INT(40555), 'world', FLOAT(0.8999998569488525), FLOAT(1.0), FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(22.466995239257812), FLOAT(1.114999771118164), FLOAT(140.9530029296875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(127), FLOAT(22.238998413085938), FLOAT(1.114999771118164), FLOAT(142.324951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(128), FLOAT(21.60199737548828), FLOAT(1.114999771118164), FLOAT(141.970947265625), FLOAT(163.42596435546875)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(22.56299591064453), FLOAT(1.114999771118164), FLOAT(139.66094970703125), FLOAT(0.028999999165534973)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(23.547996520996094), FLOAT(1.114999771118164), FLOAT(139.49896240234375), FLOAT(335.866943359375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(21.849998474121094), FLOAT(1.114999771118164), FLOAT(139.302978515625), FLOAT(22.60199737548828)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(21.160995483398438), FLOAT(1.114999771118164), FLOAT(138.802001953125), FLOAT(24.475997924804688)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(23.022994995117188), FLOAT(1.114999771118164), FLOAT(138.66595458984375), FLOAT(345.3349609375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(21.324996948242188), FLOAT(1.114999771118164), FLOAT(139.9949951171875), FLOAT(27.63299560546875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(22.203994750976562), FLOAT(1.114999771118164), FLOAT(138.6209716796875), FLOAT(0.3349999189376831)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(27.26599884033203), FLOAT(1.114999771118164), FLOAT(140.09698486328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-21.922996520996094), FLOAT(1.114999771118164), FLOAT(138.71697998046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(-8.695999145507812), FLOAT(1.114999771118164), FLOAT(141.46600341796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(12.376998901367188), FLOAT(1.114999771118164), FLOAT(137.552978515625), FLOAT(179.8719482421875)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(16.665000915527344), FLOAT(1.114999771118164), FLOAT(141.82098388671875), FLOAT(1.3899998664855957)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(3.0219993591308594), FLOAT(1.114999771118164), FLOAT(137.927978515625), FLOAT(169.56298828125)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(16.9219970703125), FLOAT(1.114999771118164), FLOAT(142.5689697265625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(6.877998352050781), FLOAT(1.114999771118164), FLOAT(141.08697509765625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(40314), FLOAT(0.6489999294281006), FLOAT(1.114999771118164), FLOAT(138.28997802734375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40320), FLOAT(2.356999397277832), FLOAT(1.114999771118164), FLOAT(137.41796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40313), FLOAT(12.428997039794922), FLOAT(1.114999771118164), FLOAT(140.94696044921875), INT(90)])
    CallFunction("chr_set_pos", [INT(40319), FLOAT(10.784000396728516), FLOAT(1.114999771118164), FLOAT(142.14300537109375), INT(90)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(17.669998168945312), FLOAT(1.114999771118164), FLOAT(141.57696533203125), INT(90)])
    CallFunction("chr_set_pos", [INT(40309), FLOAT(3.1529998779296875), FLOAT(1.114999771118164), FLOAT(141.7099609375), INT(270)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(9.452999114990234), FLOAT(1.114999771118164), FLOAT(140.82098388671875), FLOAT(1.3899998664855957)])
    CallFunction("chr_set_pos", [INT(40310), FLOAT(9.709999084472656), FLOAT(1.114999771118164), FLOAT(141.5689697265625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(22.0), FLOAT(0.0), FLOAT(145.54998779296875), FLOAT(90.0)])
    CallFunction("chr_attach_chr", [INT(40551), 'base00', INT(40552), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.199996948242188)])
    CallFunction("chr_attach_chr", [INT(40552), 'base00', INT(40553), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_attach_chr", [INT(40553), 'base00', INT(40554), FLOAT(0.0), FLOAT(0.0), FLOAT(18.0)])
    CallFunction("chr_attach_chr", [INT(40551), 'base00', INT(40560), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(47.33000183105469), FLOAT(0.0), FLOAT(134.31500244140625), FLOAT(270.0)])
    CallFunction("chr_attach_chr", [INT(40555), 'base00', INT(40556), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.199996948242188)])
    CallFunction("chr_attach_chr", [INT(40556), 'base00', INT(40557), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_attach_chr", [INT(40557), 'base00', INT(40558), FLOAT(0.0), FLOAT(0.0), FLOAT(18.0)])
    CallFunction("chr_set_rot", [INT(40553), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40557), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40560), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_flag", [INT(40554), INT(16)])
    CallFunction("chr_set_flag", [INT(40555), INT(16)])
    CallFunction("chr_set_flag", [INT(40556), INT(16)])
    CallFunction("chr_set_flag", [INT(40557), INT(16)])
    CallFunction("chr_set_flag", [INT(40558), INT(16)])
    CallFunction("CHR_ERASE", [INT(40555)])
    CallFunction("CHR_ERASE", [INT(40556)])
    CallFunction("CHR_ERASE", [INT(40557)])
    CallFunction("CHR_ERASE", [INT(40558)])
    CallFunction("CHR_ERASE", [INT(40304)])
    CallFunction("CHR_ERASE", [INT(40313)])
    CallFunction("CHR_ERASE", [INT(40319)])
    CallFunction("CHR_ERASE", [INT(40309)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(127), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(128), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(1), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(22.389999389648438), FLOAT(2.0819997787475586), FLOAT(140.969970703125), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'open_l', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'open_l', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40560), 'open_r', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40604), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi'])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_move_forward", [INT(40310), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(40307), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(40303), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_face", [INT(1), '#E[11111110]#M[#60sW+4#70s00+5010]#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.1999998092651367), FLOAT(0.7999999523162842), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.436996459960938), FLOAT(2.4709997177124023), FLOAT(141.0269775390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.807999610900879), FLOAT(-21.81999969482422), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4140000343322754), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5289998054504395), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_play_animeclip", [INT(40552), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40555), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40556), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40557), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40558), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_voice", [INT(65535), INT(31051), FLOAT(-7.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_play_se", [INT(42027), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40307)])
    CallFunction("CHR_ERASE", [INT(40310)])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(0.5999999046325684), FLOAT(0.7999999523162842), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(1), '#E[1#150w0[autoE0]]#M[#60sW+4#70s00+5010]#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvMokurei', INT(-1), FLOAT(1.0), INT(64)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(127), FLOAT(0.5)])
    CallFunction("chr_face", [INT(127), '#E[#70s110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(127), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_reset", [INT(128), FLOAT(0.5)])
    CallFunction("chr_face", [INT(128), '#E[#70s110[autoE0]]#M_A#B_0'])
    CallFunction("chr_turn_to", [INT(128), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_stop_turn", [INT(127)])
    CallFunction("chr_move_forward", [INT(127), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_stop_turn", [INT(128)])
    CallFunction("chr_move_forward", [INT(128), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E[#70s110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(1), FLOAT(-5.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_stop_turn", [INT(1)])
    CallFunction("chr_move_forward", [INT(1), INT(5), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_wait_move", [INT(40551)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.57599639892578), FLOAT(2.0099992752075195), FLOAT(140.64898681640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(21.77599334716797), FLOAT(2.73799991607666), FLOAT(145.56500244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.321998596191406), FLOAT(2.304999351501465), FLOAT(140.61395263671875), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(128), INT(16)])
    CallFunction("sound_play_voice", [INT(65535), INT(31052), FLOAT(-7.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("chr_face", [INT(2), '#E[5]#M_0#B_0'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBye', INT(-1), FLOAT(1.0), INT(64)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#E[5]#M[#60sW+4#70s00+5010]#B_0'])
    CallFunction("sound_stop_se", [INT(42027), FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40603), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(40313)])
    CallFunction("CHR_SHOW", [INT(40319)])
    CallFunction("CHR_SHOW", [INT(40304)])
    CallFunction("CHR_SHOW", [INT(40309)])
    CallFunction("chr_move_forward", [INT(40309), INT(20), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_forward", [INT(40312), INT(20), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_forward", [INT(40313), INT(20), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_forward", [INT(40319), INT(20), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_forward", [INT(40304), INT(20), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("CHR_SHOW", [INT(40555)])
    CallFunction("CHR_SHOW", [INT(40556)])
    CallFunction("CHR_SHOW", [INT(40557)])
    CallFunction("CHR_SHOW", [INT(40558)])
    CallFunction("chr_move_to", [INT(40555), FLOAT(-18.136993408203125), FLOAT(0.0), FLOAT(134.31500244140625), INT(20), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40555), INT(0), INT(7)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(0), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(2), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_face", [INT(3), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(3), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_face", [INT(6), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(6), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_face", [INT(4), '#E[110[autoE0]]#M_A#B_0'])
    CallFunction("chr_turn_to", [INT(4), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_face", [INT(10), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(10), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_face", [INT(5), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(5), FLOAT(180.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("sound_stop_se", [INT(40603), FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.5), FLOAT(2.5059995651245117), FLOAT(137.59796142578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.241999626159668), FLOAT(-22.25299835205078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3999996185302734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.814999580383301), INT(8), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40560)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(128)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("CHR_ERASE", [INT(127)])
    CallFunction("chr_stop_move", [INT(40555), INT(0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(-27.899993896484375), FLOAT(0.0), FLOAT(134.31500244140625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(21.078994750976562), FLOAT(1.114999771118164), FLOAT(139.99798583984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(20.531997680664062), FLOAT(1.114999771118164), FLOAT(139.449951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(20.584999084472656), FLOAT(1.114999771118164), FLOAT(138.699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(20.583999633789062), FLOAT(1.114999771118164), FLOAT(138.13397216796875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(21.029998779296875), FLOAT(1.114999771118164), FLOAT(137.70794677734375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(21.18499755859375), FLOAT(1.114999771118164), FLOAT(139.2249755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(21.203994750976562), FLOAT(1.114999771118164), FLOAT(138.36297607421875), FLOAT(180.0)])
    CallFunction("chr_play_animeclip", [INT(40558), 'wait', INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(40602), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(40551), FLOAT(149.56500244140625), FLOAT(0.0), FLOAT(145.54998779296875), INT(20), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(7), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40558), 'open_r', INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(40604), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(5), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(4), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(10), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(3), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(6), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(2), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(0), INT(4), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("sound_stop_se", [INT(40602), INT(1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x167e0
    set_current_function("EV_01_14_04_END")
    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.ChapterEnd', UNDEF(0x0)],
    )

#Instructions EV_01_14_04_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunctionFromAnotherScript("system", "ChapterEnd", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1680d
    set_current_function("EV_01_25_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(252), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.77699279785156), UNDEF(0x0), FLOAT(1.991999626159668), UNDEF(0x0), FLOAT(-151.22900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.799999237060547), UNDEF(0x0), FLOAT(-179.79998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.356998443603516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_25_00

    CallFunction("EVENT_BEGIN", [INT(252)])
    CallFunction("camera_lookat", [FLOAT(33.77699279785156), FLOAT(1.991999626159668), FLOAT(-151.22900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.799999237060547), FLOAT(-179.79998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.356998443603516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x169b4
    set_current_function("EV_01_25_00_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_25_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16a05
    set_current_function("CN_09_00_01")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(3161), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(5200), UNDEF(0x0), INT(5399), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(5261), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.18199157714844), UNDEF(0x0), FLOAT(2.696000099182129), UNDEF(0x0), FLOAT(140.8179931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0159997940063477), UNDEF(0x0), FLOAT(-149.94195556640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5809993743896484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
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
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain002', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'open_c_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-33.70599365234375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.385986328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-32.92399597167969), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.448974609375), UNDEF(0x0), FLOAT(344.6929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-35.743988037109375), UNDEF(0x0), FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(134.31097412109375), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-116.71298217773438), UNDEF(0x0), FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(134.31097412109375), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachPaper', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.18199157714844), UNDEF(0x0), FLOAT(2.3379993438720703), UNDEF(0x0), FLOAT(140.8179931640625), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5159997940063477), UNDEF(0x0), FLOAT(-160.8509521484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.069000244140625), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(140.8389892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.01200008392334), UNDEF(0x0), FLOAT(-154.61199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "First things first, we have to figure out where we're", UNDEF(0x0), INT(10), UNDEF(0x0), 'getting off by using the hint sealed inside the', UNDEF(0x0), INT(10), UNDEF(0x0), 'invitation.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Then, we'll make our way to the affiliated shops in", UNDEF(0x0), INT(10), UNDEF(0x0), 'each district, gathering hints so that we can track', UNDEF(0x0), INT(10), UNDEF(0x0), "down the game's treasure.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "That's more or less how the game will progress.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'I should mention, it seems the shops all were roped in', UNDEF(0x0), INT(10), UNDEF(0x0), "using Percy's name.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'The culprit even sent them the money.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[A]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "Sounds like they're not so much using the games'", UNDEF(0x0), INT(10), UNDEF(0x0), 'popularity as hijacking them entirely...', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Whatever. What's the first hint?", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Let me see...', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.06098937988281), UNDEF(0x0), FLOAT(2.174999237060547), UNDEF(0x0), FLOAT(140.6529541015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.192998886108398), UNDEF(0x0), FLOAT(148.4429931640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0149998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "'O insatiable challengers who seek the hidden", UNDEF(0x0), INT(10), UNDEF(0x0), 'treasure, make your way to the land of angles three', UNDEF(0x0), INT(10), UNDEF(0x0), "where cultures intersect.'", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "'In the castle where stories interweave, inspect the", UNDEF(0x0), INT(10), UNDEF(0x0), "nameplate upon which time is inscribed.'", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Heh. They're really trying to set a mood. Seems like", UNDEF(0x0), INT(10), UNDEF(0x0), "it'll be reasonably challenging.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), "But not impossible. If we think it through, I'm sure", UNDEF(0x0), INT(10), UNDEF(0x0), "we'll be able to solve the riddle.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The key is the bit about a place where cultures', UNDEF(0x0), INT(10), UNDEF(0x0), "intersect...and the 'castle where stories interweave.'", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<K>Hmm. So where does it mean, exactly? Let's see...", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-28.64899444580078), UNDEF(0x0), FLOAT(1.5319995880126953), UNDEF(0x0), FLOAT(134.01397705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.902999877929688), UNDEF(0x0), FLOAT(1.8940000534057617), UNDEF(0x0), FLOAT(139.6009521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-29.447998046875), UNDEF(0x0), FLOAT(2.540999412536621), UNDEF(0x0), FLOAT(134.949951171875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-116.35598754882812), UNDEF(0x0), FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(134.8280029296875), UNDEF(0x0), FLOAT(90.1719970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-30.416000366210938), UNDEF(0x0), FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(134.31097412109375), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_01

    CallFunction("EVENT_BEGIN", [INT(3161)])
    CallFunction("reset_flag_range", [INT(5200), INT(5399)])
    CallFunction("set_flag", [INT(5261)])
    CallFunction("camera_lookat", [FLOAT(-33.18199157714844), FLOAT(2.696000099182129), FLOAT(140.8179931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0159997940063477), FLOAT(-149.94195556640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5809993743896484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain002', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'open_c_r', INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-33.70599365234375), FLOAT(1.114999771118164), FLOAT(140.385986328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-32.92399597167969), FLOAT(1.114999771118164), FLOAT(140.448974609375), FLOAT(344.6929931640625)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-35.743988037109375), FLOAT(-0.1899999976158142), FLOAT(134.31097412109375), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-116.71298217773438), FLOAT(-0.1899999976158142), FLOAT(134.31097412109375), FLOAT(270.0)])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(16), INT(2))])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvToridasiKamiSitLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(3), 'AniAttachPaper', INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(19), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(19), FLOAT(-15.0), FLOAT(0.0), FLOAT(0.09999999403953552)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-33.18199157714844), FLOAT(2.3379993438720703), FLOAT(140.8179931640625), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.5159997940063477), FLOAT(-160.8509521484375), FLOAT(-0.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(4406), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.3999996185302734), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-33.069000244140625), FLOAT(2.133999824523926), FLOAT(140.8389892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.01200008392334), FLOAT(-154.61199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_2#B_0>', 'Primeiro de tudo, temos que descobrir onde vamos', INT(10), 'descer usando a dica selada dentro do', INT(10), 'convite.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E[1]#M_0#B_0>', 'Depois, iremos até as lojas afiliadas em', INT(10), 'cada distrito, reunindo dicas para que possamos rastrear', INT(10), 'o tesouro do jogo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B_0>', 'É mais ou menos assim que o jogo vai progredir.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(19), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(19), '<#E[9]#M_0#B_0>', 'Devo mencionar, parece que as lojas foram todas arrastadas', INT(10), 'nisso usando o nome do Percy.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_8#M_0#B_0>', 'O culpado até mandou o dinheiro pra eles.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E[A]#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_2#B_0>', 'Parece que não estão só usando a popularidade', INT(10), 'dos jogos, mas sequestrando eles inteiramente...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Tanto faz. Qual é a primeira dica?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(19), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(19), '<#E[1]#M_0#B_0>', 'Deixe eu ver...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-33.06098937988281), FLOAT(2.174999237060547), FLOAT(140.6529541015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.192998886108398), FLOAT(148.4429931640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0149998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_0#B_0>', "'Ó desafiantes insaciáveis que buscam o tesouro", INT(10), 'oculto, sigam para a terra dos três ângulos', INT(10), "onde as culturas se cruzam.'"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', "'No castelo onde histórias se entrelaçam, inspecionem a", INT(10), "placa onde o tempo está inscrito.'"])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(19), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(19), '#E[3]#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Heh. Eles tão mesmo tentando criar um clima. Parece que', INT(10), 'vai ser razoavelmente desafiador.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B[7]>', 'Mas não impossível. Se a gente pensar bem, tenho', INT(10), 'certeza que vamos conseguir resolver o enigma.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B_0>', 'A chave é a parte sobre um lugar onde culturas se', INT(10), "cruzam... e o 'castelo onde histórias se entrelaçam'."])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<K>Hmm. Então onde é que isso quer dizer, exatamente?', INT(10), 'Vejamos...'])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-28.64899444580078), FLOAT(1.5319995880126953), FLOAT(134.01397705078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-22.902999877929688), FLOAT(1.8940000534057617), FLOAT(139.6009521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-29.447998046875), FLOAT(2.540999412536621), FLOAT(134.949951171875), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(10), INT(0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-116.35598754882812), FLOAT(-0.1899999976158142), FLOAT(134.8280029296875), FLOAT(90.1719970703125)])
    CallFunction("chr_move_to", [INT(40553), FLOAT(-30.416000366210938), FLOAT(-0.1899999976158142), FLOAT(134.31097412109375), INT(20), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(6)])
    CallFunction("sound_play_se", [INT(40603), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(40603), INT(1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x177bf
    set_current_function("CN_09_00_01_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_01_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17810
    set_current_function("QSV121_05_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(7133), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-58.089996337890625), UNDEF(0x0), FLOAT(1.184000015258789), UNDEF(0x0), FLOAT(140.51800537109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-62.48500061035156), UNDEF(0x0), FLOAT(2.98799991607666), UNDEF(0x0), FLOAT(137.8299560546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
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
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0500b', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0712', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr5730_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr5500', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr5502a', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-61.430999755859375), UNDEF(0x0), FLOAT(1.9389996528625488), UNDEF(0x0), FLOAT(139.240966796875), UNDEF(0x0), FLOAT(87.95700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-61.26300048828125), UNDEF(0x0), FLOAT(1.8489999771118164), UNDEF(0x0), FLOAT(139.98895263671875), UNDEF(0x0), FLOAT(86.93399047851562), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-30.39599609375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.57000732421875), UNDEF(0x0), FLOAT(182.2550048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-42.894989013671875), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.68798828125), UNDEF(0x0), FLOAT(271.0179443359375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(12.61199951171875), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.64398193359375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-34.52099609375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(141.71697998046875), UNDEF(0x0), FLOAT(358.200927734375), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-22.89599609375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.2049560546875), UNDEF(0x0), FLOAT(182.615966796875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleTonton', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleTonton2', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(-63.52299499511719), UNDEF(0x0), FLOAT(3.053999900817871), UNDEF(0x0), FLOAT(141.69097900390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-57.358001708984375), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(139.458984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-57.18998718261719), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.20697021484375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-57.75299072265625), UNDEF(0x0), FLOAT(2.4659996032714844), UNDEF(0x0), FLOAT(139.89398193359375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Subway Announcement', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C1>Attention, passengers. Please be aware that the train', UNDEF(0x0), INT(10), UNDEF(0x0), 'at track one is returning to the train yard and will be', UNDEF(0x0), INT(10), UNDEF(0x0), 'out of service.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-52.819000244140625), UNDEF(0x0), FLOAT(2.108999252319336), UNDEF(0x0), FLOAT(139.8509521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.854999542236328), UNDEF(0x0), FLOAT(92.20098876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.208000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B[7]>', UNDEF(0x0), "<KR>Looks like there's still a few people around.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Probably spooked her. Then off she went, to shake in', UNDEF(0x0), INT(10), UNDEF(0x0), 'some dark corner...', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "<KR>Sure hope she didn't crawl into anything dangerous...", UNDEF(0x0), INT(10), UNDEF(0x0), "C'mon, let's see if we can find her with a shard", UNDEF(0x0), INT(10), UNDEF(0x0), 'search.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_05_00

    CallFunction("EVENT_BEGIN", [INT(7133)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-58.089996337890625), FLOAT(1.184000015258789), FLOAT(140.51800537109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-62.48500061035156), FLOAT(2.98799991607666), FLOAT(137.8299560546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0500b', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0712', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr5730_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr5500', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr5502a', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-61.430999755859375), FLOAT(1.9389996528625488), FLOAT(139.240966796875), FLOAT(87.95700073242188)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-61.26300048828125), FLOAT(1.8489999771118164), FLOAT(139.98895263671875), FLOAT(86.93399047851562)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-30.39599609375), FLOAT(1.114999771118164), FLOAT(139.57000732421875), FLOAT(182.2550048828125)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(-42.894989013671875), FLOAT(1.114999771118164), FLOAT(141.68798828125), FLOAT(271.0179443359375)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(12.61199951171875), FLOAT(1.114999771118164), FLOAT(141.64398193359375), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-34.52099609375), FLOAT(1.114999771118164), FLOAT(141.71697998046875), FLOAT(358.200927734375)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-22.89599609375), FLOAT(1.114999771118164), FLOAT(138.2049560546875), FLOAT(182.615966796875)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniSitWait', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniMobIdleTonton'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniMobIdleTonton2'])
    CallFunction("chr_move_to", [INT(40302), FLOAT(-63.52299499511719), FLOAT(3.053999900817871), FLOAT(141.69097900390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-57.358001708984375), FLOAT(1.114999771118164), FLOAT(139.458984375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(159), FLOAT(-57.18998718261719), FLOAT(1.114999771118164), FLOAT(140.20697021484375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(30.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-57.75299072265625), FLOAT(2.4659996032714844), FLOAT(139.89398193359375), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(0), 'Anúncio do Metrô'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<C1>Atenção, passageiros. Estejam cientes de que o trem', INT(10), 'na plataforma um está retornando ao pátio e ficará', INT(10), 'fora de serviço.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(0), ''])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("chr_wait_move", [INT(159)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-52.819000244140625), FLOAT(2.108999252319336), FLOAT(139.8509521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.854999542236328), FLOAT(92.20098876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.208000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B[7]>', '<KR>Parece que ainda tem algumas pessoas por aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_0#B_0>', '<KR>Provavelmente assustou ela. Aí ela saiu correndo', INT(10), 'pra tremer em algum canto escuro...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<KR>Espero mesmo que não tenha entrado em nada perigoso...', INT(10), 'Bora, vamos ver se achamos ela com uma busca', INT(10), 'por fragmentos.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_stop_move", [INT(40302), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x180ad
    set_current_function("QSV121_05_00_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-57.141998291015625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(140.14898681640625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_05_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-57.141998291015625), FLOAT(1.114999771118164), FLOAT(140.14898681640625), FLOAT(90.0)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(90.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18125
    set_current_function("QSV121_06_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(7134), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.17499995231628418), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(137.115966796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.54999542236328), UNDEF(0x0), FLOAT(174.10198974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7139997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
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
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.36899995803833), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.91094970703125), UNDEF(0x0), FLOAT(149.03594970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-0.7179999351501465), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.09295654296875), UNDEF(0x0), FLOAT(171.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(5.511999130249023), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(-12.278999328613281), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-29.893997192382812), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(-47.35699462890625), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(270.02197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'open_c_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<K>Looks like the cat got back on the train. We gotta', UNDEF(0x0), INT(10), UNDEF(0x0), 'grab it before the train leaves the station.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Yeah. The cat's probably still hiding, so let's try", UNDEF(0x0), INT(10), UNDEF(0x0), 'another shard search.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_06_00

    CallFunction("EVENT_BEGIN", [INT(7134)])
    CallFunction("camera_lookat", [FLOAT(-0.17499995231628418), FLOAT(2.133999824523926), FLOAT(137.115966796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.54999542236328), FLOAT(174.10198974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.7139997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vtrain000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-1.36899995803833), FLOAT(1.114999771118164), FLOAT(137.91094970703125), FLOAT(149.03594970703125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-0.7179999351501465), FLOAT(1.114999771118164), FLOAT(138.09295654296875), FLOAT(171.4849853515625)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(5.511999130249023), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(-12.278999328613281), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-29.893997192382812), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(-47.35699462890625), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(270.02197265625)])
    CallFunction("chr_play_animeclip", [INT(40551), 'open_c_r', INT(0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(159), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<K>Parece que a gata voltou pro trem. Temos que', INT(10), 'pegar ela antes que o trem saia da estação.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_0#B_0>', '<K>É. A gata provavelmente ainda tá escondida, então', INT(10), 'vamos tentar outra busca por fragmentos.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x186b9
    set_current_function("QSV121_06_00_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(5.750999450683594), UNDEF(0x0), FLOAT(1.109999656677246), UNDEF(0x0), FLOAT(145.50897216796875), UNDEF(0x0), FLOAT(94.83999633789062), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.847000122070312), UNDEF(0x0), FLOAT(92.42398071289062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_06_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(5.750999450683594), FLOAT(1.109999656677246), FLOAT(145.50897216796875), FLOAT(94.83999633789062)])
    CallFunction("camera_rotate", [FLOAT(16.847000122070312), FLOAT(92.42398071289062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18731
    set_current_function("QSV121_07_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(7135), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.240997314453125), UNDEF(0x0), FLOAT(1.1959996223449707), UNDEF(0x0), FLOAT(133.37396240234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.828994750976562), UNDEF(0x0), FLOAT(155.93695068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.061999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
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
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'etc0010', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'vtrain002', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(18.412994384765625), UNDEF(0x0), FLOAT(1.0219998359680176), UNDEF(0x0), FLOAT(133.86297607421875), UNDEF(0x0), FLOAT(245.70196533203125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(17.802993774414062), UNDEF(0x0), FLOAT(1.0219998359680176), UNDEF(0x0), FLOAT(134.25994873046875), UNDEF(0x0), FLOAT(214.73699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(17.212997436523438), UNDEF(0x0), FLOAT(1.0249996185302734), UNDEF(0x0), FLOAT(133.333984375), UNDEF(0x0), FLOAT(324.39892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-46.55799865722656), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(270.02197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(-29.094993591308594), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-11.479999542236328), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(6.310998916625977), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(24.076995849609375), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'open_c_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait1', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['train', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_00', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_08', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_09', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_10', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_11', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_12', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_13', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor00_14', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_00', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_06', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['v00dor01_07', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.194000244140625), UNDEF(0x0), FLOAT(1.1959996223449707), UNDEF(0x0), FLOAT(133.345947265625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.828994750976562), UNDEF(0x0), FLOAT(155.93695068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.061999797821045), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11600), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.896995544433594), UNDEF(0x0), FLOAT(1.8509998321533203), UNDEF(0x0), FLOAT(133.781005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.480995178222656), UNDEF(0x0), FLOAT(81.75198364257812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1259994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), 'There she is.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Haha. Looks like all the noise scared it back into', UNDEF(0x0), INT(10), UNDEF(0x0), 'the train.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Glad we were able to track it down. Now, let's—", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.186996459960938), UNDEF(0x0), FLOAT(1.245999813079834), UNDEF(0x0), FLOAT(133.40899658203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.98699951171875), UNDEF(0x0), FLOAT(161.126953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9440000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.186996459960938), UNDEF(0x0), FLOAT(1.245999813079834), UNDEF(0x0), FLOAT(133.40899658203125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.98699951171875), UNDEF(0x0), FLOAT(161.126953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.873999834060669), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41334), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(19.560997009277344), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(136.68597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(21.854995727539062), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(137.06500244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.884994506835938), UNDEF(0x0), FLOAT(1.4589996337890625), UNDEF(0x0), FLOAT(134.68695068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.46299934387207), UNDEF(0x0), FLOAT(46.12199401855469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2059993743896484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.968994140625), UNDEF(0x0), FLOAT(1.4589996337890625), UNDEF(0x0), FLOAT(134.5989990234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.46299934387207), UNDEF(0x0), FLOAT(46.12199401855469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2059993743896484), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(17.61699676513672), UNDEF(0x0), FLOAT(1.0249996185302734), UNDEF(0x0), FLOAT(134.553955078125), UNDEF(0x0), FLOAT(42.83000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(19.560997009277344), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(136.68597412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(21.854995727539062), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(137.06500244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[E]#M_2#B[3]>', UNDEF(0x0), 'Huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.188995361328125), UNDEF(0x0), FLOAT(2.339999198913574), UNDEF(0x0), FLOAT(134.1529541015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.410999298095703), UNDEF(0x0), FLOAT(57.17900085449219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8389997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B[3]>', UNDEF(0x0), 'And there it goes...', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[9]#M_0#B[3]>', UNDEF(0x0), "She slipped right by me. But I'll get her next time!", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(32.95599365234375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.13800048828125), UNDEF(0x0), FLOAT(2.0689992904663086), UNDEF(0x0), FLOAT(137.10595703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.573997497558594), UNDEF(0x0), FLOAT(110.40399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.031999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.343994140625), UNDEF(0x0), FLOAT(2.0689992904663086), UNDEF(0x0), FLOAT(137.67596435546875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.573997497558594), UNDEF(0x0), FLOAT(110.40399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.031999588012695), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(24.768997192382812), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.66796875), UNDEF(0x0), FLOAT(88.01300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(24.310997009277344), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.489990234375), UNDEF(0x0), FLOAT(89.86099243164062), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(31.39599609375), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(136.58099365234375), UNDEF(0x0), FLOAT(87.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(32.78498840332031), UNDEF(0x0), FLOAT(1.0809998512268066), UNDEF(0x0), FLOAT(136.58099365234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(26.513999938964844), UNDEF(0x0), FLOAT(1.1050000190734863), UNDEF(0x0), FLOAT(136.7449951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(26.058998107910156), UNDEF(0x0), FLOAT(1.1029996871948242), UNDEF(0x0), FLOAT(137.57098388671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(264.0279541015625), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.91699981689453), UNDEF(0x0), FLOAT(1.5229997634887695), UNDEF(0x0), FLOAT(136.6009521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.875), UNDEF(0x0), FLOAT(-146.07098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6519994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(28.53699493408203), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.73394775390625), UNDEF(0x0), FLOAT(88.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(30.061996459960938), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.94500732421875), UNDEF(0x0), FLOAT(89.8599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(30.91899871826172), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.94500732421875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[0]#M_0#B_0>', UNDEF(0x0), "<K>Come on... Don't be scared...", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.96399688720703), UNDEF(0x0), FLOAT(1.8209996223449707), UNDEF(0x0), FLOAT(136.8499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.552000045776367), UNDEF(0x0), FLOAT(-127.30599975585938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1539998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.065999984741211), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.70399475097656), UNDEF(0x0), FLOAT(1.3739995956420898), UNDEF(0x0), FLOAT(136.59698486328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1309995651245117), UNDEF(0x0), FLOAT(114.052001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6079998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.70399475097656), UNDEF(0x0), FLOAT(1.3739995956420898), UNDEF(0x0), FLOAT(136.59698486328125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1309995651245117), UNDEF(0x0), FLOAT(114.052001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.560999870300293), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.870994567871094), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(136.70697021484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.74799346923828), UNDEF(0x0), FLOAT(123.00497436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8319997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(30.91899871826172), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.94500732421875), UNDEF(0x0), FLOAT(99.19598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(32.92298889160156), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.78497314453125), UNDEF(0x0), FLOAT(269.2899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(31.91699981689453), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.78497314453125), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[E]#M[2]#B_0>', UNDEF(0x0), '<K>...!', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.73999786376953), UNDEF(0x0), FLOAT(1.3489999771118164), UNDEF(0x0), FLOAT(136.7259521484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.729999542236328), UNDEF(0x0), FLOAT(125.60498046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2679996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.86699676513672), UNDEF(0x0), FLOAT(1.3489999771118164), UNDEF(0x0), FLOAT(136.86700439453125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.729999542236328), UNDEF(0x0), FLOAT(125.60498046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2679996490478516), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(55.12199401855469), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(32.90998840332031), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(34.65599060058594), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.30499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.990997314453125), UNDEF(0x0), FLOAT(0.5130000114440918), UNDEF(0x0), FLOAT(135.64996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.61000061035156), UNDEF(0x0), FLOAT(0.8989999294281006), UNDEF(0x0), FLOAT(134.8089599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.13999938964844), UNDEF(0x0), FLOAT(-0.0989999771118164), UNDEF(0x0), FLOAT(135.01300048828125), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(37.98799133300781), UNDEF(0x0), FLOAT(-0.15099996328353882), UNDEF(0x0), FLOAT(134.72296142578125), UNDEF(0x0), FLOAT(121.74600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(42027), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.41399383544922), UNDEF(0x0), FLOAT(1.9739999771118164), UNDEF(0x0), FLOAT(136.31195068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.036998748779297), UNDEF(0x0), FLOAT(-133.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.9889984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.737998962402344), UNDEF(0x0), FLOAT(1.9739999771118164), UNDEF(0x0), FLOAT(135.958984375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.036998748779297), UNDEF(0x0), FLOAT(-133.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'close_r', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Not good!', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.954994201660156), UNDEF(0x0), FLOAT(2.3319997787475586), UNDEF(0x0), FLOAT(136.97900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.19999885559082), UNDEF(0x0), FLOAT(-41.2969970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3429999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(30.91899871826172), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(136.94500732421875), UNDEF(0x0), FLOAT(106.74600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "It's okay—leave it to me!", UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(30.824996948242188), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(137.07696533203125), UNDEF(0x0), FLOAT(106.74600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.198997497558594), UNDEF(0x0), FLOAT(2.8119993209838867), UNDEF(0x0), FLOAT(136.45196533203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.139999389648438), UNDEF(0x0), FLOAT(-135.88800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.501999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.021999359130859), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41334), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(31.097999572753906), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.24200439453125), UNDEF(0x0), FLOAT(285.2139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(29.985000610351562), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(138.60699462890625), UNDEF(0x0), FLOAT(106.74600219726562), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv80001', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(24.076995849609375), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(184.2569580078125), UNDEF(0x0), FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(134.240966796875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.96699523925781), UNDEF(0x0), FLOAT(2.3189992904663086), UNDEF(0x0), FLOAT(136.56195068359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2690000534057617), UNDEF(0x0), FLOAT(-179.15496826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.656999588012695), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.70899963378906), UNDEF(0x0), FLOAT(1.738999843597412), UNDEF(0x0), FLOAT(136.52197265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.687000274658203), UNDEF(0x0), FLOAT(102.90298461914062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.672998428344727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.94999694824219), UNDEF(0x0), FLOAT(1.738999843597412), UNDEF(0x0), FLOAT(137.5479736328125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Just in time! I was worried someone would see us.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5223), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.615997314453125), UNDEF(0x0), FLOAT(2.3809995651245117), UNDEF(0x0), FLOAT(138.63494873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.573997497558594), UNDEF(0x0), FLOAT(-35.81599426269531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9730000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.54399871826172), UNDEF(0x0), FLOAT(2.3809995651245117), UNDEF(0x0), FLOAT(138.56298828125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.573997497558594), UNDEF(0x0), FLOAT(-35.81599426269531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9730000495910645), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<K>Gotta say, that's a damn useful power you've got.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Very versatile.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Depending on how it's used, I bet it'd be a huge help", UNDEF(0x0), INT(10), UNDEF(0x0), 'in my line of work.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[A]#M_0#B_0>', UNDEF(0x0), "Can you please not talk about my abilities like they're", UNDEF(0x0), INT(10), UNDEF(0x0), "a handy tool you found? They're like a part of me.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Well, either way, job well done. And the cat's okay?", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.055999755859375), UNDEF(0x0), FLOAT(2.240999221801758), UNDEF(0x0), FLOAT(138.61895751953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.922996520996094), UNDEF(0x0), FLOAT(-36.38999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8339998722076416), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.055999755859375), UNDEF(0x0), FLOAT(2.3809995651245117), UNDEF(0x0), FLOAT(138.61895751953125), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.922996520996094), UNDEF(0x0), FLOAT(-36.38999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8339998722076416), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<KR>She's shaking a bit...but she doesn't seem hurt.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>If she's this calm, then I'm sure she isn't injured.", UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.488998413085938), UNDEF(0x0), FLOAT(2.3829994201660156), UNDEF(0x0), FLOAT(138.4749755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4929999113082886), UNDEF(0x0), FLOAT(80.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4989995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Makes sense... But it really does seem awfully', UNDEF(0x0), INT(10), UNDEF(0x0), 'calm, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'If it feels that safe, then it must have gotten close to', UNDEF(0x0), INT(10), UNDEF(0x0), 'you quick.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[E]#M_2#B_0>', UNDEF(0x0), '<KR>Close...to me?', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.027000427246094), UNDEF(0x0), FLOAT(2.432999610900879), UNDEF(0x0), FLOAT(138.57098388671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.754997253417969), UNDEF(0x0), FLOAT(-105.47998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.622999906539917), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'Heh... So this sort of thing really happens.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'She can even feel close to someone with hands as', UNDEF(0x0), INT(10), UNDEF(0x0), 'bloody as mine...', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.448997497558594), UNDEF(0x0), FLOAT(2.405999183654785), UNDEF(0x0), FLOAT(138.41998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7869997024536133), UNDEF(0x0), FLOAT(14.187000274658203), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8819999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.641998291015625), UNDEF(0x0), FLOAT(2.405999183654785), UNDEF(0x0), FLOAT(138.3699951171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7869997024536133), UNDEF(0x0), FLOAT(14.187000274658203), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8819999694824219), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Well, no reason to stick around here any longer. Let's", UNDEF(0x0), INT(10), UNDEF(0x0), 'head back.', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You and the cat'll both feel more at ease once we get", UNDEF(0x0), INT(10), UNDEF(0x0), 'it back to the owner, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_07_00

    CallFunction("EVENT_BEGIN", [INT(7135)])
    CallFunction("camera_lookat", [FLOAT(17.240997314453125), FLOAT(1.1959996223449707), FLOAT(133.37396240234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.828994750976562), FLOAT(155.93695068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.061999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'etc0010', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40555), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40556), 'vtrain002', '', INT(0)])
    CallFunction("chr_create", [INT(162), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40555), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40556), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(162), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(18.412994384765625), FLOAT(1.0219998359680176), FLOAT(133.86297607421875), FLOAT(245.70196533203125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(17.802993774414062), FLOAT(1.0219998359680176), FLOAT(134.25994873046875), FLOAT(214.73699951171875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(17.212997436523438), FLOAT(1.0249996185302734), FLOAT(133.333984375), FLOAT(324.39892578125)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-46.55799865722656), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(270.02197265625)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(-29.094993591308594), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-11.479999542236328), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(6.310998916625977), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(24.076995849609375), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_play_animeclip", [INT(40555), 'open_c_r', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvWait1'])
    CallFunction("chr_look_chr", [INT(0), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(40301), INT(0)])
    CallFunction("chr_set_flag", [INT(40555), INT(16)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("QSV121_footprints_disable", [])
    CallFunction("MAPOBJ_DISABLE", ['train'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_00'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_01'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_02'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_03'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_04'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_05'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_06'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_07'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_08'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_09'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_10'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_11'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_12'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_13'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor00_14'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_00'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_01'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_02'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_03'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_04'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_05'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_06'])
    CallFunction("MAPOBJ_DISABLE", ['v00dor01_07'])
    CallFunction("camera_lookat", [FLOAT(17.194000244140625), FLOAT(1.1959996223449707), FLOAT(133.345947265625), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.828994750976562), FLOAT(155.93695068359375), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.061999797821045), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11600)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.896995544433594), FLOAT(1.8509998321533203), FLOAT(133.781005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.480995178222656), FLOAT(81.75198364257812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1259994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvSquat'])
    Command("Cmd_text_06", [INT(159), '<#E[E]#M_2#B_0>', 'Ali está ela.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Haha. Parece que todo o barulho assustou ela de', INT(10), 'volta para o trem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Que bom que conseguimos rastreá-la. Agora, vamos—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(17.186996459960938), FLOAT(1.245999813079834), FLOAT(133.40899658203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.98699951171875), FLOAT(161.126953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9440000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.186996459960938), FLOAT(1.245999813079834), FLOAT(133.40899658203125), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.98699951171875), FLOAT(161.126953125), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.873999834060669), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(2), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(40301), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41334), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0999999046325684), INT(1), INT(0), INT(-1)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(19.560997009277344), FLOAT(1.0809998512268066), FLOAT(136.68597412109375)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(21.854995727539062), FLOAT(1.0809998512268066), FLOAT(137.06500244140625)])
    CallFunction("chr_curve_to", [INT(40301), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.884994506835938), FLOAT(1.4589996337890625), FLOAT(134.68695068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.46299934387207), FLOAT(46.12199401855469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2059993743896484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.968994140625), FLOAT(1.4589996337890625), FLOAT(134.5989990234375), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.46299934387207), FLOAT(46.12199401855469), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2059993743896484), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(159), INT(0)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(17.61699676513672), FLOAT(1.0249996185302734), FLOAT(134.553955078125), FLOAT(42.83000183105469)])
    CallFunction("chr_curve_reset", [INT(40301)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(19.560997009277344), FLOAT(1.0809998512268066), FLOAT(136.68597412109375)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(21.854995727539062), FLOAT(1.0809998512268066), FLOAT(137.06500244140625)])
    CallFunction("chr_curve_to", [INT(40301), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(0.0), FLOAT(50.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(159), FLOAT(0.0), FLOAT(50.0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E[E]#M_2#B[3]>', 'Hã?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.188995361328125), FLOAT(2.339999198913574), FLOAT(134.1529541015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.410999298095703), FLOAT(57.17900085449219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8389997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvSquatEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B[3]>', 'E lá se vai ela...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E[9]#M_0#B[3]>', 'Ela escapou bem por mim. Mas vou pegar ela na próxima!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(159), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(159), FLOAT(32.95599365234375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(159)])
    CallFunction("chr_wait_move", [INT(40301)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("CHR_SHOW", [INT(40554)])
    CallFunction("CHR_SHOW", [INT(40555)])
    CallFunction("camera_lookat", [FLOAT(27.13800048828125), FLOAT(2.0689992904663086), FLOAT(137.10595703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.573997497558594), FLOAT(110.40399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.031999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(27.343994140625), FLOAT(2.0689992904663086), FLOAT(137.67596435546875), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.573997497558594), FLOAT(110.40399169921875), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.031999588012695), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(24.768997192382812), FLOAT(1.114999771118164), FLOAT(136.66796875), FLOAT(88.01300048828125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(24.310997009277344), FLOAT(1.114999771118164), FLOAT(137.489990234375), FLOAT(89.86099243164062)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(31.39599609375), FLOAT(1.0809998512268066), FLOAT(136.58099365234375), FLOAT(87.5009765625)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(40301), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(40301), INT(0)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(32.78498840332031), FLOAT(1.0809998512268066), FLOAT(136.58099365234375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(26.513999938964844), FLOAT(1.1050000190734863), FLOAT(136.7449951171875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(159), FLOAT(26.058998107910156), FLOAT(1.1029996871948242), FLOAT(137.57098388671875), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(40301)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("chr_wait_move", [INT(159)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniTurnL', INT(-1), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(40301), FLOAT(264.0279541015625), FLOAT(230.0), INT(2), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(31.91699981689453), FLOAT(1.5229997634887695), FLOAT(136.6009521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.875), FLOAT(-146.07098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6519994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(159), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(28.53699493408203), FLOAT(1.114999771118164), FLOAT(136.73394775390625), FLOAT(88.0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(30.061996459960938), FLOAT(1.114999771118164), FLOAT(136.94500732421875), FLOAT(89.8599853515625)])
    Command("SetAnimation", [INT(159), INT(2), 'AniWalk'])
    CallFunction("chr_move_to", [INT(159), FLOAT(30.91899871826172), FLOAT(1.114999771118164), FLOAT(136.94500732421875), FLOAT(2.0), INT(0), INT(0)])
    CallFunction("chr_wait_turn", [INT(40301)])
    CallFunction("chr_wait_move", [INT(159)])
    CallFunction("chr_stop_move", [INT(159), INT(0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvWait'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvSquat'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(159), '<#E[0]#M_0#B_0>', '<K>Qual é... Não fica com medo...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.96399688720703), FLOAT(1.8209996223449707), FLOAT(136.8499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.552000045776367), FLOAT(-127.30599975585938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1539998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.065999984741211), INT(2), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(32.70399475097656), FLOAT(1.3739995956420898), FLOAT(136.59698486328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.1309995651245117), FLOAT(114.052001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6079998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(32.70399475097656), FLOAT(1.3739995956420898), FLOAT(136.59698486328125), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.1309995651245117), FLOAT(114.052001953125), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.560999870300293), INT(2), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(40301), INT(159), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(31.870994567871094), FLOAT(1.4179997444152832), FLOAT(136.70697021484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.74799346923828), FLOAT(123.00497436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8319997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(30.91899871826172), FLOAT(1.114999771118164), FLOAT(136.94500732421875), FLOAT(99.19598388671875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(32.92298889160156), FLOAT(1.114999771118164), FLOAT(136.78497314453125), FLOAT(269.2899169921875)])
    CallFunction("chr_look_chr", [INT(159), INT(40301), INT(0)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(31.91699981689453), FLOAT(1.114999771118164), FLOAT(136.78497314453125), FLOAT(0.7999999523162842), INT(1), INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(159), '<#E[E]#M[2]#B_0>', '<K>...!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(42027), FLOAT(-3.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("EMO_ASE", [INT(40301), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(31.73999786376953), FLOAT(1.3489999771118164), FLOAT(136.7259521484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.729999542236328), FLOAT(125.60498046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2679996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(31.86699676513672), FLOAT(1.3489999771118164), FLOAT(136.86700439453125), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.729999542236328), FLOAT(125.60498046875), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2679996490478516), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(159), INT(16)])
    CallFunction("chr_look_reset", [INT(40301), INT(0)])
    CallFunction("chr_turn_to", [INT(40301), FLOAT(55.12199401855469), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(40301)])
    CallFunction("chr_curve_reset", [INT(40301)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(32.90998840332031), FLOAT(1.114999771118164), FLOAT(137.136962890625)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(34.65599060058594), FLOAT(1.114999771118164), FLOAT(136.30499267578125)])
    CallFunction("chr_curve_to", [INT(40301), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("chr_wait_move", [INT(40301)])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(37.990997314453125), FLOAT(0.5130000114440918), FLOAT(135.64996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(35.61000061035156), FLOAT(0.8989999294281006), FLOAT(134.8089599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(38.13999938964844), FLOAT(-0.0989999771118164), FLOAT(135.01300048828125), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(37.98799133300781), FLOAT(-0.15099996328353882), FLOAT(134.72296142578125), FLOAT(121.74600219726562)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42027), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.41399383544922), FLOAT(1.9739999771118164), FLOAT(136.31195068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.036998748779297), FLOAT(-133.2979736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.9889984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(22.737998962402344), FLOAT(1.9739999771118164), FLOAT(135.958984375), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.036998748779297), FLOAT(-133.2979736328125), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(40604), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_play_animeclip", [INT(40555), 'close_r', INT(0), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Não é bom!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.954994201660156), FLOAT(2.3319997787475586), FLOAT(136.97900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.19999885559082), FLOAT(-41.2969970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3429999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(30.91899871826172), FLOAT(1.114999771118164), FLOAT(136.94500732421875), FLOAT(106.74600219726562)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvSquatEnd'])
    Command("Cmd_text_06", [INT(159), '<#E_6#M_2#B_0>', 'Tudo bem—deixa comigo!'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvArmed'])
    CallFunction("chr_set_pos", [INT(162), FLOAT(30.824996948242188), FLOAT(1.114999771118164), FLOAT(137.07696533203125), FLOAT(106.74600219726562)])
    Command("SetAnimation", [INT(162), INT(2), 'AniEvArmed'])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(31.198997497558594), FLOAT(2.8119993209838867), FLOAT(136.45196533203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.139999389648438), FLOAT(-135.88800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.501999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.021999359130859), INT(1), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.0999999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41334), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(1.0999999046325684), INT(1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40602), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(31.097999572753906), FLOAT(1.114999771118164), FLOAT(138.24200439453125), FLOAT(285.2139892578125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(29.985000610351562), FLOAT(1.114999771118164), FLOAT(138.60699462890625), FLOAT(106.74600219726562)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvUdegumiFLoop'])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv80001'])
    CallFunction("chr_attach_chr", [INT(159), 'RightForeArm', INT(40301), INT(0), INT(0), INT(0)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(162)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("CHR_ERASE", [INT(40554)])
    CallFunction("CHR_ERASE", [INT(40555)])
    CallFunction("chr_set_pos", [INT(40556), FLOAT(24.076995849609375), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), FLOAT(90.0)])
    CallFunction("chr_look_chr", [INT(0), INT(159), INT(0)])
    CallFunction("chr_move_to", [INT(40556), FLOAT(184.2569580078125), FLOAT(-0.07499998807907104), FLOAT(134.240966796875), multiply(FLOAT(4.0), INT(3)), INT(1), INT(0)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(33.96699523925781), FLOAT(2.3189992904663086), FLOAT(136.56195068359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2690000534057617), FLOAT(-179.15496826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.8199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.656999588012695), INT(3), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(32.70899963378906), FLOAT(1.738999843597412), FLOAT(136.52197265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.687000274658203), FLOAT(102.90298461914062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.672998428344727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(32.94999694824219), FLOAT(1.738999843597412), FLOAT(137.5479736328125), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0>', '<K>Bem a tempo! Eu estava preocupado que alguém', INT(10), 'nos visse.'])
    CallFunction("wait_prompt", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5223), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(30.615997314453125), FLOAT(2.3809995651245117), FLOAT(138.63494873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.573997497558594), FLOAT(-35.81599426269531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9730000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.54399871826172), FLOAT(2.3809995651245117), FLOAT(138.56298828125), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.573997497558594), FLOAT(-35.81599426269531), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9730000495910645), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', '<K>Tenho que dizer, esse poder que você tem é útil', INT(10), 'pra caramba. Muito versátil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Dependendo de como for usado, aposto que seria uma', INT(10), 'ajuda enorme no meu ramo de trabalho.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E[A]#M_0#B_0>', 'Dá pra não falar das minhas habilidades como se fossem', INT(10), 'uma ferramenta útil que achou? Elas são parte de mim.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Bem, de qualquer forma, bom trabalho. E a gata', INT(10), 'tá bem?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.055999755859375), FLOAT(2.240999221801758), FLOAT(138.61895751953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.922996520996094), FLOAT(-36.38999938964844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8339998722076416), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.055999755859375), FLOAT(2.3809995651245117), FLOAT(138.61895751953125), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.922996520996094), FLOAT(-36.38999938964844), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8339998722076416), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(5), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(159), INT(40301), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_0#B_0>', '<KR>Ela tá tremendo um pouco... mas não parece machucada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_A#B_0>', '<KR>Se ela tá calma assim, então tenho certeza que', INT(10), 'não está ferida.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(30.488998413085938), FLOAT(2.3829994201660156), FLOAT(138.4749755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.4929999113082886), FLOAT(80.44598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4989995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Faz sentido... Mas ela realmente parece calma', INT(10), 'até demais, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Se ela se sente tão segura, então deve ter se apegado', INT(10), 'a você rápido.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E[E]#M_2#B_0>', '<KR>Apegada... a mim?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.027000427246094), FLOAT(2.432999610900879), FLOAT(138.57098388671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.754997253417969), FLOAT(-105.47998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.622999906539917), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(159), INT(40301), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(159), '<#E[1]#M_A#B_0>', 'Heh... Então esse tipo de coisa acontece mesmo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_A#B_0>', 'Ela consegue até se sentir próxima de alguém com', INT(10), 'mãos tão sangrentas quanto as minhas...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(30.448997497558594), FLOAT(2.405999183654785), FLOAT(138.41998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.7869997024536133), FLOAT(14.187000274658203), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8819999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(30.641998291015625), FLOAT(2.405999183654785), FLOAT(138.3699951171875), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.7869997024536133), FLOAT(14.187000274658203), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8819999694824219), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'Bom, não tem por que ficar aqui por mais tempo.', INT(10), 'Vamos voltar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'Você e a gata vão se sentir mais à vontade assim', INT(10), 'que a gente devolver ela pro dono, né?'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("chr_stop_move", [INT(40556), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bd4a
    set_current_function("QSV121_07_00_END")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV121_07_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bd9b
    set_current_function("ST_Back_Ground")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9075), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

#Instructions ST_Back_Ground

    CallFunction("ST_PLAY", [INT(9075), FLOAT(90.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bdc5
    set_current_function("ST_Back_Ground2")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9075), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

#Instructions ST_Back_Ground2

    CallFunction("ST_PLAY", [INT(9075), FLOAT(270.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bdef
    set_current_function("AV_QSV121_0002")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = ['AV_QSV121_0002', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(617), UNDEF(0x0)],
    )

#Instructions AV_QSV121_0002

    CallFunction("game_is_shard_search", [])
    JumpWhenFalse("Loc_10", LoadResult(0))
    CallFunction("map_event_box_set_enable", ['AV_QSV121_0002', INT(0)])
    CallFunction("avoice_play", [INT(617), INT(0)])

    Label("Loc_10")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()