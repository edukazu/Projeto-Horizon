from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m3301",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_03B_0003",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0004",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0005",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_03B_0026",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CHR_DISABLE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "CHR_HEAD_AROUND_R",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "CHR_MOVE_TURN_RUN",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(170.0), FLOAT(2.0)],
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
	name= "EFFECT_PLAY_POS",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_BIKHATE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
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
	name= "EMO_TEN",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_WBIKKURI",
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
	name= "EV_03B_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_06_00_map_light1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_07_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_07_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_00_HEIYUE_CRAFT",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_00_HEIYUE_MOVE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_08_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_10_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_10_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "HACKING_START",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "LP_Aurora_Aeon",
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
	name= "MONSTER_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MP_SPOT_206",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MonsterNotify",
	input_args  = [UNDEF(0x1)],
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
	name= "OBJ_DOOR_ANI",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ST_Back_InnerMost",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_Elevator",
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
	name= "chr_attach_load_model",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_check_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_detach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_set_animeclip_blend_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_status_check_artsdriver",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_wait_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_stop",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), FLOAT(0.0)],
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
	name= "item_add",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_count_get",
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
	name= "map_event_box_set_exclude",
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
	name= "map_load_mons_table",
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
	name= "map_set_entry_name_disable",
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
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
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
	name= "screen_blur_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "screen_dof_set_focus_camera_look",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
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
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_map_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(840), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_name_visual_wait",
	input_args  = [UNDEF(0x1)],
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
#original file addr: 0x20a4c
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
#original file addr: 0x20a5e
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
#original file addr: 0x20a74
    set_current_function("terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions terminate

    Command("Cmd_system_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20a8f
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
#original file addr: 0x20aa5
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
#original file addr: 0x20acf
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
#original file addr: 0x20af4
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
#original file addr: 0x20b0f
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
#original file addr: 0x20b2a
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
#original file addr: 0x20b4f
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
#original file addr: 0x20b6f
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
#original file addr: 0x20b99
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
#original file addr: 0x20bb4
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
#original file addr: 0x20be8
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
#original file addr: 0x20c12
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
#original file addr: 0x20c28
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
#original file addr: 0x20c43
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
#original file addr: 0x20c63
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
#original file addr: 0x20c8d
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
#original file addr: 0x20ca3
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
#original file addr: 0x20cb9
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
#original file addr: 0x20cde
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
#original file addr: 0x20d03
    set_current_function("chr_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame

    Command("Cmd_characters_1A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20d23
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
#original file addr: 0x20d52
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
#original file addr: 0x20d81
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
#original file addr: 0x20db0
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
#original file addr: 0x20dd5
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
#original file addr: 0x20dfa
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
#original file addr: 0x20e15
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
#original file addr: 0x20e3a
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
#original file addr: 0x20e5f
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
#original file addr: 0x20e75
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
#original file addr: 0x20e82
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
#original file addr: 0x20ea2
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
#original file addr: 0x20edb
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
#original file addr: 0x20ef6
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
#original file addr: 0x20f08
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
#original file addr: 0x20f23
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
#original file addr: 0x20f39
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
#original file addr: 0x20f46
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
#original file addr: 0x20f5d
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
#original file addr: 0x20f73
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
#original file addr: 0x20f8e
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
#original file addr: 0x20fb8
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
#original file addr: 0x20fd3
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
#original file addr: 0x20fee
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
#original file addr: 0x21009
    set_current_function("map_event_box_set_exclude")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_event_box_set_exclude

    Command("Cmd_map_2A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21024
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
#original file addr: 0x21036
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
#original file addr: 0x2105b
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
#original file addr: 0x21076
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
#original file addr: 0x21091
    set_current_function("map_set_entry_name_disable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(84), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_entry_name_disable

    Command("Cmd_map_54", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x210a8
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
#original file addr: 0x210cd
    set_current_function("chr_check_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_check_flag

    Command("Cmd_characters_1F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x210e4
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
#original file addr: 0x21104
    set_current_function("chr_set_animeclip_blend_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_blend_easing

    Command("Cmd_characters_2C", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21124
    set_current_function("chr_set_look_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_look_ik_influence

    Command("Cmd_characters_41", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21144
    set_current_function("chr_look_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(66), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_camera

    Command("Cmd_characters_42", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21164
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
#original file addr: 0x2117a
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
#original file addr: 0x2119f
    set_current_function("chr_attach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(74), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_obj

    Command("Cmd_characters_4A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x211c4
    set_current_function("chr_detach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(75), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_detach_obj

    Command("Cmd_characters_4B", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x211df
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
#original file addr: 0x211fa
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
#original file addr: 0x2121a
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
#original file addr: 0x2123f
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
#original file addr: 0x2125a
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
#original file addr: 0x2128e
    set_current_function("EMO_PA")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x212cd
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2130c
    set_current_function("EMO_TEN")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_TEN

    CallFunction("chr_show_emotion", [INT(26), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2134b
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2138a
    set_current_function("EMO_WBIKKURI")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WBIKKURI

    CallFunction("chr_show_emotion", [INT(30), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x213c9
    set_current_function("chr_is_exist")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_exist

    Command("Cmd_characters_97", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x213db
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
#original file addr: 0x21405
    set_current_function("chr_status_check_artsdriver")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_artsdriver

    Command("Cmd_battlestatus_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2141c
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
#original file addr: 0x21437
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
#original file addr: 0x21475
    set_current_function("HACKING_START")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions HACKING_START

    Command("Cmd_unknown_11_00", [INT(5), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x214a0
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
#original file addr: 0x214b8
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
#original file addr: 0x214d0
    set_current_function("ST_PLAY")
    add_struct(
	id = 123,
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
#original file addr: 0x21520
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
#original file addr: 0x2153f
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
#original file addr: 0x21566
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
#original file addr: 0x2157e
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
#original file addr: 0x215a2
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
#original file addr: 0x215af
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
#original file addr: 0x215cf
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
#original file addr: 0x215dc
    set_current_function("mes_subtitle_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_subtitle_close_wait

    Command("Cmd_text_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x215f2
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
#original file addr: 0x21617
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
#original file addr: 0x2163c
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
#original file addr: 0x2165c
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
#original file addr: 0x21686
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
#original file addr: 0x2169c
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
#original file addr: 0x216ae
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
#original file addr: 0x216c0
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
#original file addr: 0x216e5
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
#original file addr: 0x21714
    set_current_function("effect_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_stop

    Command("Cmd_unknown_5_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21739
    set_current_function("effect_set_transform")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform

    Command("Cmd_unknown_5_04", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21781
    set_current_function("effect_set_transform_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_chr

    Command("Cmd_unknown_5_05", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x217d8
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
#original file addr: 0x2182f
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
#original file addr: 0x21859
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
#original file addr: 0x21874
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
#original file addr: 0x218b4
    set_current_function("item_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_add

    Command("Cmd_unknown_6_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x218d4
    set_current_function("item_count_get")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_count_get

    Command("Cmd_unknown_6_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x218e6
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
#original file addr: 0x2191a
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
#original file addr: 0x21930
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
#original file addr: 0x21955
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
#original file addr: 0x2197f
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
#original file addr: 0x219a9
    set_current_function("screen_blur_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_camera

    Command("Cmd_unknown_8_01", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x219e7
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
#original file addr: 0x219fd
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
#original file addr: 0x21a1d
    set_current_function("screen_dof_set_focus_camera_look")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_camera_look

    Command("Cmd_unknown_8_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a38
    set_current_function("screen_dof_set_focus_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_pos

    Command("Cmd_unknown_8_09", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21a62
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
#original file addr: 0x21a87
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
#original file addr: 0x21a9e
    set_current_function("ui_name_visual_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_name_visual_wait

    Command("Cmd_ui_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ab4
    set_current_function("ui_map_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_map_name_visual

    Command("Cmd_ui_02", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ad9
    set_current_function("CROSS_FADE")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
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
#original file addr: 0x21b19
    set_current_function("DOF_ON")
    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 148,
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
#original file addr: 0x21bc7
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
#original file addr: 0x21bfd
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
#original file addr: 0x21c33
    set_current_function("CHR_HEAD_AROUND_R")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_look_dir_AroundR', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_AROUND_R

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_look_dir_AroundR', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21c69
    set_current_function("CHR_MOVE_TURN_RUN")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_MOVE_TURN_RUN

    CallFunction("chr_move_to", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_0"), INT(2), INT(4194304)])
    CallFunction("chr_set_move_end_turn", [LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(3), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21cd2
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

    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_2"), INT(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_2"), INT(15)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_2"), INT(1)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_2"), INT(2)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_2"), INT(3)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_2"), INT(6)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_2"), INT(4)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_2"), INT(10)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("PARAM_2"), INT(5)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_2"), INT(11)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_2"), INT(9)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("PARAM_2"), INT(8)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("PARAM_2"), INT(63)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("PARAM_2"), INT(62)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("PARAM_2"), INT(107)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_2"), INT(12)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_2"), INT(13)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("PARAM_2"), INT(7)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_2"), INT(14)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("PARAM_2"), INT(101)))
    Command("SetAnimation", [INT(101), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(101), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("PARAM_2"), INT(100)))
    Command("SetAnimation", [INT(100), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(100), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("PARAM_2"), INT(110)))
    Command("SetAnimation", [INT(110), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(110), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("PARAM_2"), INT(103)))
    Command("SetAnimation", [INT(103), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(103), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_2"), INT(113)))
    Command("SetAnimation", [INT(113), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(113), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_2"), INT(124)))
    Command("SetAnimation", [INT(124), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(124), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("PARAM_2"), INT(125)))
    Command("SetAnimation", [INT(125), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(125), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("PARAM_2"), INT(112)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("PARAM_2"), INT(17)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("PARAM_2"), INT(18)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("PARAM_2"), INT(19)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("PARAM_2"), INT(158)))
    Command("SetAnimation", [INT(158), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(158), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("PARAM_2"), INT(159)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("PARAM_2"), INT(149)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("PARAM_2"), INT(151)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("PARAM_2"), INT(152)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("PARAM_2"), INT(153)))
    Command("SetAnimation", [INT(153), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(153), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("PARAM_2"), INT(104)))
    Command("SetAnimation", [INT(104), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEff', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_39")

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_2"), INT(20)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_2"), INT(22)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_41")

    JumpWhenFalse("Loc_42", equal(LoadVar("PARAM_2"), INT(21)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_42")

    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_2"), INT(23)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_43")

    JumpWhenFalse("Loc_44", equal(LoadVar("PARAM_2"), INT(24)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    JUMP('Loc_3')

    Label("Loc_44")

    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("PARAM_2"), INT(2), 'AniEvBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_3")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22c5b
    set_current_function("CHR_SHOW")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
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
#original file addr: 0x22c9a
    set_current_function("CHR_ERASE")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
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
#original file addr: 0x22cd9
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions CHR_DISABLE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d18
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d5a
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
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
#original file addr: 0x22e45
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22e75
    set_current_function("OBJ_DOOR_ANI")
    add_struct(
	id = 125,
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
    JumpWhenFalse("Loc_45", or3(equal(LoadVar("PARAM_1"), 'open1'), equal(LoadVar("PARAM_1"), 'open2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Open'])
    JUMP('Loc_46')

    Label("Loc_45")

    JumpWhenFalse("Loc_46", or3(equal(LoadVar("PARAM_1"), 'close1'), equal(LoadVar("PARAM_1"), 'close2')))
    Command("Cmd_map_14", [LoadVar("PARAM_2"), 'door.Close'])

    Label("Loc_46")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22f0d
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_POS

    CallFunction("effect_play", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), INT(0), LoadVar("PARAM_0"), INT(-1)])
    CallFunction("effect_set_transform", [LoadVar("PARAM_12"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22f8d
    set_current_function("Init")
    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m3301', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_m3301'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22fab
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2848), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2848), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = ['HealObj01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2849), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(1), INT(2848), INT(0)])
    CallFunction("set_flag", [INT(2848)])
    CallFunction("map_set_heal_obj", ['HealObj01', INT(1), INT(2849), INT(0)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("MONSTER_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23053
    set_current_function("LPST_setting")
    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_a', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_c', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_d', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_e', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['ST_Elevator', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = ['ST_Elevator', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_a', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_b', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_c', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_d', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = ['LookPoint_switch_e', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['ST_Elevator', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = ['ST_Elevator', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("map_set_lookpoint_enable", ['LookPoint_switch_a', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['LookPoint_switch_b', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['LookPoint_switch_c', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['LookPoint_switch_d', INT(0)])
    CallFunction("map_set_lookpoint_enable", ['LookPoint_switch_e', INT(0)])
    CallFunction("map_event_box_set_enable", ['ST_Elevator', INT(0)])
    CallFunction("map_event_box_set_exclude", ['ST_Elevator', INT(0)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_47", LoadResult(0))

    Label("Loc_47")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23135
    set_current_function("OBJECT_setting")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_a', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_door_a', UNDEF(0x0), 'reiease1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_door_a', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_b', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_b', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_c00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_c01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_d00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_d01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_e', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_e00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_e01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_door04', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_pl', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = ['go_t2040', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_pl', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32289), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32289), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32290), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win02_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32290), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(113), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_a', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_door_a', UNDEF(0x0), 'reiease1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_door_a', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_b', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_b', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_c00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_c01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_d00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_gim_d01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_swith_e', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_e00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_EV_floor_e01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['m3300_door04', UNDEF(0x0), INT(393216), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_pl', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = ['go_t2040', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_02', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_05', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_06', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_07', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_pl', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32289), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32289), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32290), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win02_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32290), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(113), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_obj_play_animeclip", ['m3300_EV_swith_a', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_door_a', 'reiease1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_reset_flag", ['m3300_EV_door_a', INT(393216)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_swith_b', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_floor_b', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_swith_c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['m3300_EV_gim_c00', INT(2048)])
    CallFunction("map_obj_set_flag", ['m3300_EV_gim_c01', INT(2048)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_swith_d', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['m3300_EV_gim_d00', INT(2048)])
    CallFunction("map_obj_set_flag", ['m3300_EV_gim_d01', INT(2048)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_swith_e', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_floor_e00', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['m3300_EV_floor_e01', 'wait1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_flag", ['m3300_door04', INT(393216)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_00', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_01', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_02', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_03', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_04', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_05', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_06', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_07', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_08', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_09', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_10', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_11', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_12', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_13', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_14', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_15', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_off_16', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_00', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_01', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_02', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_03', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_04', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_05', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_06', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_07', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_08', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_09', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_10', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_11', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_12', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_13', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_14', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_15', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_16', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_on_pl', INT(1024)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_48", LoadResult(0))
    CallFunction("map_set_entry_name_disable", ['go_t2040', INT(1)])
    CallFunction("flag", [INT(32288)])
    JumpWhenFalse("Loc_49", LoadResult(0))
    CallFunction("map_obj_set_flag", ['ev_light_off_00', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_01', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_02', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_03', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_04', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_05', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_06', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_07', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_08', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_09', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_10', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_11', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_12', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_13', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_14', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_15', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_16', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_00', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_01', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_02', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_03', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_04', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_05', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_06', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_07', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_08', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_09', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_10', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_11', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_12', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_13', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_14', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_15', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_16', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_pl', INT(1024)])

    Label("Loc_49")

    CallFunction("flag", [INT(32288)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32289)])
    JumpWhenFalse("Loc_50", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3_k', FLOAT(0.0), INT(1), INT(0)])

    Label("Loc_50")

    CallFunction("flag", [INT(32289)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32290)])
    JumpWhenFalse("Loc_51", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win02_k', FLOAT(0.0), INT(0), INT(0)])

    Label("Loc_51")

    CallFunction("flag", [INT(32290)])
    JumpWhenFalse("Loc_52", isfalse(LoadResult(0)))
    CallFunction("map_obj_play_animeclip", ['m3300_door00', 'wait', FLOAT(0.0), INT(0), INT(0)])

    Label("Loc_52")

    CallFunction("set_flag", [INT(22)])
    CallFunction("set_flag", [INT(113)])

    Label("Loc_48")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23cbc
    set_current_function("MONSTER_setting")
    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(32288), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

#Instructions MONSTER_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    CallFunction("flag", [INT(32288)])
    JumpWhenFalse("Loc_53", isfalse(LoadResult(0)))
    AssignVar("VAR_0", 'まだ ベガス社Ｂ５Ｆに降りる～シャード展開が封印～攻略開始 が終了していない')
    POP2(1)
    CallFunction("chr_is_exist", [INT(62990)])
    JumpWhenFalse("Loc_54", LoadResult(0))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_00 が配置されている')
    POP2(1)
    CallFunction("chr_check_flag", [INT(62990), INT(1)])
    JumpWhenFalse("Loc_54", isfalse(LoadResult(0)))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_00 が有効化されているので無効化する')
    POP2(1)
    CallFunction("CHR_DISABLE", [INT(62990)])

    Label("Loc_54")

    CallFunction("chr_is_exist", [INT(62991)])
    JumpWhenFalse("Loc_55", LoadResult(0))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_01 が配置されている')
    POP2(1)
    CallFunction("chr_check_flag", [INT(62991), INT(1)])
    JumpWhenFalse("Loc_55", isfalse(LoadResult(0)))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_01 が有効化されているので無効化する')
    POP2(1)
    CallFunction("CHR_DISABLE", [INT(62991)])

    Label("Loc_55")

    CallFunction("chr_is_exist", [INT(62992)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_02 が配置されている')
    POP2(1)
    CallFunction("chr_check_flag", [INT(62992), INT(1)])
    JumpWhenFalse("Loc_56", isfalse(LoadResult(0)))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_02 が有効化されているので無効化する')
    POP2(1)
    CallFunction("CHR_DISABLE", [INT(62992)])

    Label("Loc_56")

    CallFunction("chr_is_exist", [INT(62993)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_03 が配置されている')
    POP2(1)
    CallFunction("chr_check_flag", [INT(62993), INT(1)])
    JumpWhenFalse("Loc_53", isfalse(LoadResult(0)))
    AssignVar("VAR_0", 'CHR_MON_EVBT_UNIT_03 が有効化されているので無効化する')
    POP2(1)
    CallFunction("CHR_DISABLE", [INT(62993)])

    Label("Loc_53")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23e96
    set_current_function("EV_03B_06_00_map_light1")
    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41329), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_10', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_11', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_15', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_16', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_03', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_04', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_00', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_01', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_12', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_08', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_09', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_13', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = ['ev_light_off_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = ['ev_light_on_14', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions EV_03B_06_00_map_light1

    CallFunction("sound_play_se", [INT(41521), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41329), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_set_flag", ['ev_light_off_10', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_11', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_15', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_16', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_03', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_04', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_10', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_11', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_15', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_16', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_03', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_04', INT(1024)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("map_obj_set_flag", ['ev_light_off_00', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_01', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_12', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_00', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_01', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_12', INT(1024)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("map_obj_set_flag", ['ev_light_off_08', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_09', INT(1024)])
    CallFunction("map_obj_set_flag", ['ev_light_off_13', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_08', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_09', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_13', INT(1024)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("map_obj_set_flag", ['ev_light_off_14', INT(1024)])
    CallFunction("map_obj_reset_flag", ['ev_light_on_14', INT(1024)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2421a
    set_current_function("EV_03B_06_00")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(813), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.979999542236328), UNDEF(0x0), FLOAT(2.184999465942383), UNDEF(0x0), FLOAT(-16.063995361328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.690998077392578), UNDEF(0x0), FLOAT(90.05999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.903999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8997', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(11.64699935913086), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.941993713378906), UNDEF(0x0), FLOAT(274.511962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(12.407997131347656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.639999389648438), UNDEF(0x0), FLOAT(286.9619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(11.185997009277344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.772998809814453), UNDEF(0x0), FLOAT(270.595947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(11.32699966430664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.75899887084961), UNDEF(0x0), FLOAT(269.095947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(12.891998291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.375999450683594), UNDEF(0x0), FLOAT(265.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(12.118000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.185997009277344), UNDEF(0x0), FLOAT(267.198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-1.8299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-37.524993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(1.5429997444152832), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-36.0419921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.7439999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-40.011993408203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-0.9859998226165771), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-42.94499206542969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['m33dor04', UNDEF(0x0), 'wait1', UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.477996826171875), UNDEF(0x0), FLOAT(1.2079997062683105), UNDEF(0x0), FLOAT(-16.628997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.878997802734375), UNDEF(0x0), FLOAT(59.037994384765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.86299991607666), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.55099868774414), UNDEF(0x0), FLOAT(1.0989999771118164), UNDEF(0x0), FLOAT(-16.756996154785156), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.278999328613281), UNDEF(0x0), FLOAT(61.248992919921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8479995727539062), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(11.051998138427734), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.7449951171875), UNDEF(0x0), FLOAT(270.0009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(12.419998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.308998107910156), UNDEF(0x0), FLOAT(270.0029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(10.180000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.903999328613281), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(10.576000213623047), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.029998779296875), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(12.983997344970703), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.26099395751953), UNDEF(0x0), FLOAT(269.9989013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(11.664997100830078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.4219970703125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(8.959999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.742996215820312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(9.583000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.305999755859375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(8.416000366210938), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.902999877929688), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(8.687000274658203), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.027999877929688), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(9.400997161865234), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.419998168945312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(10.211997985839844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.258995056152344), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.25999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7899999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.6099998950958252), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43301), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['m33dor04', UNDEF(0x0), 'close1', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.708000183105469), UNDEF(0x0), FLOAT(1.500999927520752), UNDEF(0x0), FLOAT(-16.77899932861328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.993999481201172), UNDEF(0x0), FLOAT(100.18399047851562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8809998035430908), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Basement floor five... So this is where they were', UNDEF(0x0), INT(10), UNDEF(0x0), 'making the drugs, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2422), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0349998474121094), UNDEF(0x0), FLOAT(3.131999969482422), UNDEF(0x0), FLOAT(-19.727996826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.657997131347656), UNDEF(0x0), FLOAT(174.7769775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.918998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.28999996185302734), UNDEF(0x0), FLOAT(2.479999542236328), UNDEF(0x0), FLOAT(-19.461997985839844), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.168998718261719), UNDEF(0x0), FLOAT(167.91497802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.833999633789062), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(95), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(8.280998229980469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.011993408203125), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(9.681999206542969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.714996337890625), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(7.4589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.044998168945312), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(9.027999877929688), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.87099838256836), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(11.118000030517578), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.599998474121094), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(10.38699722290039), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.43899917602539), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7589998245239258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.008995056152344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.6369996070861816), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-17.711997985839844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.042999267578125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.7300000190734863), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.868000030517578), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(2.7109994888305664), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.597000122070312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(1.4010000228881836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.435997009277344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.25999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7899999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.6099998950958252), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'pvis_m3301', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.33799993991851807), UNDEF(0x0), FLOAT(1.625), UNDEF(0x0), FLOAT(-57.269989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.306999206542969), UNDEF(0x0), FLOAT(-171.9029541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.554998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9779999256134033), UNDEF(0x0), FLOAT(1.625), UNDEF(0x0), FLOAT(-57.38299560546875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.306999206542969), UNDEF(0x0), FLOAT(-171.9029541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.554998397827148), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.932999849319458), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.157997131347656), UNDEF(0x0), FLOAT(189.0780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.5629997253417969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.885997772216797), UNDEF(0x0), FLOAT(192.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.759994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.6610000133514404), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.730998992919922), UNDEF(0x0), FLOAT(195.30999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.45299994945526123), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.946998596191406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1.169999599456787), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(-15.654998779296875), UNDEF(0x0), FLOAT(170.83795166015625), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(-29.24199676513672), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4930000305175781), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(-16.117996215820312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.85999870300293), UNDEF(0x0), FLOAT(-27.659996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9700000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[A]#M_0#B_0>', UNDEF(0x0), 'Pretty crazy that Almata was able to threaten Dillon', UNDEF(0x0), INT(10), UNDEF(0x0), 'into setting this place up.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Well, they definitely had the mira to pull it off... I', UNDEF(0x0), INT(10), UNDEF(0x0), 'mean, they were using some of the most cutting-edge', UNDEF(0x0), INT(10), UNDEF(0x0), 'airships in the world.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.049999713897705), UNDEF(0x0), FLOAT(1.3849997520446777), UNDEF(0x0), FLOAT(-15.92300033569336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.48299789428711), UNDEF(0x0), FLOAT(23.454994201660156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.432999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'After the police took charge of the area, it seems the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Verne Company completely sealed it off.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3#80w2[autoE2]]#M_2#B_0>', UNDEF(0x0), "That would explain why I'm not getting any", UNDEF(0x0), INT(10), UNDEF(0x0), 'feedback. All of the traps seem to have been', UNDEF(0x0), INT(10), UNDEF(0x0), 'dismantled, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_4#B_0>', UNDEF(0x0), 'Meaning, we should be able to make our way to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'control terminal, no prob—', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41610), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.864999771118164), UNDEF(0x0), FLOAT(1.3369998931884766), UNDEF(0x0), FLOAT(-14.10799789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.895000457763672), UNDEF(0x0), FLOAT(-171.31396484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.83599853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7569999694824219), UNDEF(0x0), FLOAT(1.2969999313354492), UNDEF(0x0), FLOAT(-14.09000015258789), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.437000274658203), UNDEF(0x0), FLOAT(-169.97998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.826999664306641), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(95), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7649998664855957), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.157997131347656), UNDEF(0x0), FLOAT(189.0780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.3949999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.808998107910156), UNDEF(0x0), FLOAT(192.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.759994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.6610000133514404), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.1199951171875), UNDEF(0x0), FLOAT(195.30999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.2849999666213989), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.185997009277344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1.251999855041504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.805999755859375), UNDEF(0x0), FLOAT(170.83795166015625), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36106), UNDEF(0x0), '<C1>Unregistered lifeforms detected—please present your', UNDEF(0x0), INT(10), UNDEF(0x0), 'twelve-digit identification code.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36107), UNDEF(0x0), '<C1>If you are indeed registered with our system, I repeat:', UNDEF(0x0), INT(10), UNDEF(0x0), 'please present your twelve-digit identification code.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E[E]#B_8#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[3]#B_2#M_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(1.678999900817871), UNDEF(0x0), FLOAT(-16.961997985839844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.467994689941406), UNDEF(0x0), FLOAT(-14.720996856689453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.745999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'W-Wait a sec...!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Damn it, the security system's still live!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8769998550415039), UNDEF(0x0), FLOAT(1.4519996643066406), UNDEF(0x0), FLOAT(-16.191993713378906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.21500015258789), UNDEF(0x0), FLOAT(31.808998107910156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.998999834060669), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHold', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'No one said anything about a code!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(210.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), 'Lapis, can you handle this?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.251999855041504), UNDEF(0x0), FLOAT(1.2300000190734863), UNDEF(0x0), FLOAT(-15.875999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.887996673583984), UNDEF(0x0), FLOAT(-33.50999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8629999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[D]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Ngh... Doesn't look like it. It's not automated.", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41610), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3409996032714844), UNDEF(0x0), FLOAT(0.9800000190734863), UNDEF(0x0), FLOAT(-11.277999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.661998748779297), UNDEF(0x0), FLOAT(175.4969482421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.630000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8379998207092285), UNDEF(0x0), FLOAT(0.9800000190734863), UNDEF(0x0), FLOAT(-11.253997802734375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.661998748779297), UNDEF(0x0), FLOAT(175.4969482421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.630000114440918), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(95), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'EOS-2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36108), UNDEF(0x0), '<C1>Correct. I am EOS-2, the administrative holo', UNDEF(0x0), INT(10), UNDEF(0x0), 'responsible for the terminal Aurōra Ion.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36109), UNDEF(0x0), '<C1>Registering all individuals within range as intruders.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Commencing activation of security automatons.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_03B_06_00_map_light1', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07199999690055847), UNDEF(0x0), FLOAT(1.0439996719360352), UNDEF(0x0), FLOAT(-28.354995727539062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.014999389648438), UNDEF(0x0), FLOAT(167.886962890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.99899959564209), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1679999828338623), UNDEF(0x0), FLOAT(0.9599997997283936), UNDEF(0x0), FLOAT(-28.374000549316406), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.833000183105469), UNDEF(0x0), FLOAT(169.2969970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.98699951171875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7649998664855957), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.157997131347656), UNDEF(0x0), FLOAT(179.5679931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.5920000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.329998016357422), UNDEF(0x0), FLOAT(192.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.759994506835938), UNDEF(0x0), FLOAT(196.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.554999828338623), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.784000396728516), UNDEF(0x0), FLOAT(199.07000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.8139998912811279), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.182998657226562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1.0729999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.17300033569336), UNDEF(0x0), FLOAT(170.83795166015625), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-1.8299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.85699462890625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(1.5429997444152832), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.070999145507812), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.7439999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-31.034996032714844), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-0.9859998226165771), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-32.45098876953125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvSingleFootSE_01', UNDEF(0x0), INT(41084), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.25999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(0.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.7899999618530273), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36110), UNDEF(0x0), '<C1>It is suggested that you evacuate immediately.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), '<K>It was able to determine we were intruders that', UNDEF(0x0), INT(10), UNDEF(0x0), 'quickly?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.017999999225139618), UNDEF(0x0), FLOAT(1.360999584197998), UNDEF(0x0), FLOAT(-16.68999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.711997985839844), UNDEF(0x0), FLOAT(12.03799819946289), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8849997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Certainly not your average holo.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'I think it has about the same decision-making', UNDEF(0x0), INT(10), UNDEF(0x0), 'capabilities as FIO!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "It seems to have enabled an anti-shard field. It's", UNDEF(0x0), INT(10), UNDEF(0x0), 'active throughout the entire floor.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[E]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_4#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.622999906539917), UNDEF(0x0), FLOAT(1.2549996376037598), UNDEF(0x0), FLOAT(-16.378997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), FLOAT(77.32498168945312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7289998531341553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-1.8299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.85699462890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(1.5429997444152832), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.070999145507812), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.7439999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-31.034996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-0.9859998226165771), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-32.45098876953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(2.114999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.287994384765625), UNDEF(0x0), FLOAT(210.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_4#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[E]#M_2#B[3]>', UNDEF(0x0), 'What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), "You're telling me we have to fight WITHOUT", UNDEF(0x0), INT(10), UNDEF(0x0), 'shards?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.26499998569488525), UNDEF(0x0), FLOAT(1.3129997253417969), UNDEF(0x0), FLOAT(-17.070999145507812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2059999704360962), UNDEF(0x0), FLOAT(-171.2359619140625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9119997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.34200000762939453), UNDEF(0x0), FLOAT(1.315000057220459), UNDEF(0x0), FLOAT(-17.093994140625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2059999704360962), UNDEF(0x0), FLOAT(-171.2359619140625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9119997024536133), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.7649998664855957), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-16.157997131347656), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(1.5920000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.329998016357422), UNDEF(0x0), FLOAT(192.1319580078125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.554999828338623), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.784000396728516), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.8139998912811279), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.182998657226562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1.0729999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.17300033569336), UNDEF(0x0), FLOAT(170.83795166015625), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62992), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-2.5769996643066406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-25.46099853515625), UNDEF(0x0), FLOAT(17.4739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(2.5759992599487305), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-25.322998046875), UNDEF(0x0), FLOAT(345.669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.7439999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-27.027999877929688), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(-0.9859998226165771), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-28.90899658203125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvSingleFootSE_01', UNDEF(0x0), INT(41084), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(0.25999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(0.5799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.08499997854232788), UNDEF(0x0), FLOAT(1.3269996643066406), UNDEF(0x0), FLOAT(-16.98699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.116999626159668), UNDEF(0x0), FLOAT(14.122997283935547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), 'Okay, fine. Shards may be a no-go, but we still got', UNDEF(0x0), INT(10), UNDEF(0x0), 'ZOC and quick arts, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1#80w0[autoE0]]#M_A#B_0>', UNDEF(0x0), 'Indeed. Now, let us make haste to the terminal!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), 'I might not be able to provide any shard support, but', UNDEF(0x0), INT(10), UNDEF(0x0), "I've still got your backs!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.4589996337890625), UNDEF(0x0), FLOAT(-14.578998565673828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6869993209838867), UNDEF(0x0), FLOAT(-172.65496826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(1.1729998588562012), UNDEF(0x0), FLOAT(-14.578998565673828), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.505996704101562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), "<K>P-Please tell me we're gonna be okay...!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_06_00

    CallFunction("EVENT_BEGIN", [INT(813)])
    CallFunction("camera_lookat", [FLOAT(8.979999542236328), FLOAT(2.184999465942383), FLOAT(-16.063995361328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.690998077392578), FLOAT(90.05999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.903999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8997', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(62990), or1(INT(2), INT(64))])
    CallFunction("chr_set_flag", [INT(62991), or1(INT(2), INT(64))])
    CallFunction("chr_set_flag", [INT(62992), or1(INT(2), INT(64))])
    CallFunction("chr_set_flag", [INT(62993), or1(INT(2), INT(64))])
    CallFunction("chr_face", [INT(17), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_0#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(11.64699935913086), FLOAT(0.0), FLOAT(-16.941993713378906), FLOAT(274.511962890625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(12.407997131347656), FLOAT(0.0), FLOAT(-17.639999389648438), FLOAT(286.9619140625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(11.185997009277344), FLOAT(0.0), FLOAT(-15.772998809814453), FLOAT(270.595947265625)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(11.32699966430664), FLOAT(0.0), FLOAT(-14.75899887084961), FLOAT(269.095947265625)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(12.891998291015625), FLOAT(0.0), FLOAT(-16.375999450683594), FLOAT(265.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(12.118000030517578), FLOAT(0.0), FLOAT(-15.185997009277344), FLOAT(267.198974609375)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-1.8299999237060547), FLOAT(0.0), FLOAT(-37.524993896484375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(1.5429997444152832), FLOAT(0.0), FLOAT(-36.0419921875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(0.7439999580383301), FLOAT(0.0), FLOAT(-40.011993408203125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-0.9859998226165771), FLOAT(-0.0), FLOAT(-42.94499206542969), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("OBJ_DOOR_ANI", ['m33dor04', 'wait1', INT(0)])
    CallFunction("camera_lookat", [FLOAT(11.477996826171875), FLOAT(1.2079997062683105), FLOAT(-16.628997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.878997802734375), FLOAT(59.037994384765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.86299991607666), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.55099868774414), FLOAT(1.0989999771118164), FLOAT(-16.756996154785156), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.278999328613281), FLOAT(61.248992919921875), FLOAT(-0.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.8479995727539062), INT(2), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(11.051998138427734), FLOAT(0.0), FLOAT(-16.7449951171875), FLOAT(270.0009765625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(12.419998168945312), FLOAT(0.0), FLOAT(-17.308998107910156), FLOAT(270.0029296875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(10.180000305175781), FLOAT(0.0), FLOAT(-15.903999328613281), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(10.576000213623047), FLOAT(0.0), FLOAT(-15.029998779296875), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(12.983997344970703), FLOAT(0.0), FLOAT(-16.26099395751953), FLOAT(269.9989013671875)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(11.664997100830078), FLOAT(0.0), FLOAT(-15.4219970703125), FLOAT(270.0)])
    CallFunction("chr_move_to", [INT(17), FLOAT(8.959999084472656), FLOAT(0.0), FLOAT(-16.742996215820312), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(9.583000183105469), FLOAT(0.0), FLOAT(-17.305999755859375), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(8.416000366210938), FLOAT(0.0), FLOAT(-15.902999877929688), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(8.687000274658203), FLOAT(0.0), FLOAT(-15.027999877929688), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(9.400997161865234), FLOAT(0.0), FLOAT(-15.419998168945312), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(121), FLOAT(10.211997985839844), FLOAT(0.0), FLOAT(-16.258995056152344), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(23), FLOAT(0.25999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(24), FLOAT(0.5799999237060547), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(17), FLOAT(0.7899999618530273), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(18), FLOAT(0.1199999749660492), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(173), FLOAT(0.6099998950958252), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(121), FLOAT(0.9499998092651367), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43301)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("OBJ_DOOR_ANI", ['m33dor04', 'close1', INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(8.708000183105469), FLOAT(1.500999927520752), FLOAT(-16.77899932861328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.993999481201172), FLOAT(100.18399047851562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8809998035430908), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_wait_move", [INT(17)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_0#B_0>', 'Quinto andar do subsolo... Então era aqui que eles estavam', INT(10), 'fabricando as drogas, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_forward", [INT(17), INT(5), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(18), INT(5), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_forward", [INT(121), INT(5), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("SOUND_PLAY_BGM", [INT(2422), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-2.0349998474121094), FLOAT(3.131999969482422), FLOAT(-19.727996826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.657997131347656), FLOAT(174.7769775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.918998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.28999996185302734), FLOAT(2.479999542236328), FLOAT(-19.461997985839844), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.168998718261719), FLOAT(167.91497802734375), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.833999633789062), INT(6), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(6), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(95)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(121), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(8.280998229980469), FLOAT(0.0), FLOAT(-17.011993408203125), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(9.681999206542969), FLOAT(0.0), FLOAT(-17.714996337890625), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(7.4589996337890625), FLOAT(0.0), FLOAT(-16.044998168945312), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(9.027999877929688), FLOAT(0.0), FLOAT(-14.87099838256836), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(11.118000030517578), FLOAT(0.0), FLOAT(-16.599998474121094), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(10.38699722290039), FLOAT(0.0), FLOAT(-15.43899917602539), FLOAT(270.0)])
    CallFunction("chr_move_to", [INT(17), FLOAT(0.7589998245239258), FLOAT(0.0), FLOAT(-17.008995056152344), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(1.6369996070861816), FLOAT(0.0), FLOAT(-17.711997985839844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(-16.042999267578125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(0.7300000190734863), FLOAT(0.0), FLOAT(-14.868000030517578), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(121), FLOAT(2.7109994888305664), FLOAT(0.0), FLOAT(-16.597000122070312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(1.4010000228881836), FLOAT(0.0), FLOAT(-15.435997009277344), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(23), FLOAT(0.25999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(24), FLOAT(0.5799999237060547), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(17), FLOAT(0.7899999618530273), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(18), FLOAT(0.1199999749660492), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(173), FLOAT(0.6099998950958252), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(121), FLOAT(0.9499998092651367), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_map_name_visual", [INT(0), 'pvis_m3301', INT(840), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(0.33799993991851807), FLOAT(1.625), FLOAT(-57.269989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.306999206542969), FLOAT(-171.9029541015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.554998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9779999256134033), FLOAT(1.625), FLOAT(-57.38299560546875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.306999206542969), FLOAT(-171.9029541015625), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.554998397827148), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(121), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(121), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_flag", [INT(173), INT(8)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(0.932999849319458), FLOAT(0.0), FLOAT(-16.157997131347656), FLOAT(189.0780029296875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(1.5629997253417969), FLOAT(0.0), FLOAT(-15.885997772216797), FLOAT(192.1319580078125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-0.013999998569488525), FLOAT(0.0), FLOAT(-16.759994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.6610000133514404), FLOAT(0.0), FLOAT(-15.730998992919922), FLOAT(195.30999755859375)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(0.45299994945526123), FLOAT(0.0), FLOAT(-14.946998596191406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-1.169999599456787), FLOAT(0.03999999165534973), FLOAT(-15.654998779296875), FLOAT(170.83795166015625)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(1.0209999084472656), FLOAT(1.299999713897705), FLOAT(-29.24199676513672), FLOAT(0.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianLoop', INT(0)])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(1.4930000305175781), FLOAT(1.3189997673034668), FLOAT(-16.117996215820312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.85999870300293), FLOAT(-27.659996032714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9700000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTekosiRyote', INT(-1), FLOAT(1.0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(18), '<#E[A]#M_0#B_0>', 'Muita loucura que a Almata tenha conseguido ameaçar o Dillon', INT(10), 'pra montar este lugar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(121), INT(18), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(121), '<#E_2#M_2#B_0>', 'Bom, eles definitivamente tinham os miras pra bancar isso...', INT(10), 'Digo, eles usavam alguns dos dirigíveis de', INT(10), 'ponta mais avançados do mundo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-1.049999713897705), FLOAT(1.3849997520446777), FLOAT(-15.92300033569336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.48299789428711), FLOAT(23.454994201660156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.432999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(24), FLOAT(10.0), FLOAT(30.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', 'Depois que a polícia assumiu a área, parece que a', INT(10), 'Companhia Verne a selou completamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[3#80w2[autoE2]]#M_2#B_0>', 'Isso explicaria por que não estou recebendo nenhum', INT(10), 'retorno. Todas as armadilhas parecem ter sido', INT(10), 'desmanteladas também.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_4#B_0>', 'O que significa que devemos conseguir chegar ao', INT(10), 'terminal de controle, sem probl—'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41610), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(173), '#E_4#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(30.0), FLOAT(20.0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(24), FLOAT(30.0), FLOAT(0.0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(121), '#E_4#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(121), FLOAT(30.0), FLOAT(-10.0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(1.864999771118164), FLOAT(1.3369998931884766), FLOAT(-14.10799789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.895000457763672), FLOAT(-171.31396484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.83599853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7569999694824219), FLOAT(1.2969999313354492), FLOAT(-14.09000015258789), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.437000274658203), FLOAT(-169.97998046875), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.826999664306641), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(95)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(0.7649998664855957), FLOAT(0.0), FLOAT(-16.157997131347656), FLOAT(189.0780029296875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(1.3949999809265137), FLOAT(0.0), FLOAT(-15.808998107910156), FLOAT(192.1319580078125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-0.013999998569488525), FLOAT(0.0), FLOAT(-16.759994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.6610000133514404), FLOAT(0.0), FLOAT(-16.1199951171875), FLOAT(195.30999755859375)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(0.2849999666213989), FLOAT(0.0), FLOAT(-15.185997009277344), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-1.251999855041504), FLOAT(0.0), FLOAT(-15.805999755859375), FLOAT(170.83795166015625)])
    CallFunction("chr_look_dir", [INT(17), FLOAT(30.0), FLOAT(-10.0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(18), FLOAT(30.0), FLOAT(20.0), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(23), FLOAT(30.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(40601), 'Voz'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36106), '<C1>Formas de vida não registradas detectadas—por favor, apresentem seu', INT(10), 'código de identificação de doze dígitos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36107), '<C1>Se vocês estiverem de fato registrados em nosso sistema, repito:', INT(10), 'por favor, apresentem seu código de identificação de doze dígitos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40601), ''])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(121), INT(0), INT(0), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvOdoroki', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(121), '#E[E]#B_8#M_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTemune', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(173), '#E[3]#B_2#M_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(1.678999900817871), FLOAT(-16.961997985839844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.467994689941406), FLOAT(-14.720996856689453), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.745999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_look_dir", [INT(121), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(121), INT(23), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(121), '<#E_8#M_2#B_0>', 'E-Espera um pouco...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_6#M_2#B_0>', 'Droga, o sistema de segurança ainda está ativo!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.8769998550415039), FLOAT(1.4519996643066406), FLOAT(-16.191993713378906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.21500015258789), FLOAT(31.808998107910156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.998999834060669), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(18), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvPhoneHold', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', 'Ninguém falou nada sobre um código!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(17), FLOAT(0.0), FLOAT(10.0), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(210.0), multiply(FLOAT(120.0), FLOAT(0.7999999523162842)), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B[3]>', 'Lapis, você consegue lidar com isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-1.251999855041504), FLOAT(1.2300000190734863), FLOAT(-15.875999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.887996673583984), FLOAT(-33.50999450683594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8629999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(173), '#E[D]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(5.0), FLOAT(0.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', 'Ngh... Parece que não. Não é automatizado.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41610), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-1.3409996032714844), FLOAT(0.9800000190734863), FLOAT(-11.277999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.661998748779297), FLOAT(175.4969482421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.630000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8379998207092285), FLOAT(0.9800000190734863), FLOAT(-11.253997802734375), INT(20), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.661998748779297), FLOAT(175.4969482421875), FLOAT(-0.0), INT(20), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.630000114440918), INT(20), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(20), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(95)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(40601), 'EOS-2'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36108), '<C1>Correto. Eu sou EOS-2, o holograma administrativo', INT(10), 'responsável pelo terminal Aurōra Ion.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(121), FLOAT(30.0), FLOAT(-45.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36109), '<C1>Registrando todos os indivíduos no alcance como intrusos.', INT(10), 'Iniciando ativação de autômatos de segurança.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_03B_06_00_map_light1'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.07199999690055847), FLOAT(1.0439996719360352), FLOAT(-28.354995727539062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.014999389648438), FLOAT(167.886962890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.99899959564209), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1679999828338623), FLOAT(0.9599997997283936), FLOAT(-28.374000549316406), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.833000183105469), FLOAT(169.2969970703125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.98699951171875), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(0.7649998664855957), FLOAT(0.0), FLOAT(-16.157997131347656), FLOAT(179.5679931640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(1.5920000076293945), FLOAT(0.0), FLOAT(-15.329998016357422), FLOAT(192.1319580078125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-0.013999998569488525), FLOAT(0.0), FLOAT(-16.759994506835938), FLOAT(196.84197998046875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.554999828338623), FLOAT(0.0), FLOAT(-15.784000396728516), FLOAT(199.07000732421875)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(0.8139998912811279), FLOAT(0.0), FLOAT(-15.182998657226562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-1.0729999542236328), FLOAT(0.0), FLOAT(-15.17300033569336), FLOAT(170.83795166015625)])
    CallFunction("chr_look_chr", [INT(17), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(121), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(62992), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(62990), INT(2)])
    CallFunction("chr_reset_flag", [INT(62991), INT(2)])
    CallFunction("chr_reset_flag", [INT(62992), INT(2)])
    CallFunction("chr_reset_flag", [INT(62993), INT(2)])
    CallFunction("chr_set_stealth", [INT(62990), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_set_stealth", [INT(62991), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_set_stealth", [INT(62992), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_set_stealth", [INT(62993), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_move_to", [INT(62990), FLOAT(-1.8299999237060547), FLOAT(0.0), FLOAT(-28.85699462890625), FLOAT(2.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(62991), FLOAT(1.5429997444152832), FLOAT(0.0), FLOAT(-28.070999145507812), FLOAT(2.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(62992), FLOAT(0.7439999580383301), FLOAT(0.0), FLOAT(-31.034996032714844), FLOAT(2.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(62993), FLOAT(-0.9859998226165771), FLOAT(0.0), FLOAT(-32.45098876953125), FLOAT(2.0), INT(1), INT(0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvSingleFootSE_01', INT(41084), FLOAT(-8.0), FLOAT(0.5999999046325684), INT(10)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62990), FLOAT(0.25999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62991), FLOAT(0.5799999237060547), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62992), FLOAT(0.7899999618530273), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62993), FLOAT(0.1199999749660492), INT(0)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(62990), FLOAT(0.0), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(62991), FLOAT(0.0), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(62992), FLOAT(0.0), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_stealth", [INT(62993), FLOAT(0.0), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_reset_flag", [INT(62990), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_reset_flag", [INT(62991), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_reset_flag", [INT(62992), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_reset_flag", [INT(62993), INT(64)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36110), '<C1>Sugere-se que vocês evacuem imediatamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40601), ''])
    CallFunction("chr_wait_move", [INT(62990)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvPhoneHoldEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_6#M_6#B_0>', '<K>Conseguiu determinar que éramos intrusos tão', INT(10), 'rápido assim?!'])
    CallFunction("wait_prompt", [])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("camera_lookat", [FLOAT(0.017999999225139618), FLOAT(1.360999584197998), FLOAT(-16.68999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.711997985839844), FLOAT(12.03799819946289), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8849997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_2'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_2'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_2'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_2'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', 'Certamente não é um holograma comum.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0>', 'Acho que tem quase a mesma capacidade de tomada de', INT(10), 'decisão que a FIO!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTemuneEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_6#M_6#B_0>', 'Parece ter ativado um campo anti-shard. Está', INT(10), 'ativo por todo o andar.'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_BIKHATE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E[E]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_4#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(0.622999906539917), FLOAT(1.2549996376037598), FLOAT(-16.378997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0369997024536133), FLOAT(77.32498168945312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7289998531341553), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_stop_move", [INT(62990), INT(0)])
    CallFunction("chr_stop_move", [INT(62991), INT(0)])
    CallFunction("chr_stop_move", [INT(62992), INT(0)])
    CallFunction("chr_stop_move", [INT(62993), INT(0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-1.8299999237060547), FLOAT(0.0), FLOAT(-28.85699462890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(1.5429997444152832), FLOAT(0.0), FLOAT(-28.070999145507812), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(0.7439999580383301), FLOAT(0.0), FLOAT(-31.034996032714844), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(-0.9859998226165771), FLOAT(-0.0), FLOAT(-32.45098876953125), FLOAT(0.0)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(2.114999771118164), FLOAT(0.0), FLOAT(-16.287994384765625), FLOAT(210.0)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(17), FLOAT(15.0), FLOAT(15.0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(18), FLOAT(0.0), FLOAT(20.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(18), '#E_4#M_2#B[3]'])
    Command("Cmd_text_06", [INT(17), '<#E[E]#M_2#B[3]>', 'O quê?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B[3]>', 'Tá me dizendo que a gente tem que lutar SEM', INT(10), 'shards?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.26499998569488525), FLOAT(1.3129997253417969), FLOAT(-17.070999145507812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.2059999704360962), FLOAT(-171.2359619140625), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9119997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.34200000762939453), FLOAT(1.315000057220459), FLOAT(-17.093994140625), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.2059999704360962), FLOAT(-171.2359619140625), FLOAT(-1.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9119997024536133), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(80), INT(15)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.0)])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(0.7649998664855957), FLOAT(0.0), FLOAT(-16.157997131347656), FLOAT(200.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(1.5920000076293945), FLOAT(0.0), FLOAT(-15.329998016357422), FLOAT(192.1319580078125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.554999828338623), FLOAT(0.0), FLOAT(-15.784000396728516), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(0.8139998912811279), FLOAT(0.0), FLOAT(-15.182998657226562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-1.0729999542236328), FLOAT(0.0), FLOAT(-15.17300033569336), FLOAT(170.83795166015625)])
    CallFunction("chr_look_chr", [INT(17), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(121), INT(62992), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(62992), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(23)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_MOVE_TURN_RUN", [INT(62990), FLOAT(-2.5769996643066406), FLOAT(0.0), FLOAT(-25.46099853515625), FLOAT(17.4739990234375), FLOAT(170.0), FLOAT(2.0)])
    CallFunction("CHR_MOVE_TURN_RUN", [INT(62991), FLOAT(2.5759992599487305), FLOAT(0.0), FLOAT(-25.322998046875), FLOAT(345.669921875), FLOAT(170.0), FLOAT(2.0)])
    CallFunction("chr_move_to", [INT(62992), FLOAT(0.7439999580383301), FLOAT(0.0), FLOAT(-27.027999877929688), FLOAT(2.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62993), FLOAT(-0.9859998226165771), FLOAT(-0.0), FLOAT(-28.90899658203125), FLOAT(2.0), INT(1), INT(67108864)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvSingleFootSE_01', INT(41084), FLOAT(-10.0), FLOAT(0.5999999046325684), INT(5)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62992), FLOAT(0.25999999046325684), INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(62993), FLOAT(0.5799999237060547), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("terminate", [INT(65535), INT(245)])
    CallFunction("camera_lookat", [FLOAT(-0.08499997854232788), FLOAT(1.3269996643066406), FLOAT(-16.98699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.116999626159668), FLOAT(14.122997283935547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_4#B_0>', 'Ok, tudo bem. Shards podem estar bloqueados, mas ainda temos', INT(10), 'ZOC e quick arts, certo?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(24), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1#80w0[autoE0]]#M_A#B_0>', 'De fato. Agora, vamos depressa para o terminal!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_A#B_0>', 'Talvez eu não consiga dar suporte de shard, mas', INT(10), 'ainda estou aqui para cobrir vocês!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(0.7999999523162842), FLOAT(1.4589996337890625), FLOAT(-14.578998565673828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.6869993209838867), FLOAT(-172.65496826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7999999523162842), FLOAT(1.1729998588562012), FLOAT(-14.578998565673828), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(0.5999999046325684), FLOAT(0.0), FLOAT(-14.505996704101562), FLOAT(180.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(121), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(121), '<#E_8#M_6#B_0>', '<K>P-Por favor, me diga que vamos ficar bem...!'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28854
    set_current_function("EV_03B_06_00_END")
    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.199996948242188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_06_00_END

    CallFunction("set_global_work", [INT(199), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(-12.0), FLOAT(180.0)])
    CallFunction("camera_rotate", [FLOAT(8.199996948242188), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x288e7
    set_current_function("MonsterNotify")
    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0)],
    )

#Instructions MonsterNotify

    JumpWhenFalse("Loc_57", equal(LoadVar("PARAM_0"), INT(0)))
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_70"))
    CallFunction("global_work", [INT(199)])
    CallFunctionWithoutReturnAddr("set_global_work", [INT(199), add(LoadResult(0), INT(1))])

    Label("Loc_70")

    JUMP('Loc_58')

    Label("Loc_57")

    JumpWhenFalse("Loc_59", equal(LoadVar("PARAM_0"), INT(1)))
    JUMP('Loc_58')

    Label("Loc_59")

    JumpWhenFalse("Loc_58", equal(LoadVar("PARAM_0"), INT(2)))

    Label("Loc_58")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28962
    set_current_function("EV_03B_07_00")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(814), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3679999113082886), UNDEF(0x0), FLOAT(6.994998931884766), UNDEF(0x0), FLOAT(-582.972900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2019996643066406), UNDEF(0x0), FLOAT(6.840999603271484), UNDEF(0x0), FLOAT(-586.302001953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b05', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8997', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = ['m3300_door03', UNDEF(0x0), 'wait1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(1.0779995918273926), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-579.1689453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5219998359680176), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-577.58984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-580.81298828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1.175999641418457), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-579.8369140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-576.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.6769998073577881), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-578.326904296875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(1.0779995918273926), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.950927734375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5219998359680176), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.505859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-583.263916015625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1.175999641418457), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-583.10400390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.869873046875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.6769998073577881), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.510009765625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.040999993681907654), UNDEF(0x0), FLOAT(7.341999053955078), UNDEF(0x0), FLOAT(-583.072021484375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(8.218997955322266), UNDEF(0x0), FLOAT(-606.702880859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43301), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06499999761581421), UNDEF(0x0), FLOAT(7.418998718261719), UNDEF(0x0), FLOAT(-583.25390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0), FLOAT(-177.39996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7919998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2630000114440918), UNDEF(0x0), FLOAT(7.77400016784668), UNDEF(0x0), FLOAT(-583.7587890625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7200000286102295), UNDEF(0x0), FLOAT(-178.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.869999885559082), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5224), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(7.406999588012695), UNDEF(0x0), FLOAT(-605.456787109375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(8.395999908447266), UNDEF(0x0), FLOAT(-605.18798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.959999084472656), UNDEF(0x0), FLOAT(-173.47998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.366996765136719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.535999298095703), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7990000247955322), UNDEF(0x0), FLOAT(7.383998870849609), UNDEF(0x0), FLOAT(-582.805908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.680000305175781), UNDEF(0x0), FLOAT(-27.360000610351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.565000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.26399993896484375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.89892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "It's just like the one from the Blacklight District...", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E[#70s110[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Wonder if it's also a copy of the main terminal...", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.48500001430511475), UNDEF(0x0), FLOAT(7.257999420166016), UNDEF(0x0), FLOAT(-582.2568359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.479999542236328), UNDEF(0x0), FLOAT(11.84000015258789), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.500999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Hmm... My memories of back then are still pretty', UNDEF(0x0), INT(10), UNDEF(0x0), 'hazy...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[#70s110[autoE0]]#M_2#B_0>', UNDEF(0x0), "...You're talking about what happened back in March,", UNDEF(0x0), INT(10), UNDEF(0x0), 'right?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>Yes. But unlike that terminal, this appears to be the', UNDEF(0x0), INT(10), UNDEF(0x0), 'genuine article.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04399999976158142), UNDEF(0x0), FLOAT(7.6139984130859375), UNDEF(0x0), FLOAT(-583.372802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5199995040893555), UNDEF(0x0), FLOAT(-61.75999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'So, here we are in the private bunker of Gaspard', UNDEF(0x0), INT(10), UNDEF(0x0), 'Dillon—the president of Vegas Films who was', UNDEF(0x0), INT(10), UNDEF(0x0), 'murdered by Almata...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3#50w2[autoE2]]#M_2#B_0>', UNDEF(0x0), "Can't say it looks much like one now, though. And to", UNDEF(0x0), INT(10), UNDEF(0x0), "think it'd even have one of those devices...", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.09700000286102295), UNDEF(0x0), FLOAT(10.262996673583984), UNDEF(0x0), FLOAT(-606.742919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.39999771118164), UNDEF(0x0), FLOAT(-152.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.245999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0029999995604157448), UNDEF(0x0), FLOAT(10.378997802734375), UNDEF(0x0), FLOAT(-606.7529296875), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.839996337890625), UNDEF(0x0), FLOAT(-154.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.065000057220459), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.77197265625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), "<K>Ah! That's what he was carrying in that memory!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>But it's all see-through now... Almost like it's not", UNDEF(0x0), INT(10), UNDEF(0x0), 'even there.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3229999542236328), UNDEF(0x0), FLOAT(7.35099983215332), UNDEF(0x0), FLOAT(-581.914794921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.599998474121094), UNDEF(0x0), FLOAT(-59.43998718261719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5939998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L[#70s110[autoL0]]#G[2]#M[2]#B_0>', UNDEF(0x0), "('He'...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6789999008178711), UNDEF(0x0), FLOAT(7.220998764038086), UNDEF(0x0), FLOAT(-582.489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.55999755859375), UNDEF(0x0), FLOAT(-23.199996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0949997901916504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "A high-density shard copy. It's resonating with the", UNDEF(0x0), INT(10), UNDEF(0x0), 'main unit, which currently resides elsewhere.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "They're all connected. Everything, including this", UNDEF(0x0), INT(10), UNDEF(0x0), 'control console, is linked by some sort of spiritual', UNDEF(0x0), INT(10), UNDEF(0x0), 'pathway.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.018999993801116943), UNDEF(0x0), FLOAT(7.14900016784668), UNDEF(0x0), FLOAT(-605.5048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.23999786376953), UNDEF(0x0), FLOAT(-168.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.928999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.3869999647140503), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.64892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41433), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win00_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'EOS-2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36111), UNDEF(0x0), '<C1>Intruder identification complete. Swin Abel.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nadia Rayne.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36112), UNDEF(0x0), '<C1>Rufus Albarea, Kevin Graham, Marielle Aymé.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Incapable of identifying remaining individual.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5749998092651367), UNDEF(0x0), FLOAT(5.963998794555664), UNDEF(0x0), FLOAT(-584.52392578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(8.708000183105469), UNDEF(0x0), FLOAT(-608.40087890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.08100000023841858), UNDEF(0x0), FLOAT(6.774999618530273), UNDEF(0x0), FLOAT(-584.48779296875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win00_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), '<K>What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>It was able to do that all by itself, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2709999084472656), UNDEF(0x0), FLOAT(7.380998611450195), UNDEF(0x0), FLOAT(-582.828857421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.652999877929688), UNDEF(0x0), FLOAT(56.082000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7749996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Still not smart enough to figure out LP, though.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'Not bad, considering most believe me dead.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(7.144998550415039), UNDEF(0x0), FLOAT(-605.52099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.13299560546875), UNDEF(0x0), FLOAT(159.52197265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.679999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win01_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36113), UNDEF(0x0), '<C1>All deployed security automatons have been', UNDEF(0x0), INT(10), UNDEF(0x0), 'destroyed. Now designating all individuals within', UNDEF(0x0), INT(10), UNDEF(0x0), 'range as definitive enemy infiltrators.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36114), UNDEF(0x0), '<C1>Destroyed security automatons exceed that of', UNDEF(0x0), INT(10), UNDEF(0x0), 'anticipated number. Now designating individuals', UNDEF(0x0), INT(10), UNDEF(0x0), 'within range as aggressive enemy infiltrators.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(199), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36115), UNDEF(0x0), '<C1>Multiple security automatons destroyed.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36116), UNDEF(0x0), '<C1>While possible that this was done in self-defense, I', UNDEF(0x0), INT(10), UNDEF(0x0), 'am now designating all individuals within range as', UNDEF(0x0), INT(10), UNDEF(0x0), 'probable enemy infiltrators.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36117), UNDEF(0x0), '<C1>No aggressive action taken toward security', UNDEF(0x0), INT(10), UNDEF(0x0), 'automatons—', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36118), UNDEF(0x0), '<C1>Judging by your words and actions, however, I am', UNDEF(0x0), INT(10), UNDEF(0x0), 'now designating all individuals within range as', UNDEF(0x0), INT(10), UNDEF(0x0), 'potential enemy infiltrators.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win01_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(8.058998107910156), UNDEF(0x0), FLOAT(-604.559814453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.946998596191406), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.525997161865234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.715999603271484), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.3869999647140503), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.885009765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36119), UNDEF(0x0), '<C1>Initiating emergency response. Any attempts to', UNDEF(0x0), INT(10), UNDEF(0x0), 'approach will result in the activation of the', UNDEF(0x0), INT(10), UNDEF(0x0), "administrative holo's self-destruct mode.", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.318998336791992), UNDEF(0x0), FLOAT(-582.741943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.092998504638672), UNDEF(0x0), FLOAT(-61.959991455078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off4', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "That doesn't sound good...", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Even if it erases itself, the system will continue to', UNDEF(0x0), INT(10), UNDEF(0x0), 'function without it.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.18299996852874756), UNDEF(0x0), FLOAT(7.3470001220703125), UNDEF(0x0), FLOAT(-582.31494140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.18699836730957), UNDEF(0x0), FLOAT(-27.759994506835938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7879996299743652), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "It'd essentially be rendering itself a black box, though,", UNDEF(0x0), INT(10), UNDEF(0x0), "right? Meaning we wouldn't be able to get anything", UNDEF(0x0), INT(10), UNDEF(0x0), 'out of it.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[9#50w8[autoE8]]#M_2#B_0>', UNDEF(0x0), 'N-Not really sure I follow, but that sounds kinda', UNDEF(0x0), INT(10), UNDEF(0x0), 'sad...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20999997854232788), UNDEF(0x0), FLOAT(7.627998352050781), UNDEF(0x0), FLOAT(-583.619873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1069998741149902), UNDEF(0x0), FLOAT(-177.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1359996795654297), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>You got some secrets you're trying to hide?", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36120), UNDEF(0x0), '<C1>Maintaining silence. I repeat: any attempts to', UNDEF(0x0), INT(10), UNDEF(0x0), 'approach will result in the activation of my', UNDEF(0x0), INT(10), UNDEF(0x0), 'self-destruct mode.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(7.615999221801758), UNDEF(0x0), FLOAT(-583.392822265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.38700008392334), UNDEF(0x0), FLOAT(-68.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9199998378753662), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off4', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'Okay, okay, fine. Just quit it with the self-destruct', UNDEF(0x0), INT(10), UNDEF(0x0), 'talk already.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.19900000095367432), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-580.801025390625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(11016), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.7659997940063477), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.434814453125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(1.0859999656677246), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.9169921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.48899996280670166), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-581.2080078125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1.1039996147155762), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.096923828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.600830078125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(11017), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2279999852180481), UNDEF(0x0), FLOAT(7.354000091552734), UNDEF(0x0), FLOAT(-581.85888671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.652999877929688), UNDEF(0x0), FLOAT(63.43998718261719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2609996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(261.6510009765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(6.646999359130859), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(81.60198974609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '(Are we really going to have to leave empty-handed?)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[98[autoE8]]#M_2#B_0>', UNDEF(0x0), "(Honestly, I'd feel kinda bad about extracting info", UNDEF(0x0), INT(10), UNDEF(0x0), 'from its memory after it erases itself...)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>(And if the data is shard-encrypted, it could take', UNDEF(0x0), INT(10), UNDEF(0x0), 'years to parse.)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2879999876022339), UNDEF(0x0), FLOAT(7.590999603271484), UNDEF(0x0), FLOAT(-582.343994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.132999420166016), UNDEF(0x0), FLOAT(-81.07998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4039998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '(Hmm... Heard there was a trick to getting around', UNDEF(0x0), INT(10), UNDEF(0x0), 'the one in Basel...)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '(I see...)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.7319998741149902), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-583.551025390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5889999866485596), UNDEF(0x0), FLOAT(7.591999053955078), UNDEF(0x0), FLOAT(-583.551025390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.692996978759766), UNDEF(0x0), FLOAT(20.839996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3680000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(227.68597412109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Rufus?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Hey, what're you—", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8420000076293945), UNDEF(0x0), FLOAT(7.675998687744141), UNDEF(0x0), FLOAT(-583.746826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9010000228881836), UNDEF(0x0), FLOAT(7.677999496459961), UNDEF(0x0), FLOAT(-582.891845703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7739999294281006), UNDEF(0x0), FLOAT(7.666999816894531), UNDEF(0x0), FLOAT(-583.739990234375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.6589999198913574), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-583.538818359375), UNDEF(0x0), FLOAT(164.94097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>EOS-2, was it? Allow me to thank you for your', UNDEF(0x0), INT(10), UNDEF(0x0), 'patience thus far.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>You were right to identify us as infiltrators. However,', UNDEF(0x0), INT(10), UNDEF(0x0), "there's just one thing I'd like to correct.", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5619997978210449), UNDEF(0x0), FLOAT(7.629999160766602), UNDEF(0x0), FLOAT(-583.614013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.21299999952316284), UNDEF(0x0), FLOAT(3.671999931335449), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8489999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1#100w0[autoE0]]#M_0#B_0>', UNDEF(0x0), "We are not your enemy. In fact, we've come here", UNDEF(0x0), INT(10), UNDEF(0x0), 'with only the best of intentions.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.12899994850158691), UNDEF(0x0), FLOAT(7.159999847412109), UNDEF(0x0), FLOAT(-605.410888671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.012998580932617), UNDEF(0x0), FLOAT(154.99200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.988999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(7.159999847412109), UNDEF(0x0), FLOAT(-605.474853515625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36121), UNDEF(0x0), '<C1>Based on my analyses, your conduct is befitting of', UNDEF(0x0), INT(10), UNDEF(0x0), "those typically designated as 'enemy infiltrators.'", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36122), UNDEF(0x0), "<C1>Unless you are capable of proving your 'intentions,'", UNDEF(0x0), INT(10), UNDEF(0x0), 'which are notoriously difficult to quantify, I will', UNDEF(0x0), INT(10), UNDEF(0x0), 'remain steadfast in my determination.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6069998741149902), UNDEF(0x0), FLOAT(7.536998748779297), UNDEF(0x0), FLOAT(-583.555908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.666999816894531), UNDEF(0x0), FLOAT(20.591995239257812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.679999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8899998664855957), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'Allow me to speak plainly, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'At present, the individual who designed both you and', UNDEF(0x0), INT(10), UNDEF(0x0), "the system you're a part of is in danger.", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(7.161998748779297), UNDEF(0x0), FLOAT(-605.391845703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.092998504638672), UNDEF(0x0), FLOAT(143.511962890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9629998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36123), UNDEF(0x0), '<C1>...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36124), UNDEF(0x0), '<C1>Please continue.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6380000114440918), UNDEF(0x0), FLOAT(7.629999160766602), UNDEF(0x0), FLOAT(-583.58984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.132999420166016), UNDEF(0x0), FLOAT(25.751998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9189999103546143), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.012996673583984), UNDEF(0x0), FLOAT(17.751998901367188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'I very much doubt I need to clarify, but I am referring', UNDEF(0x0), INT(10), UNDEF(0x0), "to one of Professor Epstein's three disciples—", UNDEF(0x0), INT(10), UNDEF(0x0), 'Professor Latoya Hamilton.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "As far as we can gather, she's using that white device", UNDEF(0x0), INT(10), UNDEF(0x0), 'of hers to produce various phenomena across', UNDEF(0x0), INT(10), UNDEF(0x0), 'Zemuria.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6419999599456787), UNDEF(0x0), FLOAT(7.637998580932617), UNDEF(0x0), FLOAT(-583.583984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.066997528076172), UNDEF(0x0), FLOAT(-19.487998962402344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9429998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0429997444152832), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'And, as a result, she is currently being pursued by one', UNDEF(0x0), INT(10), UNDEF(0x0), 'organization in particular. Although they appear to be', UNDEF(0x0), INT(10), UNDEF(0x0), 'unaware of her location at present.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[110[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2109999656677246), UNDEF(0x0), FLOAT(7.318998336791992), UNDEF(0x0), FLOAT(-581.57080078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6579999923706055), UNDEF(0x0), FLOAT(7.62299919128418), UNDEF(0x0), FLOAT(-583.15087890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3479999303817749), UNDEF(0x0), FLOAT(7.392999649047852), UNDEF(0x0), FLOAT(-581.454833984375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>The individuals behind me owe much to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'professor. And being their leader, that means I have a', UNDEF(0x0), INT(10), UNDEF(0x0), 'debt of gratitude to her as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.052000001072883606), UNDEF(0x0), FLOAT(7.540998458862305), UNDEF(0x0), FLOAT(-582.576904296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.812999725341797), UNDEF(0x0), FLOAT(22.113998413085938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8279995918273926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9779996871948242), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[110[autoE0]]#M_0#B_0>', UNDEF(0x0), 'And this man here is one of the Dominions of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Gralsritter, an organization that greatly appreciates', UNDEF(0x0), INT(10), UNDEF(0x0), "the professor's contributions to humanity.", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6649999618530273), UNDEF(0x0), FLOAT(7.621999740600586), UNDEF(0x0), FLOAT(-583.548828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.98699951171875), UNDEF(0x0), FLOAT(-32.96598815917969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0479998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.178999900817871), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'To one such as I who has removed themselves from', UNDEF(0x0), INT(10), UNDEF(0x0), 'the center stage out of shame for their own ignorance,', UNDEF(0x0), INT(10), UNDEF(0x0), 'she is a truly dazzling human being.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'If her life is in danger, we would like to come to', UNDEF(0x0), INT(10), UNDEF(0x0), 'her aid.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3880000114440918), UNDEF(0x0), FLOAT(7.455999374389648), UNDEF(0x0), FLOAT(-583.447998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7619998455047607), UNDEF(0x0), FLOAT(7.768999099731445), UNDEF(0x0), FLOAT(-579.97900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5219998359680176), UNDEF(0x0), FLOAT(7.620998382568359), UNDEF(0x0), FLOAT(-583.4599609375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(7.167999267578125), UNDEF(0x0), FLOAT(-605.450927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.933998107910156), UNDEF(0x0), FLOAT(-166.2979736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.295999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(-16.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36125), UNDEF(0x0), "<C1>Professor Hamilton's current whereabouts remain", UNDEF(0x0), INT(10), UNDEF(0x0), 'unknown to me. However, I have been able to verify', UNDEF(0x0), INT(10), UNDEF(0x0), 'your claim that she is being pursued in secret.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36126), UNDEF(0x0), '<C1>The evidence you have provided regarding the', UNDEF(0x0), INT(10), UNDEF(0x0), "approaching danger to the system's administrator is", UNDEF(0x0), INT(10), UNDEF(0x0), 'sufficient.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6289999485015869), UNDEF(0x0), FLOAT(7.410999298095703), UNDEF(0x0), FLOAT(-581.552978515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.133998870849609), UNDEF(0x0), FLOAT(-35.89799499511719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.751999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(186.71099853515625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(180.5849609375), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), '(Whoa... He did it.)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "(Th-The professor's being 'pursued in secret'...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(7.563999176025391), UNDEF(0x0), FLOAT(-582.593994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.773998260498047), UNDEF(0x0), FLOAT(-6.977998733520508), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3329997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '(My bets are on the CID. This leader of yours is', UNDEF(0x0), INT(10), UNDEF(0x0), "really somethin' else, by the way...)", UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[998[autoE8]]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "(Honestly, I'm just impressed he could say all that", UNDEF(0x0), INT(10), UNDEF(0x0), 'with a straight face.)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "(Well, it's not like he really lied or anything.)", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(7.170000076293945), UNDEF(0x0), FLOAT(-605.428955078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.65399932861328), UNDEF(0x0), FLOAT(-152.0579833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.721999168395996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36127), UNDEF(0x0), '<C1>However, I am having difficulty confirming your true', UNDEF(0x0), INT(10), UNDEF(0x0), 'intentions here. I am also uncertain of your capability', UNDEF(0x0), INT(10), UNDEF(0x0), 'of handling such a situation.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(-605.44482421875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36128), UNDEF(0x0), '<C1>As such, I would like to issue a task. Only upon its', UNDEF(0x0), INT(10), UNDEF(0x0), 'completion will I reach a conclusion regarding your', UNDEF(0x0), INT(10), UNDEF(0x0), 'degree of skill.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(7.189998626708984), UNDEF(0x0), FLOAT(-605.44287109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.53399658203125), UNDEF(0x0), FLOAT(179.4219970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.741999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win02_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.125), UNDEF(0x0), FLOAT(7.578998565673828), UNDEF(0x0), FLOAT(-582.598876953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.854000091552734), UNDEF(0x0), FLOAT(38.06199645996094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1779999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(34290), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), 'Wha—?! It wants us to hack into something?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'That some kind of program...?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We've worked with something like it before. It's", UNDEF(0x0), INT(10), UNDEF(0x0), 'really just a hacking visualizer.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(7.143999099731445), UNDEF(0x0), FLOAT(-605.48193359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.573997497558594), UNDEF(0x0), FLOAT(170.3819580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.746999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2129993438720703), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36129), UNDEF(0x0), '<C1>In order to proceed, you will be required to complete', UNDEF(0x0), INT(10), UNDEF(0x0), 'the specified simulation.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36130), UNDEF(0x0), '<C1>I have authorized you to connect to the Aurōra.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Please complete the simulation within thirty minutes.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2239999771118164), UNDEF(0x0), FLOAT(7.566999435424805), UNDEF(0x0), FLOAT(-583.989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2669992446899414), UNDEF(0x0), FLOAT(179.333984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2819995880126953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.369999885559082), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.047999992966651917), UNDEF(0x0), FLOAT(7.528999328613281), UNDEF(0x0), FLOAT(-582.991943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.506999969482422), UNDEF(0x0), FLOAT(36.33399963378906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7979998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Still wary of us, I see. How unfortunate.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[9#100w0[autoE0]]#M_A#B_0>', UNDEF(0x0), "Well, it's better than nothing. All right, Lapis—now's", UNDEF(0x0), INT(10), UNDEF(0x0), 'your time to shine.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6840000152587891), UNDEF(0x0), FLOAT(7.208000183105469), UNDEF(0x0), FLOAT(-581.36279296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.106998443603516), UNDEF(0x0), FLOAT(8.733997344970703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1489996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-582.600830078125), UNDEF(0x0), FLOAT(322.1759033203125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.7319998741149902), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-583.551025390625), UNDEF(0x0), FLOAT(358.0159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[110[autoE0]]#M_0#B_0>', UNDEF(0x0), "I'm on the case! But...I AM getting kinda hungry...", UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02699999511241913), UNDEF(0x0), FLOAT(7.456998825073242), UNDEF(0x0), FLOAT(-582.44384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.73299789428711), UNDEF(0x0), FLOAT(134.573974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3189992904663086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "No worries, I've still got a bit of pistachio pie on me!", UNDEF(0x0), INT(10), UNDEF(0x0), "And if you handle this, there'll be more where that", UNDEF(0x0), INT(10), UNDEF(0x0), 'came from!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), '<KR>Finally got her figured out, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_07_00

    CallFunction("EVENT_BEGIN", [INT(814)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3679999113082886), FLOAT(6.994998931884766), FLOAT(-582.972900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.2019996643066406), FLOAT(6.840999603271484), FLOAT(-586.302001953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b05'])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8997', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("OBJ_DOOR_ANI", ['m3300_door03', 'wait1', INT(0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(1.0779995918273926), FLOAT(6.0), FLOAT(-579.1689453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(0.5219998359680176), FLOAT(6.0), FLOAT(-577.58984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-0.0), FLOAT(6.0), FLOAT(-580.81298828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-1.175999641418457), FLOAT(6.0), FLOAT(-579.8369140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-0.12599998712539673), FLOAT(6.0), FLOAT(-576.0), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.6769998073577881), FLOAT(6.0), FLOAT(-578.326904296875), FLOAT(180.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(17), FLOAT(1.0779995918273926), FLOAT(6.0), FLOAT(-582.950927734375), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(0.5219998359680176), FLOAT(6.0), FLOAT(-582.505859375), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-0.0), FLOAT(6.0), FLOAT(-583.263916015625), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-1.175999641418457), FLOAT(6.0), FLOAT(-583.10400390625), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(121), FLOAT(-0.12599998712539673), FLOAT(6.0), FLOAT(-581.869873046875), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-0.6769998073577881), FLOAT(6.0), FLOAT(-582.510009765625), FLOAT(4.0), INT(2), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_71"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_72"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_72")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_73"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_73")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_74"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_74")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_75"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(121), LoadResult(0)])

    Label("Loc_75")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_76"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_76")

    CallFunction("camera_lookat", [FLOAT(0.040999993681907654), FLOAT(7.341999053955078), FLOAT(-583.072021484375), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(0.006999999284744263), FLOAT(8.218997955322266), FLOAT(-606.702880859375), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43301)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.06499999761581421), FLOAT(7.418998718261719), FLOAT(-583.25390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.799999713897705), FLOAT(-177.39996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7919998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.2630000114440918), FLOAT(7.77400016784668), FLOAT(-583.7587890625), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7200000286102295), FLOAT(-178.8399658203125), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.869999885559082), INT(3), INT(3), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5224), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(0.009999997913837433), FLOAT(7.406999588012695), FLOAT(-605.456787109375), FLOAT(1.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.0029999995604157448), FLOAT(8.395999908447266), FLOAT(-605.18798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.959999084472656), FLOAT(-173.47998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.366996765136719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.535999298095703), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(1.3999996185302734)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(0.7990000247955322), FLOAT(7.383998870849609), FLOAT(-582.805908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.680000305175781), FLOAT(-27.360000610351562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.565000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-0.26399993896484375), FLOAT(6.0), FLOAT(-581.89892578125), FLOAT(180.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0>', 'É exatamente igual ao do Distrito Blacklight...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(121), '#E[#70s110[autoE0]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(121), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(17), '<#E_0#M_2#B_0>', 'Será que também é uma cópia do terminal principal...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.48500001430511475), FLOAT(7.257999420166016), FLOAT(-582.2568359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.479999542236328), FLOAT(11.84000015258789), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.500999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_ERASE", [INT(24)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianF'])
    Command("Cmd_text_06", [INT(173), '<#E[9]#M_2#B_0>', 'Hmm... Minhas memórias daquela época ainda estão', INT(10), 'bem confusas...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(121), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(121), '<#E[#70s110[autoE0]]#M_2#B_0>', '...Você tá falando do que aconteceu lá em março,', INT(10), 'né?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', '<KR>Sim. Mas, diferente daquele terminal, este parece', INT(10), 'ser o artigo genuíno.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.04399999976158142), FLOAT(7.6139984130859375), FLOAT(-583.372802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.5199995040893555), FLOAT(-61.75999450683594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(24)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', 'Então, aqui estamos no bunker privado de Gaspard', INT(10), 'Dillon—o presidente da Vegas Films que foi', INT(10), 'assassinado pela Almata...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(23), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E[3#50w2[autoE2]]#M_2#B_0>', 'Mas não parece muito com um agora. E pensar', INT(10), 'que teria até um daqueles dispositivos...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.09700000286102295), FLOAT(10.262996673583984), FLOAT(-606.742919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.39999771118164), FLOAT(-152.5999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.245999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0029999995604157448), FLOAT(10.378997802734375), FLOAT(-606.7529296875), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.839996337890625), FLOAT(-154.5999755859375), FLOAT(-0.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.065000057220459), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(17), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.77197265625), FLOAT(0.5)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvSianEnd'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianFEnd'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(17), '<#L_7#G[1]#M_2#B_0>', '<K>Ah! Era isso que ele estava carregando naquela memória!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', '<K>Mas tá tudo transparente agora... Quase como se nem', INT(10), 'estivesse lá.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.3229999542236328), FLOAT(7.35099983215332), FLOAT(-581.914794921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.599998474121094), FLOAT(-59.43998718261719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5939998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(121), INT(17), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(121), '<#L[#70s110[autoL0]]#G[2]#M[2]#B_0>', "('Ele'...?)"])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.6789999008178711), FLOAT(7.220998764038086), FLOAT(-582.489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.55999755859375), FLOAT(-23.199996948242188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0949997901916504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0>', 'Uma cópia de shard de alta densidade. Está ressoando', INT(10), 'com a unidade principal, que reside em outro lugar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', 'Eles estão todos conectados. Tudo, incluindo este', INT(10), 'console de controle, está ligado por algum tipo de', INT(10), 'caminho espiritual.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.018999993801116943), FLOAT(7.14900016784668), FLOAT(-605.5048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.23999786376953), FLOAT(-168.3599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.928999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-0.3869999647140503), FLOAT(6.0), FLOAT(-581.64892578125), FLOAT(180.0)])
    CallFunction("sound_play_se", [INT(41433), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off3', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00c', INT(0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win00_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00d', INT(0)])
    CallFunction("chr_set_display_name", [INT(40601), 'EOS-2'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36111), '<C1>Identificação de intrusos completa. Swin Abel.', INT(10), 'Nadia Rayne.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36112), '<C1>Rufus Albarea, Kevin Graham, Marielle Aymé.', INT(10), 'Incapaz de identificar o indivíduo restante.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5749998092651367), FLOAT(5.963998794555664), FLOAT(-584.52392578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.4059996604919434), FLOAT(8.708000183105469), FLOAT(-608.40087890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.08100000023841858), FLOAT(6.774999618530273), FLOAT(-584.48779296875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win00_off', FLOAT(0.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKKURI", [INT(121), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(121), '<#L_7#G[4]#M_2#B_0>', '<K>O quê?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', '<K>Conseguiu fazer tudo isso sozinho, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.2709999084472656), FLOAT(7.380998611450195), FLOAT(-582.828857421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.652999877929688), FLOAT(56.082000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7749996185302734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', 'Mas ainda não é esperto o bastante pra sacar a LP.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvYareyare'])
    Command("Cmd_text_06", [INT(24), '<#E[9]#M_0#B_0>', 'Nada mal, considerando que a maioria acha que morri.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.009999997913837433), FLOAT(7.144998550415039), FLOAT(-605.52099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.13299560546875), FLOAT(159.52197265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.679999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win01_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00d', INT(0)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("global_work", [INT(199)])
    JumpWhenFalse("Loc_60", greateroreq(LoadResult(0), INT(43)))
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36113), '<C1>Todos os autômatos de segurança implantados foram', INT(10), 'destruídos. Designando agora todos os indivíduos no', INT(10), 'perímetro como infiltradores inimigos definitivos.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_61')

    Label("Loc_60")

    CallFunction("global_work", [INT(199)])
    JumpWhenFalse("Loc_62", greateroreq(LoadResult(0), INT(20)))
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36114), '<C1>Autômatos de segurança destruídos excedem o', INT(10), 'número antecipado. Designando indivíduos no', INT(10), 'perímetro como infiltradores inimigos agressivos.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_61')

    Label("Loc_62")

    CallFunction("global_work", [INT(199)])
    JumpWhenFalse("Loc_63", greaterthan(LoadResult(0), INT(0)))
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36115), '<C1>Múltiplos autômatos de segurança destruídos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36116), '<C1>Embora seja possível que tenha sido autodefesa, estou', INT(10), 'designando todos os indivíduos no perímetro como', INT(10), 'prováveis infiltradores inimigos.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_61')

    Label("Loc_63")

    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36117), '<C1>Nenhuma ação agressiva tomada contra os', INT(10), 'autômatos de segurança—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36118), '<C1>Julgando por suas palavras e ações, no entanto, estou', INT(10), 'designando todos os indivíduos no perímetro como', INT(10), 'potenciais infiltradores inimigos.'])
    CallFunction("wait_prompt", [])

    Label("Loc_61")

    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win01_off', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00d', INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00c', INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(0.0059999991208314896), FLOAT(8.058998107910156), FLOAT(-604.559814453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.946998596191406), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.525997161865234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.715999603271484), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-0.3869999647140503), FLOAT(6.0), FLOAT(-581.885009765625), FLOAT(180.0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36119), '<C1>Iniciando resposta de emergência. Qualquer tentativa', INT(10), 'de aproximação resultará na ativação do modo de', INT(10), 'autodestruição do holograma administrativo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.15099996328353882), FLOAT(7.318998336791992), FLOAT(-582.741943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.092998504638672), FLOAT(-61.959991455078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off4', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(17), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvOdorokiEnd'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("EMO_BIKHATE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', 'Isso não parece nada bom...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', 'Mesmo que ele se apague, o sistema continuará a', INT(10), 'funcionar sem ele.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.18299996852874756), FLOAT(7.3470001220703125), FLOAT(-582.31494140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.18699836730957), FLOAT(-27.759994506835938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7879996299743652), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0>', 'Mas ele se tornaria essencialmente uma caixa preta,', INT(10), 'né? O que significa que não conseguiríamos tirar', INT(10), 'nada dele.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(121), '<#E[9#50w8[autoE8]]#M_2#B_0>', 'N-Não entendi muito bem, mas isso parece meio', INT(10), 'triste...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.20999997854232788), FLOAT(7.627998352050781), FLOAT(-583.619873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.1069998741149902), FLOAT(-177.5999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1359996795654297), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(10.0)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', '<K>Você tem alguns segredos que está tentando esconder?'])
    CallFunction("wait_prompt", [])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36120), '<C1>Mantendo silêncio. Repito: qualquer tentativa de', INT(10), 'aproximação resultará na ativação do meu modo de', INT(10), 'autodestruição.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.013999998569488525), FLOAT(7.615999221801758), FLOAT(-583.392822265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.38700008392334), FLOAT(-68.3599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9199998378753662), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off4', FLOAT(0.0), INT(0), INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiFEnd'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianEnd'])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvHuanEnd'])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_2#B_0>', 'Tá bom, tá bom. Só para com esse papo de', INT(10), 'autodestruição logo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_move_to", [INT(121), FLOAT(-0.19900000095367432), FLOAT(6.0), FLOAT(-580.801025390625), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(11016), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-0.7659997940063477), FLOAT(6.0), FLOAT(-581.434814453125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(17), FLOAT(1.0859999656677246), FLOAT(6.0), FLOAT(-581.9169921875), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(18), FLOAT(0.48899996280670166), FLOAT(6.0), FLOAT(-581.2080078125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-1.1039996147155762), FLOAT(6.0), FLOAT(-582.096923828125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(23), FLOAT(0.019999995827674866), FLOAT(6.0), FLOAT(-582.600830078125), multiply(FLOAT(1.0), FLOAT(0.8999998569488525)), INT(5), INT(64)])
    CallFunction("sound_play_se", [INT(11017), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(23)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(0.2279999852180481), FLOAT(7.354000091552734), FLOAT(-581.85888671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.652999877929688), FLOAT(63.43998718261719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2609996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(17), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(17), FLOAT(261.6510009765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(6.646999359130859), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(81.60198974609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E[9]#M_2#B_0>', '(Vamos ter mesmo que sair de mãos abanando?)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(17), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E[98[autoE8]]#M_2#B_0>', '(Sinceramente, eu me sentiria mal extraindo info', INT(10), 'da memória dele depois que ele se apagasse...)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', '<KR>(E se os dados forem criptografados por shard, pode', INT(10), 'levar anos para decifrar.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.2879999876022339), FLOAT(7.590999603271484), FLOAT(-582.343994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.132999420166016), FLOAT(-81.07998657226562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4039998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_2#B_0>', '(Hmm... Ouvi dizer que tinha um truque pra contornar', INT(10), 'o de Basel...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', '(Entendo...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-0.7319998741149902), FLOAT(6.0), FLOAT(-583.551025390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(23), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(24), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(121), INT(24), FLOAT(0.5)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_wait_move", [INT(24)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.5889999866485596), FLOAT(7.591999053955078), FLOAT(-583.551025390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.692996978759766), FLOAT(20.839996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3680000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(227.68597412109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_face", [INT(23), '#L_0#G[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#L_0#G[7]#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', 'Rufus?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', 'Ei, o que você tá—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8420000076293945), FLOAT(7.675998687744141), FLOAT(-583.746826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.9010000228881836), FLOAT(7.677999496459961), FLOAT(-582.891845703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7739999294281006), FLOAT(7.666999816894531), FLOAT(-583.739990234375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(10.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.6589999198913574), FLOAT(6.0), FLOAT(-583.538818359375), FLOAT(164.94097900390625)])
    CallFunction("chr_reset_dynamic_bone", [INT(24), INT(10), INT(1)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<KR>EOS-2, certo? Permita-me agradecer por sua', INT(10), 'paciência até agora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', '<KR>Você estava certo em nos identificar como', INT(10), 'infiltradores. Porém, há apenas uma coisa que eu', INT(10), 'gostaria de corrigir.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5619997978210449), FLOAT(7.629999160766602), FLOAT(-583.614013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.21299999952316284), FLOAT(3.671999931335449), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8489999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1#100w0[autoE0]]#M_0#B_0>', 'Não somos seus inimigos. Na verdade, viemos aqui', INT(10), 'apenas com as melhores intenções.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(121), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.12899994850158691), FLOAT(7.159999847412109), FLOAT(-605.410888671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.012998580932617), FLOAT(154.99200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.988999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.006999999284744263), FLOAT(7.159999847412109), FLOAT(-605.474853515625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36121), '<C1>Com base em minhas análises, sua conduta condiz', INT(10), 'com aqueles tipicamente designados como', INT(10), "'infiltradores inimigos.'"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36122), "<C1>A menos que seja capaz de provar suas 'intenções',", INT(10), 'que são notoriamente difíceis de quantificar, eu', INT(10), 'manterei minha determinação.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.6069998741149902), FLOAT(7.536998748779297), FLOAT(-583.555908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.666999816894531), FLOAT(20.591995239257812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.679999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8899998664855957), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', 'Permita-me falar francamente, então.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', 'No momento, o indivíduo que projetou tanto você', INT(10), 'quanto o sistema do qual faz parte está em perigo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("EMO_WBIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_WBIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_WBIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.003999998793005943), FLOAT(7.161998748779297), FLOAT(-605.391845703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.092998504638672), FLOAT(143.511962890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9629998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00c', INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36123), '<C1>...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36124), '<C1>Por favor, continue.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.6380000114440918), FLOAT(7.629999160766602), FLOAT(-583.58984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.132999420166016), FLOAT(25.751998901367188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9189999103546143), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.012996673583984), FLOAT(17.751998901367188), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', 'Duvido muito que precise esclarecer, mas refiro-me', INT(10), 'a uma das três discípulas do Professor Epstein—', INT(10), 'a Professora Latoya Hamilton.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_2#B_0>', 'Pelo que pudemos apurar, ela está usando aquele', INT(10), 'dispositivo branco dela para produzir vários', INT(10), 'fenômenos por toda Zemuria.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.6419999599456787), FLOAT(7.637998580932617), FLOAT(-583.583984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.066997528076172), FLOAT(-19.487998962402344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9429998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0429997444152832), INT(10), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', 'E, como resultado, ela está sendo perseguida por uma', INT(10), 'organização em particular. Embora pareçam', INT(10), 'desconhecer a localização dela no momento.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E[110[autoE0]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(24), INT(121), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.2109999656677246), FLOAT(7.318998336791992), FLOAT(-581.57080078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.6579999923706055), FLOAT(7.62299919128418), FLOAT(-583.15087890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3479999303817749), FLOAT(7.392999649047852), FLOAT(-581.454833984375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', '<KR>Os indivíduos atrás de mim devem muito à', INT(10), 'professora. E sendo o líder deles, isso significa que', INT(10), 'tenho uma dívida de gratidão com ela também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.052000001072883606), FLOAT(7.540998458862305), FLOAT(-582.576904296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.812999725341797), FLOAT(22.113998413085938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8279995918273926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9779996871948242), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E[110[autoE0]]#M_0#B_0>', 'E este homem aqui é um dos Dominions da Gralsritter,', INT(10), 'uma organização que aprecia muito as', INT(10), 'contribuições da professora para a humanidade.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(24), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.6649999618530273), FLOAT(7.621999740600586), FLOAT(-583.548828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.98699951171875), FLOAT(-32.96598815917969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0479998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.178999900817871), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', 'Para alguém como eu, que saiu de cena por vergonha', INT(10), 'de sua própria ignorância, ela é um ser humano', INT(10), 'verdadeiramente deslumbrante.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Se a vida dela está em perigo, gostaríamos de ir', INT(10), 'em seu auxílio.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3880000114440918), FLOAT(7.455999374389648), FLOAT(-583.447998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.7619998455047607), FLOAT(7.768999099731445), FLOAT(-579.97900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.5219998359680176), FLOAT(7.620998382568359), FLOAT(-583.4599609375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.013999998569488525), FLOAT(7.167999267578125), FLOAT(-605.450927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.933998107910156), FLOAT(-166.2979736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.295999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(42036), FLOAT(-16.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off3', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_se", [INT(42036), FLOAT(0.19999998807907104)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36125), '<C1>O paradeiro atual da Professora Hamilton permanece', INT(10), 'desconhecido para mim. Porém, pude verificar sua', INT(10), 'afirmação de que ela está sendo perseguida em segredo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36126), '<C1>A evidência que você forneceu sobre o perigo', INT(10), 'iminente para o administrador do sistema é suficiente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.6289999485015869), FLOAT(7.410999298095703), FLOAT(-581.552978515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.133998870849609), FLOAT(-35.89799499511719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.751999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(186.71099853515625), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(180.5849609375), FLOAT(120.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(17), '<#L_0#G[2]#M_0#B_0>', '(Uau... Ele conseguiu.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(121), '<#E_8#M_2#B_0>', "(A-A professora está sendo 'perseguida em segredo'...?!)"])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.023999996483325958), FLOAT(7.563999176025391), FLOAT(-582.593994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.773998260498047), FLOAT(-6.977998733520508), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3329997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', '(Minha aposta é no CID. A propósito, esse líder', INT(10), 'de vocês é mesmo algo de outro mundo...)'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(23), '#E[998[autoE8]]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(24), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_A#B_0>', '(Na boa, só tô impressionado que ele conseguiu', INT(10), 'falar tudo isso com a cara séria.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_0#B_0>', '(Bem, não é como se ele tivesse realmente mentido.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.013999998569488525), FLOAT(7.170000076293945), FLOAT(-605.428955078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.65399932861328), FLOAT(-152.0579833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.721999168395996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36127), '<C1>No entanto, estou tendo dificuldade em confirmar', INT(10), 'suas verdadeiras intenções aqui. Também estou incerto', INT(10), 'quanto à sua capacidade de lidar com tal situação.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.008999999612569809), FLOAT(7.227998733520508), FLOAT(-605.44482421875), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36128), '<C1>Sendo assim, gostaria de emitir uma tarefa. Somente', INT(10), 'após sua conclusão chegarei a uma decisão sobre', INT(10), 'o seu grau de habilidade.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.0029999995604157448), FLOAT(7.189998626708984), FLOAT(-605.44287109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(32.53399658203125), FLOAT(179.4219970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.741999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win02_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_lookat", [FLOAT(0.125), FLOAT(7.578998565673828), FLOAT(-582.598876953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.854000091552734), FLOAT(38.06199645996094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1779999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("flag", [INT(34290)])
    JumpWhenFalse("Loc_64", LoadResult(0))
    Command("Cmd_text_06", [INT(23), '<#L_7#G[4]#M_2#B_0>', 'O quê—?! Ele quer que a gente hackeie alguma coisa?!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_65')

    Label("Loc_64")

    Command("Cmd_text_06", [INT(23), '<#E_8#M_2#B_0>', 'Isso é algum tipo de programa...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', 'Já trabalhamos com algo assim antes. É na real', INT(10), 'só um visualizador de hacking.'])
    CallFunction("wait_prompt", [])

    Label("Loc_65")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.0059999991208314896), FLOAT(7.143999099731445), FLOAT(-605.48193359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.573997497558594), FLOAT(170.3819580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.746999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.2129993438720703), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36129), '<C1>Para prosseguir, será necessário que vocês completem', INT(10), 'a simulação especificada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36130), '<C1>Autorizei vocês a se conectarem ao Aurōra.', INT(10), 'Por favor, completem a simulação em trinta minutos.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.2239999771118164), FLOAT(7.566999435424805), FLOAT(-583.989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2669992446899414), FLOAT(179.333984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2819995880126953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.369999885559082), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_8#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_TEN", [INT(121), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiEnd'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.047999992966651917), FLOAT(7.528999328613281), FLOAT(-582.991943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.506999969482422), FLOAT(36.33399963378906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7979998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', 'Ainda desconfiado de nós, vejo. Que pena.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(17), '<#E[9#100w0[autoE0]]#M_A#B_0>', 'Bom, é melhor que nada. Certo, Lapis—agora é', INT(10), 'sua hora de brilhar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.6840000152587891), FLOAT(7.208000183105469), FLOAT(-581.36279296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.106998443603516), FLOAT(8.733997344970703), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1489996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.019999995827674866), FLOAT(6.0), FLOAT(-582.600830078125), FLOAT(322.1759033203125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.7319998741149902), FLOAT(6.0), FLOAT(-583.551025390625), FLOAT(358.0159912109375)])
    CallFunction("chr_look_chr", [INT(173), INT(17), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(121), INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(121), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(173), '<#E[110[autoE0]]#M_0#B_0>', 'Deixa comigo! Mas... eu TÔ ficando com uma fominha...'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_face", [INT(173), '#E[9]#M_2#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.02699999511241913), FLOAT(7.456998825073242), FLOAT(-582.44384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.73299789428711), FLOAT(134.573974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3189992904663086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(23), '<#E[5]#M_0#B_0>', 'Sem problemas, ainda tenho um pouco de torta de', INT(10), 'pistache comigo! E se você der conta disso, vai ter', INT(10), 'muito mais de onde essa veio!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.25)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_0#B_0>', '<KR>Finalmente sacou como ela funciona, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f0c7
    set_current_function("EV_03B_07_00_END")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-578.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_07_00_END

    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(6.0), FLOAT(-578.0), FLOAT(180.0)])
    CallFunction("camera_rotate", [FLOAT(8.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f199
    set_current_function("EV_03B_08_00_HEIYUE_MOVE")
    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

#Instructions EV_03B_08_00_HEIYUE_MOVE

    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_curve_reset", [INT(65534)])
    CallFunction("chr_curve_add", [INT(65534), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4")])
    CallFunction("chr_curve_add", [INT(65534), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunction("chr_curve_to", [INT(65534), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_end_turn", [INT(65534), FLOAT(180.0), FLOAT(120.0), INT(3), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f291
    set_current_function("EV_03B_08_00_HEIYUE_CRAFT")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft02', UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(68), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(128), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

#Instructions EV_03B_08_00_HEIYUE_CRAFT

    Command("SetAnimation", [INT(65534), INT(2), 'AniEvCraft02'])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(28), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3003), LoadVar("PARAM_0"), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), LoadVar("PARAM_0"), INT(65534), INT(0), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(INT(3), INT(256))])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(68), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), LoadVar("PARAM_0"), FLOAT(0.0), FLOAT(0.1499999761581421), INT(0)])
    CallFunction("effect_stop", [INT(65535), LoadVar("PARAM_0"), INT(1), FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(3004), LoadVar("PARAM_0"), INT(128), FLOAT(0.6999998092651367), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), LoadVar("PARAM_0"), INT(65534), INT(0), FLOAT(1.299999713897705), FLOAT(0.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f477
    set_current_function("EV_03B_08_00")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(815), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0949999988079071), UNDEF(0x0), FLOAT(7.706998825073242), UNDEF(0x0), FLOAT(-604.575927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.639999389648438), UNDEF(0x0), FLOAT(-24.599998474121094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9759998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b06', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evvis00_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3chapter03b__10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'battle/npca0110_1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle/npca0110_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/ev3chapter03b__01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3chapter03b__02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'event/ev3chapter03b__03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), '', UNDEF(0x0), 'mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), '', UNDEF(0x0), 'mon0042', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), '', UNDEF(0x0), 'mon0042', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), '', UNDEF(0x0), 'mon0042', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8997', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0460', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[1,]#M[2,]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'clear', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.3309998512268066), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.761962890625), UNDEF(0x0), FLOAT(129.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.5869998931884766), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.6728515625), UNDEF(0x0), FLOAT(143.82196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6769998073577881), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.671875), UNDEF(0x0), FLOAT(223.552001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.5249998569488525), UNDEF(0x0), FLOAT(6.425998687744141), UNDEF(0x0), FLOAT(-604.081787109375), UNDEF(0x0), FLOAT(154.3509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(1.1549997329711914), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.958984375), UNDEF(0x0), FLOAT(250.5159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.548828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.297999382019043), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.708000183105469), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.5389997959136963), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.719999313354492), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7559998035430908), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(0.8539998531341553), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.3359999656677246), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-0.6009998321533203), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.432999610900879), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(1.555999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.1409997940063477), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-1.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.244999885559082), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-1.4389996528625488), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.8959999084472656), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-0.6299998760223389), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.2069997787475586), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-0.6169998645782471), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.068998336791992), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(0.8059999942779541), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.031000137329102), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-20.56499481201172), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-269.9779052734375), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(-20.420997619628906), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-273.6109619140625), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-27.83899688720703), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-271.114013671875), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-27.83599853515625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-272.6339111328125), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-30.79199981689453), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-270.44091796875), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-30.768997192382812), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-273.241943359375), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-22.34600067138672), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-271.885009765625), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-25.548995971679688), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-274.0999755859375), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(-25.587997436523438), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-269.6219482421875), UNDEF(0x0), FLOAT(90.02798461914062), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-0.022999994456768036), UNDEF(0x0), FLOAT(1.365999698638916), UNDEF(0x0), FLOAT(-5.0149993896484375), UNDEF(0x0), FLOAT(232.35400390625), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(124.69598388671875), UNDEF(0x0), FLOAT(-8.41299819946289), UNDEF(0x0), FLOAT(-123.73699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(10009), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), 'Obtained ', UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(40343), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Obtained <C2>2<C1> SP.</C>', UNDEF(0x0), INT(16), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0969996452331543), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43301), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[#50s0]#M[#50s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35623), UNDEF(0x0), 'Heehee! I did it!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35624), UNDEF(0x0), 'Well done.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11800000071525574), UNDEF(0x0), FLOAT(7.625999450683594), UNDEF(0x0), FLOAT(-604.536865234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.279998779296875), UNDEF(0x0), FLOAT(-52.399993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9479999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35625), UNDEF(0x0), "Can't say I really get what you did just there, but...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Hey, nice job!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35626), UNDEF(0x0), "I knew you could do it, LP! Mare's got nothin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'on you!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6380000114440918), UNDEF(0x0), FLOAT(7.842998504638672), UNDEF(0x0), FLOAT(-604.809814453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.719993591308594), UNDEF(0x0), FLOAT(56.03999328613281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6989998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35627), UNDEF(0x0), "You're a real lifesaver, Lapis. Now, then. EOS-2,", UNDEF(0x0), INT(10), UNDEF(0x0), 'was it?', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M[22[autoM2]]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(328), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.157999038696289), UNDEF(0x0), FLOAT(-605.4619140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.1199951171875), UNDEF(0x0), FLOAT(-154.75994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.996999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35628), UNDEF(0x0), "Think you're up for sharing now?", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'EOS-2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36131), UNDEF(0x0), '<C1>Affirmative. I will temporarily allow for inquiries', UNDEF(0x0), INT(10), UNDEF(0x0), 'while I am in administrator mode.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off4', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41452), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'admin_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06799998879432678), UNDEF(0x0), FLOAT(7.670999526977539), UNDEF(0x0), FLOAT(-604.81591796875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.119998931884766), UNDEF(0x0), FLOAT(32.519989013671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9019999504089355), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2179994583129883), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36132), UNDEF(0x0), '<C1>However, please be advised that there are a number of', UNDEF(0x0), INT(10), UNDEF(0x0), 'matters on which I have been prohibited from', UNDEF(0x0), INT(10), UNDEF(0x0), 'speaking.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6699998378753662), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.591796875), UNDEF(0x0), FLOAT(223.552001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(7.790998458862305), UNDEF(0x0), FLOAT(-604.639892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.879999160766602), UNDEF(0x0), FLOAT(-30.159996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.984999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.13099998235702515), UNDEF(0x0), FLOAT(7.789999008178711), UNDEF(0x0), FLOAT(-604.56591796875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35629), UNDEF(0x0), '...So the place where all the magic happened is', UNDEF(0x0), INT(10), UNDEF(0x0), 'somewhere out in the Sandsea, huh? This was just a', UNDEF(0x0), INT(10), UNDEF(0x0), 'backup facility.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35630), UNDEF(0x0), "And they've been using that device—the Alter", UNDEF(0x0), INT(10), UNDEF(0x0), 'Core—to produce sandstorms.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3119999170303345), UNDEF(0x0), FLOAT(9.67599868774414), UNDEF(0x0), FLOAT(-606.31201171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-35.36000061035156), UNDEF(0x0), FLOAT(-177.9599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7360000610351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.414997100830078), UNDEF(0x0), FLOAT(-606.782958984375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35631), UNDEF(0x0), 'Our theory about the construction taking place in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'desert was right on the mark, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35632), UNDEF(0x0), 'That will be where the main unit is.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9409999847412109), UNDEF(0x0), FLOAT(7.815999984741211), UNDEF(0x0), FLOAT(-604.679931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.19999885559082), UNDEF(0x0), FLOAT(-65.1199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35633), UNDEF(0x0), 'Which means it must be where the irrigation work', UNDEF(0x0), INT(10), UNDEF(0x0), 'took place...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35634), UNDEF(0x0), 'Got a feeling that might also be where the agave', UNDEF(0x0), INT(10), UNDEF(0x0), 'is grown.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35635), UNDEF(0x0), 'Yeah. Sounds right to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.056999996304512024), UNDEF(0x0), FLOAT(7.620998382568359), UNDEF(0x0), FLOAT(-604.555908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.759998321533203), UNDEF(0x0), FLOAT(23.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.871999979019165), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#L[110[autoL0]]#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35636), UNDEF(0x0), 'By the way, EOS-2.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35637), UNDEF(0x0), 'Has anyone ordered you to strengthen the sandstorm', UNDEF(0x0), INT(10), UNDEF(0x0), 'barrier in the past year?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07099997997283936), UNDEF(0x0), FLOAT(7.213998794555664), UNDEF(0x0), FLOAT(-605.458984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.519996643066406), UNDEF(0x0), FLOAT(-161.75994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.746999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.011999998241662979), UNDEF(0x0), FLOAT(7.215000152587891), UNDEF(0x0), FLOAT(-605.47900390625), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36133), UNDEF(0x0), '<C1>Affirmative. In October of 1208, Professor Hamilton', UNDEF(0x0), INT(10), UNDEF(0x0), 'tasked me with the responsibility of doing so within', UNDEF(0x0), INT(10), UNDEF(0x0), 'a specified timeframe.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36134), UNDEF(0x0), '<C1>Year 1209 of the Septian Calendar. The Great Con-', UNDEF(0x0), INT(10), UNDEF(0x0), 'junction, when the sun, the moon, and the Septian', UNDEF(0x0), INT(10), UNDEF(0x0), 'planets align with the Great Schedar Triangle.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36135), UNDEF(0x0), '<C1>As per her instructions, I was to strengthen the', UNDEF(0x0), INT(10), UNDEF(0x0), 'barrier fifty days prior to this event.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5339999198913574), UNDEF(0x0), FLOAT(7.692998886108398), UNDEF(0x0), FLOAT(-604.69189453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.759998321533203), UNDEF(0x0), FLOAT(-50.59999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.253999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.434999465942383), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35638), UNDEF(0x0), 'Really...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35639), UNDEF(0x0), 'Something happened over at the observatory in Basel,', UNDEF(0x0), INT(10), UNDEF(0x0), 'too...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8650000095367432), UNDEF(0x0), FLOAT(7.843999862670898), UNDEF(0x0), FLOAT(-604.85791015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.316999912261963), UNDEF(0x0), FLOAT(7.274999618530273), UNDEF(0x0), FLOAT(-605.803955078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8059999942779541), UNDEF(0x0), FLOAT(7.917999267578125), UNDEF(0x0), FLOAT(-604.73291015625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[9#150w9[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35640), UNDEF(0x0), 'Augh. What does any of this even mean?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5379998683929443), UNDEF(0x0), FLOAT(7.993000030517578), UNDEF(0x0), FLOAT(-604.64501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.175999641418457), UNDEF(0x0), FLOAT(7.946998596191406), UNDEF(0x0), FLOAT(-605.430908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5839998722076416), UNDEF(0x0), FLOAT(8.030998229980469), UNDEF(0x0), FLOAT(-604.60986328125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35641), UNDEF(0x0), 'EOS—er, howsabout I just call you Twoey? Twoey, I', UNDEF(0x0), INT(10), UNDEF(0x0), 'have a proposition to make.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[110[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35642), UNDEF(0x0), 'I believe the gentleman next to me gave you a pretty', UNDEF(0x0), INT(10), UNDEF(0x0), 'decent rundown of our situation.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6119999885559082), UNDEF(0x0), FLOAT(8.007999420166016), UNDEF(0x0), FLOAT(-604.69189453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.04800033569336), UNDEF(0x0), FLOAT(99.572998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7599999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35643), UNDEF(0x0), 'So, think you could consider bringing down that', UNDEF(0x0), INT(10), UNDEF(0x0), 'barrier of yours for a bit? Long enough for me to', UNDEF(0x0), INT(10), UNDEF(0x0), 'accomplish my mission?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.185999870300293), UNDEF(0x0), FLOAT(7.915998458862305), UNDEF(0x0), FLOAT(-604.788818359375), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L_0#G[4]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35644), UNDEF(0x0), '...?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8369998931884766), UNDEF(0x0), FLOAT(7.841999053955078), UNDEF(0x0), FLOAT(-604.700927734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.271999359130859), UNDEF(0x0), FLOAT(-72.06399536132812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.419999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35645), UNDEF(0x0), "(...So he's committed, then.)", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35646), UNDEF(0x0), '(Not sure I could ever go through with it, myself...)', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.25), UNDEF(0x0), FLOAT(7.196998596191406), UNDEF(0x0), FLOAT(-605.60888671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.809999942779541), UNDEF(0x0), FLOAT(7.538000106811523), UNDEF(0x0), FLOAT(-604.2529296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.14099997282028198), UNDEF(0x0), FLOAT(7.138999938964844), UNDEF(0x0), FLOAT(-605.68701171875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36136), UNDEF(0x0), '<C1>My apologies, but trusting you is not something I feel', UNDEF(0x0), INT(10), UNDEF(0x0), 'comfortable doing yet.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36137), UNDEF(0x0), '<C1>In absence of a direct order from Professor L.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hamilton or a clear and present threat to her,', UNDEF(0x0), INT(10), UNDEF(0x0), 'that request cannot—', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41610), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), INT(1), UNDEF(0x0), INT(41610), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'cau_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'cau_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5429999828338623), UNDEF(0x0), FLOAT(7.6399993896484375), UNDEF(0x0), FLOAT(-604.73779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.86199951171875), UNDEF(0x0), FLOAT(-60.83099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.344999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35647), UNDEF(0x0), "What's—?!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35648), UNDEF(0x0), "Uh... I don't think it's because of us this time!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.302000045776367), UNDEF(0x0), FLOAT(-573.90185546875), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(358.2269287109375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.302000045776367), UNDEF(0x0), FLOAT(-573.90185546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(56.18699645996094), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.052999988198280334), UNDEF(0x0), FLOAT(7.642000198364258), UNDEF(0x0), FLOAT(-604.56494140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.497997283935547), UNDEF(0x0), FLOAT(-164.59100341796875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.302000045776367), UNDEF(0x0), FLOAT(-573.90185546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(297.69091796875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35649), UNDEF(0x0), "I'm picking up something on my sensors... Someone's", UNDEF(0x0), INT(10), UNDEF(0x0), 'breaking in!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5100), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.49599993228912354), UNDEF(0x0), FLOAT(8.044998168945312), UNDEF(0x0), FLOAT(-604.031005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4979991912841797), UNDEF(0x0), FLOAT(174.68896484375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9219999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.996999979019165), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.302000045776367), UNDEF(0x0), FLOAT(-573.90185546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(7.302000045776367), UNDEF(0x0), FLOAT(-573.90185546875), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(19.092994689941406), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(5.409999847412109), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35650), UNDEF(0x0), 'Our friends from the hotel, I presume.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6339998245239258), UNDEF(0x0), FLOAT(7.9329986572265625), UNDEF(0x0), FLOAT(-604.5458984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.017999649047852), UNDEF(0x0), FLOAT(102.968994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9470000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'cau_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.7139999866485596), UNDEF(0x0), FLOAT(6.427000045776367), UNDEF(0x0), FLOAT(-604.43896484375), UNDEF(0x0), FLOAT(297.69091796875), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L_7#G[7]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35651), UNDEF(0x0), 'Ah! You mean...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35652), UNDEF(0x0), 'Yeah, probably. Twoey, can you throw up the video', UNDEF(0x0), INT(10), UNDEF(0x0), 'feed?', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36138), UNDEF(0x0), '<C1>Affirmative. Connecting to input.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.003999998793005943), UNDEF(0x0), FLOAT(7.217998504638672), UNDEF(0x0), FLOAT(-605.471923828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(43.45799255371094), UNDEF(0x0), FLOAT(179.968994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.430999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2309999465942383), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win03_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-60), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07599997520446777), UNDEF(0x0), FLOAT(0.6869997978210449), UNDEF(0x0), FLOAT(-1.0629997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.371997833251953), UNDEF(0x0), FLOAT(-11.539997100830078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.05999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.3309998512268066), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.761962890625), UNDEF(0x0), FLOAT(129.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.6409997940063477), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.73193359375), UNDEF(0x0), FLOAT(140.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.7139999866485596), UNDEF(0x0), FLOAT(6.427000045776367), UNDEF(0x0), FLOAT(-604.43896484375), UNDEF(0x0), FLOAT(223.552001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.4779999256134033), UNDEF(0x0), FLOAT(6.424999237060547), UNDEF(0x0), FLOAT(-603.85888671875), UNDEF(0x0), FLOAT(166.6939697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(1.3020000457763672), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.886962890625), UNDEF(0x0), FLOAT(250.5159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.548828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41216), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(2), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-0.9099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door00', UNDEF(0x0), 'anim1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41115), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41216), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-0.9099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door00', UNDEF(0x0), 'anim2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41484), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-0.9099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door00', UNDEF(0x0), 'anim3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.98699951171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40459), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(-0.18699997663497925), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.7070000171661377), UNDEF(0x0), FLOAT(-2.533999443054199), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(0.16200000047683716), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.8119997978210449), UNDEF(0x0), FLOAT(2.0569992065429688), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40458), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(-0.1199999749660492), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.14300000667572021), UNDEF(0x0), FLOAT(-3.946000099182129), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(0.25599992275238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.07699999213218689), UNDEF(0x0), FLOAT(3.6259994506835938), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5360000133514404), UNDEF(0x0), FLOAT(-1.3989996910095215), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(0.040999993681907654), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5659999847412109), UNDEF(0x0), FLOAT(1.6299996376037598), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(-0.07099997997283936), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.24399995803833008), UNDEF(0x0), FLOAT(-2.296999931335449), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40461), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(0.040999993681907654), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5659999847412109), UNDEF(0x0), FLOAT(1.5219998359680176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40460), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_MOVE', UNDEF(0x0), FLOAT(-0.03799998760223389), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.7639999389648438), UNDEF(0x0), FLOAT(-1.1239995956420898), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3619999885559082), UNDEF(0x0), FLOAT(1.5720000267028809), UNDEF(0x0), FLOAT(-2.425999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8559999465942383), UNDEF(0x0), FLOAT(3.4039993286132812), UNDEF(0x0), FLOAT(-8.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.699996948242188), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.352999687194824), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.38899993896484375), UNDEF(0x0), FLOAT(1.0699996948242188), UNDEF(0x0), FLOAT(-2.9069995880126953), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3679999113082886), UNDEF(0x0), FLOAT(1.13100004196167), UNDEF(0x0), FLOAT(-2.8909997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.563995361328125), UNDEF(0x0), FLOAT(36.024993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.660999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-2.4369993209838867), UNDEF(0x0), FLOAT(2.6469993591308594), UNDEF(0x0), FLOAT(-6.877998352050781), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41122), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41129), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(506), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42110), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42110), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1659998893737793), UNDEF(0x0), FLOAT(7.727998733520508), UNDEF(0x0), FLOAT(-605.0908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.715999603271484), UNDEF(0x0), FLOAT(75.06500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0920000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2629995346069336), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win03_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35653), UNDEF(0x0), 'Wh-Wh-Wha...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1640000343322754), UNDEF(0x0), FLOAT(7.715000152587891), UNDEF(0x0), FLOAT(-604.724853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.402999877929688), UNDEF(0x0), FLOAT(-66.218994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.550999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1339998245239258), UNDEF(0x0), FLOAT(7.7220001220703125), UNDEF(0x0), FLOAT(-604.660888671875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35654), UNDEF(0x0), "Oh, no! It's Ashen!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35655), UNDEF(0x0), 'And the xiongshou we saw on Nemeth... These guys', UNDEF(0x0), INT(10), UNDEF(0x0), 'look like elites, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6779999732971191), UNDEF(0x0), FLOAT(7.881999969482422), UNDEF(0x0), FLOAT(-604.531982421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.722999572753906), UNDEF(0x0), FLOAT(47.54100036621094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2479991912841797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3379993438720703), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35656), UNDEF(0x0), 'Tch. They read us like a book.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0029999995604157448), UNDEF(0x0), FLOAT(7.188999176025391), UNDEF(0x0), FLOAT(-605.48583984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.308998107910156), UNDEF(0x0), FLOAT(-158.44598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.815999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06599998474121094), UNDEF(0x0), FLOAT(7.194999694824219), UNDEF(0x0), FLOAT(-605.46484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHirumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on3_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42036), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'off3', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(7.625999450683594), UNDEF(0x0), FLOAT(-604.512939453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.883998870849609), UNDEF(0x0), FLOAT(0.11899998784065247), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.121999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2430000305175781), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36139), UNDEF(0x0), '<C1>Lapis Rosenberg. Please obstruct the enemy', UNDEF(0x0), INT(10), UNDEF(0x0), 'infiltrators.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36140), UNDEF(0x0), '<C1>I will grant you full access to our floor controls.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.21699994802474976), UNDEF(0x0), FLOAT(7.739999771118164), UNDEF(0x0), FLOAT(-604.56396484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.883995056152344), UNDEF(0x0), FLOAT(47.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(75.34698486328125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35657), UNDEF(0x0), 'What?!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(7.661998748779297), UNDEF(0x0), FLOAT(-604.560791015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.55999755859375), UNDEF(0x0), FLOAT(-36.16600036621094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0980000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2799997329711914), UNDEF(0x0), FLOAT(-26.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35658), UNDEF(0x0), 'All right. Understood.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[P]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35659), UNDEF(0x0), "Oh, wow. So that's how it works. Oooh, now that's", UNDEF(0x0), INT(10), UNDEF(0x0), 'nifty! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6619999408721924), UNDEF(0x0), FLOAT(7.87299919128418), UNDEF(0x0), FLOAT(-604.43798828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.06800079345703), UNDEF(0x0), FLOAT(50.90699768066406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4130001068115234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7049999237060547), UNDEF(0x0), FLOAT(7.87299919128418), UNDEF(0x0), FLOAT(-604.490966796875), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36141), UNDEF(0x0), '<C1>I have temporarily authorized the release of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'barrier. However, I am only capable of suppressing it', UNDEF(0x0), INT(10), UNDEF(0x0), 'for five hours.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#70s32[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36142), UNDEF(0x0), '<C1>If you remain in the area past the allotted time limit,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you will unfortunately be trapped inside. Please plan', UNDEF(0x0), INT(10), UNDEF(0x0), 'accordingly.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[2#50w#30s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35660), UNDEF(0x0), '...Got it.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.16499996185302734), UNDEF(0x0), FLOAT(7.768999099731445), UNDEF(0x0), FLOAT(-604.282958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.26799774169922), UNDEF(0x0), FLOAT(-12.852996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35661), UNDEF(0x0), 'Good luck, you two.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(7.661998748779297), UNDEF(0x0), FLOAT(-604.60498046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.392000198364258), UNDEF(0x0), FLOAT(-177.9530029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.867999792098999), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.09700000286102295), UNDEF(0x0), FLOAT(7.636999130249023), UNDEF(0x0), FLOAT(-604.516845703125), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.10799789428711), UNDEF(0x0), FLOAT(-159.49298095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1029996871948242), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35662), UNDEF(0x0), "Don't worry. We've got this!", UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGourei', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36143), UNDEF(0x0), '<C1>Commencing release of both the sandstorm barrier in', UNDEF(0x0), INT(10), UNDEF(0x0), "the Sandsea, as well as the tower's concealment", UNDEF(0x0), INT(10), UNDEF(0x0), 'barrier.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.38299989700317383), UNDEF(0x0), FLOAT(6.909999847412109), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.827999114990234), UNDEF(0x0), FLOAT(-177.85296630859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.578998565673828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.32499992847442627), UNDEF(0x0), FLOAT(5.566999435424805), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.827999114990234), UNDEF(0x0), FLOAT(-175.052978515625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.467998504638672), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.6569998264312744), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-0.9939999580383301), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(1.9539999961853027), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-1.559999942779541), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-2.243000030517578), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-1.6719999313354492), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(1.2819995880126953), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.6569998264312744), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-0.9939999580383301), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(1.9539999961853027), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-1.559999942779541), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-2.243000030517578), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-1.6719999313354492), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(1.2819995880126953), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1067), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(9996), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3269999027252197), UNDEF(0x0), FLOAT(5.019998550415039), UNDEF(0x0), FLOAT(-285.2159423828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.946000099182129), UNDEF(0x0), FLOAT(-58.78900146484375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4779999256134033), UNDEF(0x0), FLOAT(4.852998733520508), UNDEF(0x0), FLOAT(-284.991943359375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6129999160766602), UNDEF(0x0), FLOAT(-49.024993896484375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.633999824523926), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['ev_shutter_E', UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-4.762998580932617), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-270.8218994140625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(-4.618999481201172), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-274.4549560546875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-12.036998748779297), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-271.9580078125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-12.034000396728516), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-273.4779052734375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(-14.989997863769531), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-271.284912109375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-14.966999053955078), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-274.0869140625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-6.543998718261719), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-272.72900390625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-9.746997833251953), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-274.9439697265625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(-9.785999298095703), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-270.4659423828125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41538), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-287.62890625), UNDEF(0x0), FLOAT(315.60498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(320.2760009765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(330.2149658203125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(317.39697265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(322.3359375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(309.4539794921875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(312.8409423828125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.833000183105469), UNDEF(0x0), FLOAT(4.392000198364258), UNDEF(0x0), FLOAT(-273.5989990234375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(320.8209228515625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(332.0289306640625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(310.8599853515625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(308.885009765625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(41538), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.125), UNDEF(0x0), FLOAT(5.322999954223633), UNDEF(0x0), FLOAT(-287.6669921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.306999206542969), UNDEF(0x0), FLOAT(166.85498046875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.316999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5819997787475586), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#L_0#G[3]#M[E+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#L[110]#G[3]#M[#70sX232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-6.965999603271484), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-280.451904296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_CRAFT', UNDEF(0x0), INT(510), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-6.68699836730957), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-281.5299072265625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-4.737998962402344), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-279.073974609375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41115), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-7.785999298095703), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-277.260009765625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-8.468997955322266), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-279.281005859375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41144), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-6.125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-282.6669921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-6.334999084472656), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-278.0159912109375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(-5.409999847412109), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-277.0499267578125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_03B_08_00_HEIYUE_CRAFT', UNDEF(0x0), INT(511), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_00

    CallFunction("EVENT_BEGIN", [INT(815)])
    CallFunction("camera_lookat", [FLOAT(-0.0949999988079071), FLOAT(7.706998825073242), FLOAT(-604.575927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.639999389648438), FLOAT(-24.599998474121094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9759998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b06'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evvis00_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3chapter03b__10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'battle/npca0110_1', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle/npca0110_0', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/ev3chapter03b__01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/ev3chapter03b__02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'event/ev3chapter03b__03', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(131), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40457), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40458), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40459), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40460), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40461), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40504), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40505), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40506), '', 'mon0040_c00', INT(0)])
    CallFunction("chr_create", [INT(40507), '', 'mon0042', INT(0)])
    CallFunction("chr_create", [INT(40508), '', 'mon0042', INT(0)])
    CallFunction("chr_create", [INT(40509), '', 'mon0042', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8997', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'equ0460', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40457), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40458), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40459), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40460), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40461), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40503), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40504), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40505), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40506), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40507), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40508), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40509), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("CHR_ERASE", [INT(40801)])
    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    CallFunction("chr_face", [INT(173), '#E[1,]#M[2,]#B_0'])
    CallFunction("chr_face", [INT(17), '#E_0#M_A#B_0'])
    CallFunction("CHR_SETARM", [INT(131), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40452), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40453), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40454), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40455), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40456), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40457), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40458), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40459), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40460), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(40461), INT(0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_ERASE", [INT(40502)])
    CallFunction("CHR_ERASE", [INT(40503)])
    CallFunction("CHR_ERASE", [INT(40504)])
    CallFunction("CHR_ERASE", [INT(40505)])
    CallFunction("CHR_ERASE", [INT(40506)])
    CallFunction("CHR_ERASE", [INT(40507)])
    CallFunction("CHR_ERASE", [INT(40508)])
    CallFunction("CHR_ERASE", [INT(40509)])
    CallFunction("chr_face", [INT(131), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'clear', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-1.3309998512268066), FLOAT(6.427999496459961), FLOAT(-604.761962890625), FLOAT(129.001953125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-0.5869998931884766), FLOAT(6.427999496459961), FLOAT(-604.6728515625), FLOAT(143.82196044921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.6769998073577881), FLOAT(6.428998947143555), FLOAT(-604.671875), FLOAT(223.552001953125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.5249998569488525), FLOAT(6.425998687744141), FLOAT(-604.081787109375), FLOAT(154.3509521484375)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(1.1549997329711914), FLOAT(6.428998947143555), FLOAT(-604.958984375), FLOAT(250.5159912109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.003999998793005943), FLOAT(6.427999496459961), FLOAT(-604.548828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(0.0), FLOAT(0.0), FLOAT(3.297999382019043), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(0.0), FLOAT(0.0), FLOAT(4.708000183105469), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(0.5389997959136963), FLOAT(0.0), FLOAT(2.719999313354492), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(0.0), FLOAT(0.0), FLOAT(0.7559998035430908), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(0.8539998531341553), FLOAT(0.0), FLOAT(1.3359999656677246), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-0.6009998321533203), FLOAT(0.0), FLOAT(2.432999610900879), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(1.555999755859375), FLOAT(0.0), FLOAT(2.1409997940063477), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-1.6999998092651367), FLOAT(0.0), FLOAT(3.244999885559082), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-1.4389996528625488), FLOAT(0.0), FLOAT(1.8959999084472656), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-0.6299998760223389), FLOAT(0.0), FLOAT(1.2069997787475586), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-0.6169998645782471), FLOAT(0.0), FLOAT(4.068998336791992), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40461), FLOAT(0.8059999942779541), FLOAT(0.0), FLOAT(4.031000137329102), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-20.56499481201172), FLOAT(4.0), FLOAT(-269.9779052734375), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(-20.420997619628906), FLOAT(4.0), FLOAT(-273.6109619140625), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(-27.83899688720703), FLOAT(4.0), FLOAT(-271.114013671875), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-27.83599853515625), FLOAT(4.0), FLOAT(-272.6339111328125), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(-30.79199981689453), FLOAT(4.0), FLOAT(-270.44091796875), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(-30.768997192382812), FLOAT(4.0), FLOAT(-273.241943359375), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-22.34600067138672), FLOAT(4.0), FLOAT(-271.885009765625), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(-25.548995971679688), FLOAT(4.0), FLOAT(-274.0999755859375), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(-25.587997436523438), FLOAT(4.0), FLOAT(-269.6219482421875), FLOAT(90.02798461914062)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-0.022999994456768036), FLOAT(1.365999698638916), FLOAT(-5.0149993896484375), FLOAT(232.35400390625)])
    CallFunction("chr_set_rot", [INT(40801), FLOAT(124.69598388671875), FLOAT(-8.41299819946289), FLOAT(-123.73699951171875)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(173), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(173), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(173), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(173), INT(0)])
    CallFunction("chr_look_chr", [INT(121), INT(173), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(18), INT(10), INT(1)])
    CallFunction("global_work", [INT(197)])
    JumpWhenFalse("Loc_66", equal(LoadResult(0), INT(1)))
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(3427))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(15))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("item_count_get", [LoadVar("VAR_0")])
    AssignVar("VAR_2", equal(LoadResult(0), INT(1)))
    CallFunction("chr_status_check_artsdriver", [INT(0), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(1), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(2), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(3), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(6), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(4), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(10), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(5), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(17), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(18), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(11), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(159), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(19), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(12), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(151), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(152), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(63), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(8), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(20), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(21), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(23), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(24), LoadVar("VAR_0")])
    AssignVar("VAR_2", or3(TopVar("VAR_2"), LoadResult(0)))
    CallFunction("chr_status_check_artsdriver", [INT(62), LoadVar("VAR_0")])
    JumpWhenFalse("Loc_67", or3(TopVar("VAR_2"), LoadResult(0)))
    AssignVar("VAR_2", LoadVar("VAR_1"))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")

    Label("Loc_67")

    CallFunction("sound_play_se", [INT(10009), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("item_add", [LoadVar("VAR_0"), INT(1), INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(16), 'Obteve ', INT(17), LoadVar("VAR_0"), '!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(40343), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_77"))
    CallFunction("global_work", [INT(31)])
    CallFunctionWithoutReturnAddr("set_global_work", [INT(31), add(LoadResult(0), INT(2))])

    Label("Loc_77")

    Command("Cmd_text_08", [INT(65535), '<C1>Obteve <C2>2<C1> SP.</C>', INT(16), INT(22)])
    CallFunction("wait_prompt", [])
    POP(8)

    Label("Loc_66")

    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(1.0969996452331543), INT(5), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43301)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(173), '#E[#50s0]#M[#50s0]#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_0#B_0>', INT(11), INT(35623), 'Hihi! Eu consegui!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(35624), 'Muito bem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.11800000071525574), FLOAT(7.625999450683594), FLOAT(-604.536865234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.279998779296875), FLOAT(-52.399993896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9479999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(121), '<#E_0#M_A#B_0>', INT(11), INT(35625), 'Não posso dizer que entendi o que você fez aí, mas...', INT(10), 'Ei, bom trabalho!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', INT(11), INT(35626), 'Eu sabia que você conseguia, LP! A Mare não chega', INT(10), 'nem aos seus pés!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.6380000114440918), FLOAT(7.842998504638672), FLOAT(-604.809814453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.719993591308594), FLOAT(56.03999328613281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6989998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', INT(11), INT(35627), 'Você é nossa salvadora, Lapis. Agora, então. EOS-2,', INT(10), 'certo?'])
    CallFunction("wait", [FLOAT(2.09999942779541)])
    CallFunction("chr_face", [INT(23), '#E_0#M[22[autoM2]]#B_0'])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(23), FLOAT(0.3999999761581421), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("SOUND_PLAY_BGM", [INT(328), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(0.02499999850988388), FLOAT(7.157999038696289), FLOAT(-605.4619140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(42.1199951171875), FLOAT(-154.75994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.996999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyoteEnd'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00c', INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(35628), 'Acha que tá a fim de compartilhar agora?'])
    CallFunction("wait_prompt", [])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_display_name", [INT(40601), 'EOS-2'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36131), '<C1>Afirmativo. Permitirei temporariamente consultas', INT(10), 'enquanto estiver no modo de administrador.'])
    CallFunction("wait_prompt", [])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off4', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41452), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'admin_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_lookat", [FLOAT(0.06799998879432678), FLOAT(7.670999526977539), FLOAT(-604.81591796875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.119998931884766), FLOAT(32.519989013671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9019999504089355), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2179994583129883), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36132), '<C1>No entanto, estejam cientes de que há uma série de', INT(10), 'assuntos sobre os quais fui proibido de falar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvSianLoop', INT(0), INT(1), INT(256)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.6699998378753662), FLOAT(6.427999496459961), FLOAT(-604.591796875), FLOAT(223.552001953125)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(0.0029999995604157448), FLOAT(7.790998458862305), FLOAT(-604.639892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.879999160766602), FLOAT(-30.159996032714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.984999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.13099998235702515), FLOAT(7.789999008178711), FLOAT(-604.56591796875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(35629), '...Então o lugar onde a mágica aconteceu é em algum', INT(10), 'canto do Mar de Areia, hein? Esta era só uma', INT(10), 'instalação de backup.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(23), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(35630), 'E eles têm usado aquele dispositivo—o Alter', INT(10), 'Core—para produzir tempestades de areia.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.3119999170303345), FLOAT(9.67599868774414), FLOAT(-606.31201171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-35.36000061035156), FLOAT(-177.9599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.7360000610351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(0.0), FLOAT(10.414997100830078), FLOAT(-606.782958984375), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_2#B_0>', INT(11), INT(35631), 'Nossa teoria sobre a construção estar acontecendo', INT(10), 'no deserto foi certeira, então.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', INT(11), INT(35632), 'É lá que a unidade principal deve estar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.9409999847412109), FLOAT(7.815999984741211), FLOAT(-604.679931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.19999885559082), FLOAT(-65.1199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E[3]#M_2#B_0>', INT(11), INT(35633), 'O que significa que deve ser onde a obra de', INT(10), 'irrigação ocorreu...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(17), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_2#B_0>', INT(11), INT(35634), 'Tenho um pressentimento de que também é onde o', INT(10), 'agave é cultivado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(121), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvSianEnd'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(35635), 'É. Parece certo pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.056999996304512024), FLOAT(7.620998382568359), FLOAT(-604.555908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.759998321533203), FLOAT(23.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.871999979019165), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#L[110[autoL0]]#G[2]#M_2#B_0>', INT(11), INT(35636), 'A propósito, EOS-2.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_2#B_0>', INT(11), INT(35637), 'Alguém ordenou que você fortalecesse a barreira', INT(10), 'de tempestade de areia no último ano?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.07099997997283936), FLOAT(7.213998794555664), FLOAT(-605.458984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.519996643066406), FLOAT(-161.75994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.746999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.011999998241662979), FLOAT(7.215000152587891), FLOAT(-605.47900390625), INT(25), INT(2), INT(-1)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36133), '<C1>Afirmativo. Em outubro de 1208, a Professora Hamilton', INT(10), 'me encarregou da responsabilidade de fazê-lo', INT(10), 'dentro de um prazo especificado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36134), '<C1>Ano 1209 do Calendário Septiano. A Grande Con-', INT(10), 'junção, quando o sol, a lua e os planetas Septianos', INT(10), 'se alinham com o Grande Triângulo de Schedar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36135), '<C1>Conforme as instruções dela, eu deveria fortalecer a', INT(10), 'barreira cinquenta dias antes deste evento.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.5339999198913574), FLOAT(7.692998886108398), FLOAT(-604.69189453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.759998321533203), FLOAT(-50.59999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.253999710083008), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.434999465942383), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#L_7#G[1]#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(173), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(35638), 'Fala sério...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(35639), 'Aconteceu alguma coisa lá no observatório de Basel', INT(10), 'também...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.8650000095367432), FLOAT(7.843999862670898), FLOAT(-604.85791015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.316999912261963), FLOAT(7.274999618530273), FLOAT(-605.803955078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.8059999942779541), FLOAT(7.917999267578125), FLOAT(-604.73291015625), INT(15), INT(2), INT(-1)])
    CallFunction("CHR_HEAD_NO", [INT(121), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(121), '<#E[9#150w9[autoE8]]#M_2#B_0>', INT(11), INT(35640), 'Aff. O que tudo isso quer dizer, afinal?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    CallFunction("EMO_TEN", [INT(23), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(2.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.5379998683929443), FLOAT(7.993000030517578), FLOAT(-604.64501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.175999641418457), FLOAT(7.946998596191406), FLOAT(-605.430908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.5839998722076416), FLOAT(8.030998229980469), FLOAT(-604.60986328125), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', INT(11), INT(35641), 'EOS—er, que tal eu te chamar de Twoey? Twoey, eu', INT(10), 'tenho uma proposta pra fazer.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(121), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E[110[autoE0]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(121), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(23), '#E[1]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', INT(11), INT(35642), 'Acredito que o cavalheiro ao meu lado te deu um resumo', INT(10), 'bem decente da nossa situação.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.6119999885559082), FLOAT(8.007999420166016), FLOAT(-604.69189453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.04800033569336), FLOAT(99.572998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7599999904632568), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(0.6999998092651367), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(35643), 'Então, acha que poderia considerar baixar essa sua', INT(10), 'barreira um pouquinho? O tempo suficiente pra eu', INT(10), 'cumprir minha missão?'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(1.185999870300293), FLOAT(7.915998458862305), FLOAT(-604.788818359375), FLOAT(0.2999999523162842), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(121), '<#L_0#G[4]#M[2]#B_0>', INT(11), INT(35644), '...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8369998931884766), FLOAT(7.841999053955078), FLOAT(-604.700927734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.271999359130859), FLOAT(-72.06399536132812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.419999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(35645), '(...Então ele tá decidido mesmo.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_A#B_0>', INT(11), INT(35646), '(Não tenho certeza se eu conseguiria ir até o fim...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.25), FLOAT(7.196998596191406), FLOAT(-605.60888671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.809999942779541), FLOAT(7.538000106811523), FLOAT(-604.2529296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.14099997282028198), FLOAT(7.138999938964844), FLOAT(-605.68701171875), INT(10), INT(2), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(42036), FLOAT(-11.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36136), '<C1>Minhas desculpas, mas confiar em você não é algo que', INT(10), 'eu me sinta confortável fazendo ainda.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36137), '<C1>Na ausência de uma ordem direta da Professora L.', INT(10), 'Hamilton ou uma ameaça clara e presente a ela,', INT(10), 'esse pedido não pode—'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42036), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41610), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', INT(1), INT(41610), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'cau_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00d', INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'cau_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5429999828338623), FLOAT(7.6399993896484375), FLOAT(-604.73779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.86199951171875), FLOAT(-60.83099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.344999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    Command("Cmd_text_06", [INT(17), '<#E_E#M_2#B_0>', INT(11), INT(35647), 'O que—?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(35648), 'Uh... Acho que não é por nossa causa dessa vez!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(173), FLOAT(0.02499999850988388), FLOAT(7.302000045776367), FLOAT(-573.90185546875), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(173), FLOAT(358.2269287109375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(0.02499999850988388), FLOAT(7.302000045776367), FLOAT(-573.90185546875), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(56.18699645996094), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.052999988198280334), FLOAT(7.642000198364258), FLOAT(-604.56494140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.497997283935547), FLOAT(-164.59100341796875), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0369997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(0.02499999850988388), FLOAT(7.302000045776367), FLOAT(-573.90185546875), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(297.69091796875), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', INT(11), INT(35649), 'Tô captando algo nos meus sensores... Alguém tá', INT(10), 'invadindo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("SOUND_PLAY_BGM", [INT(5100), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-0.49599993228912354), FLOAT(8.044998168945312), FLOAT(-604.031005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4979991912841797), FLOAT(174.68896484375), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9219999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.996999979019165), INT(20), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(121), INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(17), FLOAT(0.02499999850988388), FLOAT(7.302000045776367), FLOAT(-573.90185546875), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(0.02499999850988388), FLOAT(7.302000045776367), FLOAT(-573.90185546875), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(17), FLOAT(19.092994689941406), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(5.409999847412109), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_0#B_0>', INT(11), INT(35650), 'Nossos amigos do hotel, presumo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.6339998245239258), FLOAT(7.9329986572265625), FLOAT(-604.5458984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.017999649047852), FLOAT(102.968994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9470000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'cau_off', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.7139999866485596), FLOAT(6.427000045776367), FLOAT(-604.43896484375), FLOAT(297.69091796875)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(121), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(121), INT(24), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(121), '<#L_7#G[7]#M_2#B_0#S_1>', INT(11), INT(35651), 'Ah! Você quer dizer...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(35652), 'É, provavelmente. Twoey, pode jogar a imagem do', INT(10), 'vídeo na tela?'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36138), '<C1>Afirmativo. Conectando à entrada.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.003999998793005943), FLOAT(7.217998504638672), FLOAT(-605.471923828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(43.45799255371094), FLOAT(179.968994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.430999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2309999465942383), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip", ['e39obj00c', INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win03_on', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_set_voice_volume", [INT(23), INT(-60), INT(0)])
    CallFunction("CROSS_FADE", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.07599997520446777), FLOAT(0.6869997978210449), FLOAT(-1.0629997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.371997833251953), FLOAT(-11.539997100830078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(25.05999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(0.7999999523162842), INT(0)])
    CallFunction("chr_face", [INT(17), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-1.3309998512268066), FLOAT(6.427999496459961), FLOAT(-604.761962890625), FLOAT(129.001953125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-0.6409997940063477), FLOAT(6.427999496459961), FLOAT(-604.73193359375), FLOAT(140.06097412109375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.7139999866485596), FLOAT(6.427000045776367), FLOAT(-604.43896484375), FLOAT(223.552001953125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.4779999256134033), FLOAT(6.424999237060547), FLOAT(-603.85888671875), FLOAT(166.6939697265625)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(1.3020000457763672), FLOAT(6.428998947143555), FLOAT(-604.886962890625), FLOAT(250.5159912109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.003999998793005943), FLOAT(6.427999496459961), FLOAT(-604.548828125), FLOAT(180.0)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), INT(0)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), INT(0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), INT(0)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41216), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(2), INT(-2), FLOAT(0.0), FLOAT(1.0999999046325684), FLOAT(-0.9099998474121094), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), FLOAT(0.0)])
    CallFunction("map_obj_play_animeclip", ['m3300_door00', 'anim1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41115), FLOAT(-12.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41216), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3005), INT(504), FLOAT(0.0), FLOAT(1.0999999046325684), FLOAT(-0.9099998474121094), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("map_obj_play_animeclip", ['m3300_door00', 'anim2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("sound_play_se", [INT(41484), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3006), INT(505), FLOAT(0.0), FLOAT(1.0999999046325684), FLOAT(-0.9099998474121094), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("map_obj_play_animeclip", ['m3300_door00', 'anim3', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.8999998569488525), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("screen_blur_set_camera", [INT(200), FLOAT(0.8999998569488525), FLOAT(0.0), FLOAT(50.0), INT(0), FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), FLOAT(0.8999998569488525), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(0)])
    CallFunction("chr_move_to", [INT(40453), FLOAT(-0.0), FLOAT(0.0), FLOAT(-10.98699951171875), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40453), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40459), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(-0.18699997663497925), FLOAT(0.0), FLOAT(-0.7070000171661377), FLOAT(-2.533999443054199), FLOAT(0.0), add(FLOAT(-11.29800033569336), INT(2)), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40454), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(0.16200000047683716), FLOAT(0.0), FLOAT(-0.8119997978210449), FLOAT(2.0569992065429688), FLOAT(0.0), add(FLOAT(-11.764999389648438), INT(2)), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40458), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(-0.1199999749660492), FLOAT(0.0), FLOAT(-0.14300000667572021), FLOAT(-3.946000099182129), FLOAT(0.0), add(FLOAT(-9.1719970703125), INT(2)), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(40456), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(0.25599992275238037), FLOAT(0.0), FLOAT(0.07699999213218689), FLOAT(3.6259994506835938), FLOAT(0.0), add(FLOAT(-9.100997924804688), INT(2)), FLOAT(1.299999713897705)])
    Command("Cmd_system_03", [INT(40455), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(0.0009999996982514858), FLOAT(0.0), FLOAT(-0.5360000133514404), FLOAT(-1.3989996910095215), FLOAT(0.0), add(FLOAT(-9.522998809814453), INT(2)), FLOAT(1.6999998092651367)])
    Command("Cmd_system_03", [INT(40452), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(0.040999993681907654), FLOAT(0.0), FLOAT(-0.5659999847412109), FLOAT(1.6299996376037598), FLOAT(0.0), add(FLOAT(-9.350997924804688), INT(2)), FLOAT(2.0)])
    Command("Cmd_system_03", [INT(40457), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(-0.07099997997283936), FLOAT(0.0), FLOAT(-0.24399995803833008), FLOAT(-2.296999931335449), FLOAT(0.0), add(FLOAT(-7.87299919128418), INT(2)), FLOAT(2.299999237060547)])
    Command("Cmd_system_03", [INT(40461), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(0.040999993681907654), FLOAT(0.0), FLOAT(-0.5659999847412109), FLOAT(1.5219998359680176), FLOAT(0.0), add(FLOAT(-6.795999526977539), INT(2)), FLOAT(2.5)])
    Command("Cmd_system_03", [INT(40460), INT(0), 'EV_03B_08_00_HEIYUE_MOVE', FLOAT(-0.03799998760223389), FLOAT(0.0), FLOAT(-0.7639999389648438), FLOAT(-1.1239995956420898), FLOAT(0.0), add(FLOAT(-6.034999847412109), INT(2)), FLOAT(2.799999237060547)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.3619999885559082), FLOAT(1.5720000267028809), FLOAT(-2.425999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.8559999465942383), FLOAT(3.4039993286132812), FLOAT(-8.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.699996948242188), FLOAT(3.0), INT(2), INT(-1)])
    CallFunction("sound_play_se", [INT(42001), FLOAT(-8.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvBtlWalk'])
    CallFunction("chr_move_to", [INT(131), FLOAT(-0.0), FLOAT(0.0), FLOAT(-3.352999687194824), multiply(FLOAT(1.0), FLOAT(1.3999996185302734)), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(2.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(0.38899993896484375), FLOAT(1.0699996948242188), FLOAT(-2.9069995880126953), FLOAT(2.0), INT(3), INT(-1)])
    CallFunction("sound_stop_se", [INT(42001), FLOAT(0.5)])
    CallFunction("chr_wait_move", [INT(131)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvBtlWait', FLOAT(0.5), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(131), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3679999113082886), FLOAT(1.13100004196167), FLOAT(-2.8909997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.563995361328125), FLOAT(36.024993896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.660999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(10.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40801)])
    CallFunction("chr_face", [INT(131), '#E_2#M_0#B_0'])
    CallFunction("chr_look_camera", [INT(131), FLOAT(0.3999999761581421), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_move_to", [INT(40801), FLOAT(-2.4369993209838867), FLOAT(2.6469993591308594), FLOAT(-6.877998352050781), FLOAT(12.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40801), INT(0), INT(0)])
    CallFunction("chr_wait_move", [INT(40801)])
    CallFunction("sound_play_se", [INT(41122), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41129), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(506), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(42110), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40801)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(42110), FLOAT(0.19999998807907104)])
    CallFunction("fade_out", [FLOAT(0.7999999523162842), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(131), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(1.1659998893737793), FLOAT(7.727998733520508), FLOAT(-605.0908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.715999603271484), FLOAT(75.06500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0920000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2629995346069336), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win03_off', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(121), '<#L_7#G[4]#M_2#B_0#S_1>', INT(11), INT(35653), 'O-O-Que...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.1640000343322754), FLOAT(7.715000152587891), FLOAT(-604.724853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.402999877929688), FLOAT(-66.218994140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.550999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.1339998245239258), FLOAT(7.7220001220703125), FLOAT(-604.660888671875), INT(20), INT(2), INT(-1)])
    CallFunction("CHR_ERASE", [INT(121)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvHirumi'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(35654), 'Ah, não! É a Ashen!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_6#M_2#B_0>', INT(11), INT(35655), 'E os xiongshou que vimos em Nemeth... Esses caras', INT(10), 'parecem ser de elite também!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.6779999732971191), FLOAT(7.881999969482422), FLOAT(-604.531982421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.722999572753906), FLOAT(47.54100036621094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2479991912841797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3379993438720703), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi'])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(35656), 'Tsc. Leram a gente feito um livro.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0029999995604157448), FLOAT(7.188999176025391), FLOAT(-605.48583984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.308998107910156), FLOAT(-158.44598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.815999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.06599998474121094), FLOAT(7.194999694824219), FLOAT(-605.46484375), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(121)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvHirumiEnd'])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on3_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(42036), FLOAT(-11.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("sound_stop_se", [INT(42036), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-8.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'off3', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.0059999991208314896), FLOAT(7.625999450683594), FLOAT(-604.512939453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.883998870849609), FLOAT(0.11899998784065247), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.121999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2430000305175781), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(15), INT(2), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36139), '<C1>Lapis Rosenberg. Por favor, obstrua os infiltradores', INT(10), 'inimigos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36140), '<C1>Eu concederei a você acesso total aos controles do andar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.21699994802474976), FLOAT(7.739999771118164), FLOAT(-604.56396484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.883995056152344), FLOAT(47.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5999999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("chr_face", [INT(23), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_E#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(18), FLOAT(75.34698486328125), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiEnd'])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#L_7#G[1]#M_2#B_0>', INT(11), INT(35657), 'O quê?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.013999998569488525), FLOAT(7.661998748779297), FLOAT(-604.560791015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.55999755859375), FLOAT(-36.16600036621094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0980000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2799997329711914), FLOAT(-26.125999450683594), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(173), '<#E[1]#M_0#B_0>', INT(11), INT(35658), 'Certo. Entendido.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(121), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E[P]#M_0#B_0>', INT(11), INT(35659), 'Oh, uau. Então é assim que funciona. Oooh, que', INT(10), 'negócio legal! ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.6619999408721924), FLOAT(7.87299919128418), FLOAT(-604.43798828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.06800079345703), FLOAT(50.90699768066406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4130001068115234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7049999237060547), FLOAT(7.87299919128418), FLOAT(-604.490966796875), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36141), '<C1>Autorizei temporariamente a liberação da', INT(10), 'barreira. Porém, só sou capaz de suprimi-la', INT(10), 'por cinco horas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E[#70s32[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiriEnd'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36142), '<C1>Se permanecerem na área após o limite de tempo,', INT(10), 'infelizmente ficarão presos lá dentro. Por favor,', INT(10), 'planejem-se de acordo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[2#50w#30s3]#M_2#B_0>', INT(11), INT(35660), '...Saquei.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.16499996185302734), FLOAT(7.768999099731445), FLOAT(-604.282958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.26799774169922), FLOAT(-12.852996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5279998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(35661), 'Boa sorte, vocês dois.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(173), '#E[1]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(173), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(0.0029999995604157448), FLOAT(7.661998748779297), FLOAT(-604.60498046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.392000198364258), FLOAT(-177.9530029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.867999792098999), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.09700000286102295), FLOAT(7.636999130249023), FLOAT(-604.516845703125), INT(6), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.10799789428711), FLOAT(-159.49298095703125), FLOAT(-0.0), INT(6), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1029996871948242), INT(6), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(6), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_0#B_0>', INT(11), INT(35662), 'Não se preocupem. Deixa com a gente!'])
    CallFunction("chr_wait_turn", [INT(173)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGourei'])
    CallFunction("wait_prompt", [])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36143), '<C1>Iniciando a liberação tanto da barreira de tempestade', INT(10), 'de areia no Mar de Areia, quanto da barreira de', INT(10), 'ocultação da torre.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.38299989700317383), FLOAT(6.909999847412109), add(FLOAT(-302.75390625), INT(10)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.827999114990234), FLOAT(-177.85296630859375), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.578998565673828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.32499992847442627), FLOAT(5.566999435424805), add(FLOAT(-297.8909912109375), INT(10)), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.827999114990234), FLOAT(-175.052978515625), FLOAT(3.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.467998504638672), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-0.0), FLOAT(4.0), add(FLOAT(-286.0599365234375), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(0.6569998264312744), FLOAT(4.0), add(FLOAT(-288.0709228515625), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-0.0), FLOAT(4.0), add(FLOAT(-291.8179931640625), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(1.5799999237060547), FLOAT(4.0), add(FLOAT(-290.1929931640625), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-0.9939999580383301), FLOAT(4.0), add(FLOAT(-287.4249267578125), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(1.9539999961853027), FLOAT(4.0), add(FLOAT(-284.1669921875), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-1.559999942779541), FLOAT(4.0), add(FLOAT(-281.5169677734375), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-2.243000030517578), FLOAT(4.0), add(FLOAT(-284.6629638671875), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-1.6719999313354492), FLOAT(4.0), add(FLOAT(-289.4029541015625), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-0.10899999737739563), FLOAT(4.0), add(FLOAT(-283.1959228515625), INT(10)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40461), FLOAT(1.2819995880126953), FLOAT(4.0), add(FLOAT(-280.7769775390625), INT(10)), FLOAT(180.0)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvBtlRun'])
    CallFunction("chr_move_to", [INT(131), FLOAT(-0.0), FLOAT(4.0), add(FLOAT(-297.6619873046875), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40452), FLOAT(0.6569998264312744), FLOAT(4.0), add(FLOAT(-299.658935546875), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40453), FLOAT(-0.0), FLOAT(4.0), add(FLOAT(-302.77392578125), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40454), FLOAT(1.5799999237060547), FLOAT(4.0), add(FLOAT(-301.552001953125), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40455), FLOAT(-0.9939999580383301), FLOAT(4.0), add(FLOAT(-298.93798828125), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40456), FLOAT(1.9539999961853027), FLOAT(4.0), add(FLOAT(-296.743896484375), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40457), FLOAT(-1.559999942779541), FLOAT(4.0), add(FLOAT(-294.9329833984375), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40458), FLOAT(-2.243000030517578), FLOAT(4.0), add(FLOAT(-296.9539794921875), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40459), FLOAT(-1.6719999313354492), FLOAT(4.0), add(FLOAT(-301.0849609375), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40460), FLOAT(-0.10899999737739563), FLOAT(4.0), add(FLOAT(-295.68896484375), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40461), FLOAT(1.2819995880126953), FLOAT(4.0), add(FLOAT(-294.718994140625), INT(10)), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(1067), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(9996), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(0.0), FLOAT(8.0), add(FLOAT(-307.7999267578125), INT(10)), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(0.0), FLOAT(8.0), add(FLOAT(-308.0), INT(10)), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(0.0), FLOAT(8.0), add(FLOAT(-308.199951171875), INT(10)), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunction("chr_wait_move", [INT(131)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvBtlWait', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(131), INT(3), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.3269999027252197), FLOAT(5.019998550415039), FLOAT(-285.2159423828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.946000099182129), FLOAT(-58.78900146484375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.4779999256134033), FLOAT(4.852998733520508), FLOAT(-284.991943359375), INT(2), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6129999160766602), FLOAT(-49.024993896484375), FLOAT(3.0), INT(2), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.633999824523926), INT(2), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['ev_shutter_E', 'open', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("CHR_SHOW", [INT(40501)])
    CallFunction("CHR_SHOW", [INT(40502)])
    CallFunction("CHR_SHOW", [INT(40503)])
    CallFunction("CHR_SHOW", [INT(40504)])
    CallFunction("CHR_SHOW", [INT(40505)])
    CallFunction("CHR_SHOW", [INT(40506)])
    CallFunction("CHR_SHOW", [INT(40507)])
    CallFunction("CHR_SHOW", [INT(40508)])
    CallFunction("CHR_SHOW", [INT(40509)])
    CallFunction("chr_move_to", [INT(40501), FLOAT(-4.762998580932617), FLOAT(4.0), FLOAT(-270.8218994140625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40502), FLOAT(-4.618999481201172), FLOAT(4.0), FLOAT(-274.4549560546875), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40503), FLOAT(-12.036998748779297), FLOAT(4.0), FLOAT(-271.9580078125), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40504), FLOAT(-12.034000396728516), FLOAT(4.0), FLOAT(-273.4779052734375), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40505), FLOAT(-14.989997863769531), FLOAT(4.0), FLOAT(-271.284912109375), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40506), FLOAT(-14.966999053955078), FLOAT(4.0), FLOAT(-274.0869140625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40507), FLOAT(-6.543998718261719), FLOAT(4.0), FLOAT(-272.72900390625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40508), FLOAT(-9.746997833251953), FLOAT(4.0), FLOAT(-274.9439697265625), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_move_to", [INT(40509), FLOAT(-9.785999298095703), FLOAT(4.0), FLOAT(-270.4659423828125), FLOAT(4.0), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40507), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40508), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(40509), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41538), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6499998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(131), INT(0), FLOAT(0.009999997913837433), INT(0)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-0.0), FLOAT(4.0), FLOAT(-287.62890625), FLOAT(315.60498046875)])
    CallFunction("chr_turn_to", [INT(40452), FLOAT(320.2760009765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40453), FLOAT(330.2149658203125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40454), FLOAT(317.39697265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40455), FLOAT(322.3359375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40456), FLOAT(309.4539794921875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40457), FLOAT(312.8409423828125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(-11.833000183105469), FLOAT(4.392000198364258), FLOAT(-273.5989990234375), FLOAT(1.0), INT(3)])
    CallFunction("chr_turn_to", [INT(40458), FLOAT(320.8209228515625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40459), FLOAT(332.0289306640625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(40460), FLOAT(310.8599853515625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(40461), FLOAT(308.885009765625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(41538), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-0.125), FLOAT(5.322999954223633), FLOAT(-287.6669921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.306999206542969), FLOAT(166.85498046875), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.316999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5819997787475586), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(131), '#L_0#G[3]#M[E+5]#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(131), '#L[110]#G[3]#M[#70sX232X2]#B_0'])
    CallFunction("chr_look_dir", [INT(131), INT(-3), INT(20), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_move_to", [INT(40452), FLOAT(-6.965999603271484), FLOAT(4.0), FLOAT(-280.451904296875), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    Command("Cmd_system_03", [INT(40453), INT(0), 'EV_03B_08_00_HEIYUE_CRAFT', INT(510)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40455), FLOAT(-6.68699836730957), FLOAT(4.0), FLOAT(-281.5299072265625), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40456), FLOAT(-4.737998962402344), FLOAT(4.0), FLOAT(-279.073974609375), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41115), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(40457), FLOAT(-7.785999298095703), FLOAT(4.0), FLOAT(-277.260009765625), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40458), FLOAT(-8.468997955322266), FLOAT(4.0), FLOAT(-279.281005859375), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41144), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(40459), FLOAT(-6.125), FLOAT(4.0), FLOAT(-282.6669921875), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("chr_move_to", [INT(40460), FLOAT(-6.334999084472656), FLOAT(4.0), FLOAT(-278.0159912109375), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(40461), FLOAT(-5.409999847412109), FLOAT(4.0), FLOAT(-277.0499267578125), multiply(FLOAT(4.0), FLOAT(1.5)), INT(3), INT(0)])
    Command("Cmd_system_03", [INT(40454), INT(0), 'EV_03B_08_00_HEIYUE_CRAFT', INT(511)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_look_dir", [INT(131), INT(0), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvBtlAttack'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37d84
    set_current_function("EV_03B_08_00_END")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x37da8
    set_current_function("EV_03B_08_02")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(817), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10799998044967651), UNDEF(0x0), FLOAT(7.216999053955078), UNDEF(0x0), FLOAT(-605.472900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.55999755859375), UNDEF(0x0), FLOAT(-153.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.109999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b07', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8997', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win04_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win05_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.3309998512268066), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.761962890625), UNDEF(0x0), FLOAT(129.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.621999979019165), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.725830078125), UNDEF(0x0), FLOAT(143.82196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6769998073577881), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.671875), UNDEF(0x0), FLOAT(223.552001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.19099998474121094), UNDEF(0x0), FLOAT(6.424999237060547), UNDEF(0x0), FLOAT(-603.89794921875), UNDEF(0x0), FLOAT(181.92596435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(1.1549997329711914), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.958984375), UNDEF(0x0), FLOAT(250.5159912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(6.427999496459961), UNDEF(0x0), FLOAT(-604.548828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.12599998712539673), UNDEF(0x0), FLOAT(7.248998641967773), UNDEF(0x0), FLOAT(-605.48388671875), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3809995651245117), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43301), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9340000152587891), UNDEF(0x0), FLOAT(7.89900016784668), UNDEF(0x0), FLOAT(-604.81298828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.959999084472656), UNDEF(0x0), FLOAT(66.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4739999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35663), UNDEF(0x0), 'A tower...?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35664), UNDEF(0x0), "So that's the main facility, eh?", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(7.232999801635742), UNDEF(0x0), FLOAT(-605.489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.239990234375), UNDEF(0x0), FLOAT(-166.15997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8609998226165771), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.11299997568130493), UNDEF(0x0), FLOAT(7.229999542236328), UNDEF(0x0), FLOAT(-605.5), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'EOS-2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36144), UNDEF(0x0), '<C1>I synchronized with your shard search and', UNDEF(0x0), INT(10), UNDEF(0x0), 'temporarily disengaged the concealment filter.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36145), UNDEF(0x0), '<C1>If you make your way toward its silhouette,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you will arrive at your destination.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4429999589920044), UNDEF(0x0), FLOAT(7.651998519897461), UNDEF(0x0), FLOAT(-604.5419921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.479999542236328), UNDEF(0x0), FLOAT(-45.839996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.121999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35665), UNDEF(0x0), "Ah, crap! Heiyue's dodging everything LP's throwing", UNDEF(0x0), INT(10), UNDEF(0x0), "at 'em!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), FLOAT(7.150999069213867), UNDEF(0x0), FLOAT(-605.376953125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35666), UNDEF(0x0), "I'd say we only have about ten minutes before they", UNDEF(0x0), INT(10), UNDEF(0x0), 'reach us!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5379998683929443), UNDEF(0x0), FLOAT(8.130996704101562), UNDEF(0x0), FLOAT(-604.220947265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9159998893737793), UNDEF(0x0), FLOAT(8.38399887084961), UNDEF(0x0), FLOAT(-603.406005859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5679998397827148), UNDEF(0x0), FLOAT(8.291000366210938), UNDEF(0x0), FLOAT(-604.1259765625), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(40082), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['m3300_door04', UNDEF(0x0), 'open1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-22.05999755859375), UNDEF(0x0), FLOAT(7.796998977661133), UNDEF(0x0), FLOAT(-610.02099609375), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.159996032714844), UNDEF(0x0), FLOAT(7.965000152587891), UNDEF(0x0), FLOAT(-609.919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.510000228881836), UNDEF(0x0), FLOAT(-112.78799438476562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.132999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.148998260498047), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36146), UNDEF(0x0), '<C1>To your left is an egress route. The now-deceased', UNDEF(0x0), INT(10), UNDEF(0x0), 'Gaspard Dillon had it prepared for himself in case of', UNDEF(0x0), INT(10), UNDEF(0x0), 'emergency.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36147), UNDEF(0x0), '<C1>It will lead you to the Entertainment District.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20999997854232788), UNDEF(0x0), FLOAT(8.03499984741211), UNDEF(0x0), FLOAT(-603.930908203125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.509998321533203), UNDEF(0x0), FLOAT(-29.347999572753906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35667), UNDEF(0x0), "You have our gratitude. I believe it's about time we", UNDEF(0x0), INT(10), UNDEF(0x0), 'made our exit, ladies and gentlemen!', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(317.9749755859375), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(345.5819091796875), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-3.1459999084472656), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-600.0908203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1589999794960022), UNDEF(0x0), FLOAT(7.709999084472656), UNDEF(0x0), FLOAT(-604.510009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.769998550415039), UNDEF(0x0), FLOAT(41.05198669433594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5229997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(1.2019996643066406), UNDEF(0x0), FLOAT(6.429998397827148), UNDEF(0x0), FLOAT(-605.093017578125), UNDEF(0x0), FLOAT(263.85791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-1.3129997253417969), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-599.0029296875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(329.81591796875), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.2679996490478516), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.98486328125), UNDEF(0x0), FLOAT(60.555999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35668), UNDEF(0x0), "Wait, didn't Van say that's where that CEO was", UNDEF(0x0), INT(10), UNDEF(0x0), 'killed by the mafia...?', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35669), UNDEF(0x0), "What?! Does that mean it's haunted?!", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.17799997329711914), UNDEF(0x0), FLOAT(7.803998947143555), UNDEF(0x0), FLOAT(-604.929931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7699995040893555), UNDEF(0x0), FLOAT(-90.74798583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2360000610351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[G]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35670), UNDEF(0x0), 'Not the time, you two! Make sure you stick close!', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(121), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(354.3709716796875), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35671), UNDEF(0x0), 'W-Will do!', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-1.0980000495910645), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-599.90380859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-1.2539997100830078), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-600.52880859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.5230000019073486), UNDEF(0x0), FLOAT(6.424999237060547), UNDEF(0x0), FLOAT(-603.927978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.7159998416900635), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-602.137939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.8969998359680176), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-600.57080078125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-1.5079998970031738), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-601.7578125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8220000267028809), UNDEF(0x0), FLOAT(7.411998748779297), UNDEF(0x0), FLOAT(-601.93896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.30999755859375), UNDEF(0x0), FLOAT(157.33197021484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3789997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win04_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-7.566999435424805), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-601.724853515625), UNDEF(0x0), FLOAT(108.01498413085938), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-8.352996826171875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-603.1748046875), UNDEF(0x0), FLOAT(62.707000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-9.17599868774414), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-602.014892578125), UNDEF(0x0), FLOAT(136.08099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-9.789997100830078), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-603.162841796875), UNDEF(0x0), FLOAT(57.839996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-8.273998260498047), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-602.44189453125), UNDEF(0x0), FLOAT(74.56997680664062), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(121), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.86899995803833), UNDEF(0x0), FLOAT(7.166999816894531), UNDEF(0x0), FLOAT(-601.98779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.929999828338623), UNDEF(0x0), FLOAT(-34.42900085449219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.906999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00d', UNDEF(0x0), 'win04_off', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-1.7859997749328613), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-601.9248046875), UNDEF(0x0), FLOAT(313.9669189453125), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.599998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(151.7969970703125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35672), UNDEF(0x0), "Umm... I still don't totally get what's going on, but...", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(121), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35673), UNDEF(0x0), '...if possible, could you please not blow yourself up or', UNDEF(0x0), INT(10), UNDEF(0x0), 'anything like that?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.909000396728516), UNDEF(0x0), FLOAT(7.025999069213867), UNDEF(0x0), FLOAT(-601.824951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.006999969482422), UNDEF(0x0), FLOAT(-87.53097534179688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.097999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[110[autoE0]]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[11111110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[11111110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.129997253417969), UNDEF(0x0), FLOAT(7.604000091552734), UNDEF(0x0), FLOAT(-602.0439453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.352996826171875), UNDEF(0x0), FLOAT(-86.09100341796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1239995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.132999420166016), UNDEF(0x0), FLOAT(7.602998733520508), UNDEF(0x0), FLOAT(-602.077880859375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L[1#140w0[autoL0]]#G[0#140w2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35674), UNDEF(0x0), 'Good call. And you know what? Feel free to tell the', UNDEF(0x0), INT(10), UNDEF(0x0), 'intruders anything you want about us.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35675), UNDEF(0x0), "I'm sure a holo as smart as you should be able to", UNDEF(0x0), INT(10), UNDEF(0x0), 'haggle with those folks, no sweat.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.130996704101562), UNDEF(0x0), FLOAT(7.465999603271484), UNDEF(0x0), FLOAT(-603.246826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.472999572753906), UNDEF(0x0), FLOAT(-106.1309814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8929996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.053999900817871), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[1110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(7.2220001220703125), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35676), UNDEF(0x0), 'Considering how concerned you are for the safety of', UNDEF(0x0), INT(10), UNDEF(0x0), 'the professor...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35677), UNDEF(0x0), "...don't you think you should stick around until you're", UNDEF(0x0), INT(10), UNDEF(0x0), "able to confirm that she's safe and sound?", UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35678), UNDEF(0x0), 'Yup! You gotta take good care of yourself!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35679), UNDEF(0x0), 'Oh, and thanks for everything, Twoey!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.24899673461914), UNDEF(0x0), FLOAT(7.303998947143555), UNDEF(0x0), FLOAT(-602.10986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.086997985839844), UNDEF(0x0), FLOAT(-106.8909912109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9609999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.233997344970703), UNDEF(0x0), FLOAT(7.303998947143555), UNDEF(0x0), FLOAT(-602.158935546875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[1#120w0[autoE0]]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35680), UNDEF(0x0), 'Yeah, you really saved our butts. Now just leave the', UNDEF(0x0), INT(10), UNDEF(0x0), 'professor to us.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeBye', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35681), UNDEF(0x0), 'I had a bunch of fun with that test you gave us, by the', UNDEF(0x0), INT(10), UNDEF(0x0), 'way. Maybe we can play together again sometime!', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0059999991208314896), UNDEF(0x0), FLOAT(7.168998718261719), UNDEF(0x0), FLOAT(-605.474853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.68999481201172), UNDEF(0x0), FLOAT(163.011962890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1939992904663086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.04999542236328), UNDEF(0x0), FLOAT(167.3719482421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5669994354248047), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36148), UNDEF(0x0), '<C1>...Perhaps. Please be careful on the way out.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42104), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(42001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(40260), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_02

    CallFunction("EVENT_BEGIN", [INT(817)])
    CallFunction("camera_lookat", [FLOAT(-0.10799998044967651), FLOAT(7.216999053955078), FLOAT(-605.472900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(37.55999755859375), FLOAT(-153.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.109999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b07'])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(121), '', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8997', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#L_0#G[2]#M_2#B_0'])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win04_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win05_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-1.3309998512268066), FLOAT(6.427999496459961), FLOAT(-604.761962890625), FLOAT(129.001953125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-0.621999979019165), FLOAT(6.427999496459961), FLOAT(-604.725830078125), FLOAT(143.82196044921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.6769998073577881), FLOAT(6.428998947143555), FLOAT(-604.671875), FLOAT(223.552001953125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-0.19099998474121094), FLOAT(6.424999237060547), FLOAT(-603.89794921875), FLOAT(181.92596435546875)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(1.1549997329711914), FLOAT(6.428998947143555), FLOAT(-604.958984375), FLOAT(250.5159912109375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.003999998793005943), FLOAT(6.427999496459961), FLOAT(-604.548828125), FLOAT(180.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.12599998712539673), FLOAT(7.248998641967773), FLOAT(-605.48388671875), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(2.3809995651245117), FLOAT(3.0), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43301)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9340000152587891), FLOAT(7.89900016784668), FLOAT(-604.81298828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.959999084472656), FLOAT(66.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4739999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(121), '<#L_0#G[2]#M_2#B_0>', INT(11), INT(35663), 'Uma torre...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(35664), 'Então essa é a instalação principal, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.15799999237060547), FLOAT(7.232999801635742), FLOAT(-605.489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(34.239990234375), FLOAT(-166.15997314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8609998226165771), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.11299997568130493), FLOAT(7.229999542236328), FLOAT(-605.5), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(40601), 'EOS-2'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36144), '<C1>Sincronizei com sua busca de fragmentos e', INT(10), 'desativei temporariamente o filtro de ocultação.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36145), '<C1>Se vocês seguirem em direção à silhueta dela,', INT(10), 'chegarão ao seu destino.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.4429999589920044), FLOAT(7.651998519897461), FLOAT(-604.5419921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.479999542236328), FLOAT(-45.839996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.121999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(18), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(35665), 'Ah, droga! A Heiyue tá desviando de tudo que a LP joga', INT(10), 'neles!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(173), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(0.15099996328353882), FLOAT(7.150999069213867), FLOAT(-605.376953125), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(173), '<#E_8#M_2#B_0>', INT(11), INT(35666), 'Eu diria que temos só uns dez minutos antes que eles', INT(10), 'nos alcancem!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5379998683929443), FLOAT(8.130996704101562), FLOAT(-604.220947265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.9159998893737793), FLOAT(8.38399887084961), FLOAT(-603.406005859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5679998397827148), FLOAT(8.291000366210938), FLOAT(-604.1259765625), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(40082), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['m3300_door04', 'open1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.5), INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-22.05999755859375), FLOAT(7.796998977661133), FLOAT(-610.02099609375), FLOAT(0.3999999761581421)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvKintyoEnd'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-22.159996032714844), FLOAT(7.965000152587891), FLOAT(-609.919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.510000228881836), FLOAT(-112.78799438476562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.132999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.148998260498047), INT(20), INT(2), INT(-1)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36146), '<C1>À sua esquerda há uma rota de fuga. O falecido', INT(10), 'Gaspard Dillon a preparou para si mesmo em caso de', INT(10), 'emergência.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36147), '<C1>Ela levará vocês ao Distrito de Entretenimento.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.20999997854232788), FLOAT(8.03499984741211), FLOAT(-603.930908203125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.509998321533203), FLOAT(-29.347999572753906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(173)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(35667), 'Tem nossa gratidão. Acredito que já está na hora de', INT(10), 'nos retirarmos, senhoras e senhores!'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(18), INT(24), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(173), INT(24), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(121), INT(24), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(121), '#E_8#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(24), FLOAT(317.9749755859375), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(23), FLOAT(345.5819091796875), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_stop_turn", [INT(24)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-3.1459999084472656), FLOAT(6.0), FLOAT(-600.0908203125), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-0.1589999794960022), FLOAT(7.709999084472656), FLOAT(-604.510009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.769998550415039), FLOAT(41.05198669433594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5229997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(1.2019996643066406), FLOAT(6.429998397827148), FLOAT(-605.093017578125), FLOAT(263.85791015625)])
    CallFunction("chr_stop_turn", [INT(23)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-1.3129997253417969), FLOAT(6.0), FLOAT(-599.0029296875), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(173), FLOAT(329.81591796875), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-1.2679996490478516), FLOAT(6.428998947143555), FLOAT(-604.98486328125), FLOAT(60.555999755859375)])
    Command("Cmd_text_06", [INT(18), '<#L_7#G[2]#M_2#B_0>', INT(11), INT(35668), 'Pera, o Van não disse que foi lá que aquele CEO foi', INT(10), 'morto pela máfia...?'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_wait_turn", [INT(173)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(173), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(35669), 'O quê?! Isso significa que é mal-assombrado?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.17799997329711914), FLOAT(7.803998947143555), FLOAT(-604.929931640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.7699995040893555), FLOAT(-90.74798583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2360000610351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(18), '#E[G]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', INT(11), INT(35670), 'Não é hora pra isso, vocês duas! Fiquem perto!'])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(17), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(121), FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(121), INT(17), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvOdorokiEnd', INT(-1), FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.3999999761581421)])
    CallFunction("chr_turn_to", [INT(18), FLOAT(354.3709716796875), FLOAT(230.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    Command("Cmd_text_06", [INT(121), '<#E_8#M_2#B_0>', INT(11), INT(35671), 'P-Pode deixar!'])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-1.0980000495910645), FLOAT(6.0), FLOAT(-599.90380859375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-1.2539997100830078), FLOAT(6.0), FLOAT(-600.52880859375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_curve_reset", [INT(17)])
    CallFunction("chr_curve_add", [INT(17), FLOAT(-0.5230000019073486), FLOAT(6.424999237060547), FLOAT(-603.927978515625)])
    CallFunction("chr_curve_add", [INT(17), FLOAT(-0.7159998416900635), FLOAT(6.0), FLOAT(-602.137939453125)])
    CallFunction("chr_curve_add", [INT(17), FLOAT(-1.8969998359680176), FLOAT(6.0), FLOAT(-600.57080078125)])
    CallFunction("chr_curve_to", [INT(17), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(121), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(121), FLOAT(-1.5079998970031738), FLOAT(6.0), FLOAT(-601.7578125), multiply(FLOAT(4.0), FLOAT(1.0999999046325684)), INT(2), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-1.8220000267028809), FLOAT(7.411998748779297), FLOAT(-601.93896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.30999755859375), FLOAT(157.33197021484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3789997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win04_off', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-7.566999435424805), FLOAT(6.0), FLOAT(-601.724853515625), FLOAT(108.01498413085938)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-8.352996826171875), FLOAT(6.0), FLOAT(-603.1748046875), FLOAT(62.707000732421875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-9.17599868774414), FLOAT(6.0), FLOAT(-602.014892578125), FLOAT(136.08099365234375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-9.789997100830078), FLOAT(6.0), FLOAT(-603.162841796875), FLOAT(57.839996337890625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-8.273998260498047), FLOAT(6.0), FLOAT(-602.44189453125), FLOAT(74.56997680664062)])
    CallFunction("chr_look_chr", [INT(17), INT(121), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(121), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(121), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(121), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(121), INT(0)])
    CallFunction("chr_face", [INT(121), '#L_0#G[2]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-1.86899995803833), FLOAT(7.166999816894531), FLOAT(-601.98779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.929999828338623), FLOAT(-34.42900085449219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.906999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00d', 'win04_off', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-1.7859997749328613), FLOAT(6.0), FLOAT(-601.9248046875), FLOAT(313.9669189453125)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_fov", [FLOAT(19.599998474121094), INT(20), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(121), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(121), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(121), FLOAT(151.7969970703125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(121), '<#E[9]#M_2#B_0>', INT(11), INT(35672), 'Hmm... Eu ainda não entendi totalmente o que tá rolando, mas...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(121), '<#E_2#M_2#B_0>', INT(11), INT(35673), '...se possível, poderia por favor não se explodir nem', INT(10), 'nada do tipo?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-8.909000396728516), FLOAT(7.025999069213867), FLOAT(-601.824951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.006999969482422), FLOAT(-87.53097534179688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.097999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#L_0#G[2]#M_2#B_0'])
    CallFunction("EMO_PA", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(18), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_face", [INT(24), '#E[1]#M_0#B_0'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0999999046325684)])
    CallFunction("chr_face", [INT(173), '#E[110[autoE0]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("chr_face", [INT(17), '#E[110[autoE0]]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiRyote'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(173), '#E[11111110[autoE0]]#M_0#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(18), '#E[11111110[autoE0]]#M_0#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(18), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(-9.129997253417969), FLOAT(7.604000091552734), FLOAT(-602.0439453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.352996826171875), FLOAT(-86.09100341796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1239995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-9.132999420166016), FLOAT(7.602998733520508), FLOAT(-602.077880859375), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#L[1#140w0[autoL0]]#G[0#140w2]#M_0#B_0>', INT(11), INT(35674), 'Bem lembrado. E quer saber? Pode contar o que quiser', INT(10), 'pros intrusos sobre a gente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(35675), 'Tenho certeza que um holo esperto como você consegue', INT(10), 'negociar com aquele pessoal, sem problemas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-9.130996704101562), FLOAT(7.465999603271484), FLOAT(-603.246826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.472999572753906), FLOAT(-106.1309814453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8929996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.053999900817871), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(18), '#E[1110[autoE0]]#M_0#B_0'])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0), FLOAT(7.2220001220703125), FLOAT(-605.44580078125), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(35676), 'Considerando o quão preocupado você está com a segurança', INT(10), 'da professora...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(35677), '...não acha que devia ficar por aqui até conseguir', INT(10), 'confirmar que ela está sã e salva?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(35678), 'Isso aí! Você tem que se cuidar direitinho!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', INT(11), INT(35679), 'Ah, e obrigada por tudo, Twoey!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-8.24899673461914), FLOAT(7.303998947143555), FLOAT(-602.10986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.086997985839844), FLOAT(-106.8909912109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9609999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-8.233997344970703), FLOAT(7.303998947143555), FLOAT(-602.158935546875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(17), '<#E[1#120w0[autoE0]]#M_A#B_0>', INT(11), INT(35680), 'É, você salvou nossa pele mesmo. Agora deixe a', INT(10), 'professora com a gente.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvByeBye', INT(-1), INT(1), INT(64)])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_0#B_0>', INT(11), INT(35681), 'Eu me diverti muito com aquele teste que você nos deu,', INT(10), 'aliás. Talvez a gente possa brincar junto de novo qualquer hora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.0059999991208314896), FLOAT(7.168998718261719), FLOAT(-605.474853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.68999481201172), FLOAT(163.011962890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1939992904663086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.04999542236328), FLOAT(167.3719482421875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5669994354248047), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36148), '<C1>...Talvez. Por favor, tenham cuidado na saída.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(42104), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42001), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_stop_se", [INT(42104), INT(2)])
    CallFunction("sound_stop_se", [INT(42001), INT(2)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40260), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(4)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b0e5
    set_current_function("EV_03B_08_02_END")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-27.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-610.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.399999618530273), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_08_02_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-27.0), FLOAT(6.0), FLOAT(-610.0), FLOAT(270.0)])
    CallFunction("camera_rotate", [FLOAT(5.399999618530273), FLOAT(270.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3b15d
    set_current_function("EV_03B_10_01")
    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(820), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.2719993591308594), UNDEF(0x0), FLOAT(7.798999786376953), UNDEF(0x0), FLOAT(-600.885986328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.660999298095703), UNDEF(0x0), FLOAT(8.62399673461914), UNDEF(0x0), FLOAT(-595.822998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), 'chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8997', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(20), UNDEF(0x0), 'equ0310_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), INT(20), UNDEF(0x0), 'Megane_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40451), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40456), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40457), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40454), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40458), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40459), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40460), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40461), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40452), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleYasume', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40453), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleYasume', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00b', UNDEF(0x0), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on2_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(-1.190000057220459), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-602.243896484375), UNDEF(0x0), FLOAT(159.32098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.008999999612569809), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.704833984375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(-0.9449999332427979), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-601.426025390625), UNDEF(0x0), FLOAT(159.32098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(-1.8899998664855957), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-601.7939453125), UNDEF(0x0), FLOAT(159.32098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40454), UNDEF(0x0), FLOAT(-20.300994873046875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-609.143798828125), UNDEF(0x0), FLOAT(254.64697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), FLOAT(-21.290000915527344), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-611.3759765625), UNDEF(0x0), FLOAT(270.617919921875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40456), UNDEF(0x0), FLOAT(-21.25799560546875), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-608.783935546875), UNDEF(0x0), FLOAT(244.33697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40457), UNDEF(0x0), FLOAT(-20.751998901367188), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-610.057861328125), UNDEF(0x0), FLOAT(263.990966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40458), UNDEF(0x0), FLOAT(-9.562999725341797), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-604.495849609375), UNDEF(0x0), FLOAT(98.39398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40459), UNDEF(0x0), FLOAT(-7.3489990234375), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(-603.44482421875), UNDEF(0x0), FLOAT(197.60198974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40460), UNDEF(0x0), FLOAT(-2.2360000610351562), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-606.221923828125), UNDEF(0x0), FLOAT(255.30999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40461), UNDEF(0x0), FLOAT(0.8239998817443848), UNDEF(0x0), FLOAT(6.428998947143555), UNDEF(0x0), FLOAT(-604.767822265625), UNDEF(0x0), FLOAT(194.54095458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.2089996337890625), UNDEF(0x0), FLOAT(-605.452880859375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.2089996337890625), UNDEF(0x0), FLOAT(-605.452880859375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.2089996337890625), UNDEF(0x0), FLOAT(-605.452880859375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.2089996337890625), UNDEF(0x0), FLOAT(-605.452880859375), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3219999074935913), UNDEF(0x0), FLOAT(7.215000152587891), UNDEF(0x0), FLOAT(-603.822998046875), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(43301), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4018), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.121994018554688), UNDEF(0x0), FLOAT(7.130998611450195), UNDEF(0x0), FLOAT(-611.11181640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.390998840332031), UNDEF(0x0), FLOAT(-39.89898681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.76200008392334), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.343994140625), UNDEF(0x0), FLOAT(7.137998580932617), UNDEF(0x0), FLOAT(-611.298828125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40455), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquat', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40455), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.12099999189376831), UNDEF(0x0), FLOAT(7.858999252319336), UNDEF(0x0), FLOAT(-604.666015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.644996643066406), UNDEF(0x0), FLOAT(37.032989501953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8139996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1679999828338623), UNDEF(0x0), FLOAT(7.85999870300293), UNDEF(0x0), FLOAT(-604.701904296875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40451), UNDEF(0x0), 'Heiyue Member', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40451), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35696), UNDEF(0x0), "What is this system's true purpose? And where is the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Alter Core being housed?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = ['e39obj00c', UNDEF(0x0), 'on4_k', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'EOS-2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36149), UNDEF(0x0), "<C1>I'm afraid I do not understand the intent of your", UNDEF(0x0), INT(10), UNDEF(0x0), 'question.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(-605.44580078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.274993896484375), UNDEF(0x0), FLOAT(153.1529541015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5769996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7729997634887695), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36150), UNDEF(0x0), "<C1>However, I feel it apt to inform you that this system's", UNDEF(0x0), INT(10), UNDEF(0x0), 'settings are extremely delicate.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36151), UNDEF(0x0), '<C1>As it utilizes shard code, an attempt to physically', UNDEF(0x0), INT(10), UNDEF(0x0), 'extricate information may result in unforeseen', UNDEF(0x0), INT(10), UNDEF(0x0), 'consequences.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9859998226165771), UNDEF(0x0), FLOAT(7.216999053955078), UNDEF(0x0), FLOAT(-602.14501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.394998550415039), UNDEF(0x0), FLOAT(-12.766998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6669998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0850000381469727), UNDEF(0x0), FLOAT(7.222999572753906), UNDEF(0x0), FLOAT(-602.166015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35697), UNDEF(0x0), 'They really did us in here, huh? But I guess I', UNDEF(0x0), INT(10), UNDEF(0x0), "should've expected as much from the Fifth and the", UNDEF(0x0), INT(10), UNDEF(0x0), 'head of the Ironbloods.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), INT(131), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), INT(131), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), 'Lu Family Xiongshou', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40452), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35698), UNDEF(0x0), 'Shall we have our team pursue them, my lady?', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), 'Lee Family Xiongshou', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40453), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35699), UNDEF(0x0), 'He may be a Dominion, but if we can manage to', UNDEF(0x0), INT(10), UNDEF(0x0), 'overwhelm him with our strength, suppressing him', UNDEF(0x0), INT(10), UNDEF(0x0), 'should present little issue.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40453), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35700), UNDEF(0x0), 'True...', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(131), UNDEF(0x0), INT(40453), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.185999870300293), UNDEF(0x0), FLOAT(7.411998748779297), UNDEF(0x0), FLOAT(-602.265869140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.71500015258789), UNDEF(0x0), FLOAT(82.11297607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9089999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0909996032714844), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(131), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35701), UNDEF(0x0), 'But I think a decision like that would be better left to', UNDEF(0x0), INT(10), UNDEF(0x0), 'Her Highness.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(131), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(35702), UNDEF(0x0), "Plus, we're more suited to stealing the spotlight at the", UNDEF(0x0), INT(10), UNDEF(0x0), 'climax.', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_10_01

    CallFunction("EVENT_BEGIN", [INT(820)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.2719993591308594), FLOAT(7.798999786376953), FLOAT(-600.885986328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.660999298095703), FLOAT(8.62399673461914), FLOAT(-595.822998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(131), '', '', INT(0)])
    CallFunction("chr_create", [INT(40451), 'chr0795', '', INT(0)])
    CallFunction("chr_create", [INT(40452), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40453), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40454), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40455), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40456), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40457), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40458), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40459), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40460), 'chr0800', '', INT(0)])
    CallFunction("chr_create", [INT(40461), 'chr0802', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8997', '', INT(0)])
    CallFunction("chr_attach_load_model", [INT(40451), INT(20), 'equ0310_c02', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(131), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40451), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40452), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40453), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40454), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40455), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40456), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40457), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40458), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40459), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40460), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40461), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40601), INT(2)])
    CallFunction("chr_detach_obj", [INT(40451), INT(20)])
    CallFunction("chr_attach_obj", [INT(40451), INT(20), 'Megane_Point', 'hold'])
    Command("SetAnimation", [INT(40451), INT(2), 'AniEvTekosiLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvTekosiLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40456), INT(2), 'AniEvSquatLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40457), INT(2), 'AniEvSianLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40454), INT(2), 'AniEvUdegumiLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40458), INT(2), 'AniEvSquatLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40459), INT(2), 'AniEvTekosiLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40460), INT(2), 'AniEvSianLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40461), INT(2), 'AniEvSquatLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40452), INT(2), 'AniMobIdleYasume', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(40453), INT(2), 'AniMobIdleYasume', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvUdegumiFLoop', INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(131), '#E_2#M_2#B_0'])
    CallFunction("map_obj_play_animeclip", ['e39obj00b', 'loop', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on2_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(131), FLOAT(-1.190000057220459), FLOAT(6.0), FLOAT(-602.243896484375), FLOAT(159.32098388671875)])
    CallFunction("chr_set_pos", [INT(40451), FLOAT(0.008999999612569809), FLOAT(6.428998947143555), FLOAT(-604.704833984375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40452), FLOAT(-0.9449999332427979), FLOAT(6.0), FLOAT(-601.426025390625), FLOAT(159.32098388671875)])
    CallFunction("chr_set_pos", [INT(40453), FLOAT(-1.8899998664855957), FLOAT(6.0), FLOAT(-601.7939453125), FLOAT(159.32098388671875)])
    CallFunction("chr_set_pos", [INT(40454), FLOAT(-20.300994873046875), FLOAT(6.0), FLOAT(-609.143798828125), FLOAT(254.64697265625)])
    CallFunction("chr_set_pos", [INT(40455), FLOAT(-21.290000915527344), FLOAT(6.0), FLOAT(-611.3759765625), FLOAT(270.617919921875)])
    CallFunction("chr_set_pos", [INT(40456), FLOAT(-21.25799560546875), FLOAT(6.0), FLOAT(-608.783935546875), FLOAT(244.33697509765625)])
    CallFunction("chr_set_pos", [INT(40457), FLOAT(-20.751998901367188), FLOAT(6.0), FLOAT(-610.057861328125), FLOAT(263.990966796875)])
    CallFunction("chr_set_pos", [INT(40458), FLOAT(-9.562999725341797), FLOAT(6.0), FLOAT(-604.495849609375), FLOAT(98.39398193359375)])
    CallFunction("chr_set_pos", [INT(40459), FLOAT(-7.3489990234375), FLOAT(6.0), FLOAT(-603.44482421875), FLOAT(197.60198974609375)])
    CallFunction("chr_set_pos", [INT(40460), FLOAT(-2.2360000610351562), FLOAT(6.428998947143555), FLOAT(-606.221923828125), FLOAT(255.30999755859375)])
    CallFunction("chr_set_pos", [INT(40461), FLOAT(0.8239998817443848), FLOAT(6.428998947143555), FLOAT(-604.767822265625), FLOAT(194.54095458984375)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(131), FLOAT(0.0), FLOAT(7.2089996337890625), FLOAT(-605.452880859375), INT(0)])
    CallFunction("chr_look_pos", [INT(40451), FLOAT(0.0), FLOAT(7.2089996337890625), FLOAT(-605.452880859375), INT(0)])
    CallFunction("chr_look_pos", [INT(40452), FLOAT(0.0), FLOAT(7.2089996337890625), FLOAT(-605.452880859375), INT(0)])
    CallFunction("chr_look_pos", [INT(40453), FLOAT(0.0), FLOAT(7.2089996337890625), FLOAT(-605.452880859375), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.3219999074935913), FLOAT(7.215000152587891), FLOAT(-603.822998046875), INT(5), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(43301)])
    CallFunction("SOUND_PLAY_BGM", [INT(4018), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.121994018554688), FLOAT(7.130998611450195), FLOAT(-611.11181640625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.390998840332031), FLOAT(-39.89898681640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.76200008392334), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-21.343994140625), FLOAT(7.137998580932617), FLOAT(-611.298828125), FLOAT(6.0), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(40455), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(40455), INT(2), 'AniEvSquat', FLOAT(0.3999999761581421), FLOAT(1.0)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(40455), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.12099999189376831), FLOAT(7.858999252319336), FLOAT(-604.666015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.644996643066406), FLOAT(37.032989501953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8139996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.1679999828338623), FLOAT(7.85999870300293), FLOAT(-604.701904296875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_display_name", [INT(40451), 'Membro da Heiyue'])
    Command("Cmd_text_06", [INT(40451), '<#E_2#M_2#B_0>', INT(11), INT(35696), 'Qual é o verdadeiro propósito deste sistema? E onde o', INT(10), 'Alter Core está abrigado?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("map_obj_play_animeclip", ['e39obj00c', 'on4_k', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_display_name", [INT(40601), 'EOS-2'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36149), '<C1>Receio não entender a intenção da sua', INT(10), 'pergunta.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.004999998956918716), FLOAT(7.191999435424805), FLOAT(-605.44580078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(42.274993896484375), FLOAT(153.1529541015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5769996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7729997634887695), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36150), '<C1>No entanto, acho apropriado informar que as configurações', INT(10), 'deste sistema são extremamente delicadas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(36151), '<C1>Como ele utiliza código de fragmento, tentar extrair', INT(10), 'informações fisicamente pode resultar em consequências', INT(10), 'imprevistas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.9859998226165771), FLOAT(7.216999053955078), FLOAT(-602.14501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.394998550415039), FLOAT(-12.766998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6669998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.0850000381469727), FLOAT(7.222999572753906), FLOAT(-602.166015625), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvUdegumiFEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(131), '<#E_8#M_0#B_0>', INT(11), INT(35697), 'Eles pegaram a gente de jeito, hein? Mas acho que eu', INT(10), 'devia esperar isso do Quinto e do', INT(10), 'chefe dos Ironbloods.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(40452), INT(131), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(40453), INT(131), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_display_name", [INT(40452), 'Xiongshou da Família Lu'])
    Command("Cmd_text_06", [INT(40452), '<#E_0#M_0#B_0>', INT(11), INT(35698), 'Devemos mandar nossa equipe persegui-los, milady?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40452), ''])
    CallFunction("chr_set_display_name", [INT(40453), 'Xiongshou da Família Lee'])
    Command("Cmd_text_06", [INT(40453), '<#E_0#M_0#B_0>', INT(11), INT(35699), 'Ele pode ser um Dominion, mas se conseguirmos', INT(10), 'sobrecarregá-lo com nossa força, suprimi-lo', INT(10), 'não deve ser problema.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40453), ''])
    Command("Cmd_text_06", [INT(131), '<#E[1]#M_2#B_0>', INT(11), INT(35700), 'Verdade...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(131), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(131), INT(40453), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-1.185999870300293), FLOAT(7.411998748779297), FLOAT(-602.265869140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.71500015258789), FLOAT(82.11297607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9089999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0909996032714844), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(131), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(131), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(35701), 'Mas acho que uma decisão dessas seria melhor deixar para', INT(10), 'Sua Alteza.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(131), '<#E_2#M_0#B_0>', INT(11), INT(35702), 'Além disso, a gente serve mais pra roubar a cena no', INT(10), 'clímax.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c7a1
    set_current_function("EV_03B_10_01_END")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_10_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c7c5
    set_current_function("ST_Elevator")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(9050), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

#Instructions ST_Elevator

    CallFunction("ST_PLAY", [INT(9050), FLOAT(180.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c7ef
    set_current_function("ST_Back_InnerMost")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(9051), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

#Instructions ST_Back_InnerMost

    CallFunction("ST_PLAY", [INT(9051), FLOAT(270.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c819
    set_current_function("LP_Aurora_Aeon")
    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Start Hacking', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Not Yet', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(103), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Aurora_Aeon

    CallFunction("LP_BEGIN", [])
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Iniciar Hackeamento', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Ainda Não', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_68", LoadResult(0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("HACKING_START", [INT(103), INT(1), INT(0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_69")

    CallFunction("LP_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x3c979
    set_current_function("MP_SPOT_206")
    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3707), UNDEF(0x0)],
    )

#Instructions MP_SPOT_206

    CallFunction("set_flag", [INT(3707)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c997
    set_current_function("AV_03B_0003")
    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0003', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(421), UNDEF(0x0)],
    )

#Instructions AV_03B_0003

    CallFunction("map_event_box_set_enable", ['AV_03B_0003', INT(0)])
    CallFunction("avoice_play", [INT(421), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3c9d6
    set_current_function("AV_03B_0004")
    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0004', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(422), UNDEF(0x0)],
    )

#Instructions AV_03B_0004

    CallFunction("map_event_box_set_enable", ['AV_03B_0004', INT(0)])
    CallFunction("avoice_play", [INT(422), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ca15
    set_current_function("AV_03B_0005")
    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0005', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(423), UNDEF(0x0)],
    )

#Instructions AV_03B_0005

    CallFunction("map_event_box_set_enable", ['AV_03B_0005', INT(0)])
    CallFunction("avoice_play", [INT(423), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3ca54
    set_current_function("AV_03B_0026")
    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = ['AV_03B_0026', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(527), UNDEF(0x0)],
    )

#Instructions AV_03B_0026

    CallFunction("map_event_box_set_enable", ['AV_03B_0026', INT(0)])
    CallFunction("avoice_play", [INT(527), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()