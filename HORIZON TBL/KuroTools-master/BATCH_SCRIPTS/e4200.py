from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e4200",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_AROUND_L",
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
	name= "DOF_OFF",
	input_args  = [],
	output_args = [],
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
	name= "EFFECT_PLAY_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(3)],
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
	name= "EMO_HIYAASE",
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
	name= "EV_03A_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03A_01_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_16_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_16_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_17_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03B_17_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_05",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_05_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_ALBA_LASER",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_ALBA_MISSILE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_ALL_ENEMY_PLAY_EFF",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_ALL_ENEMY_STOP_EFF",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_ENEMY_STOP_EFF",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_FAR_BTL",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_FAR_LASER",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_GUNSHIP_GUN",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_13_14_JOINT_ROT",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "LPST_setting",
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
	name= "MAPOBJ_ENABLE",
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
	name= "OBJ_SET_POS",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "camera_follow_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_follow_chr_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_follow_chr_reset",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "chr_set_joint_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_joint_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "effect_set_speed",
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
	name= "global_work",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_change_env",
	input_args  = [UNDEF(0x1)],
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
	name= "map_group_set_noload",
	input_args  = [UNDEF(0x2)],
	output_args = [],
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
	name= "map_set_wind_force",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "mes_effect_close_wait",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_effect_coordinate",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), FLOAT(2.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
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
	name= "screen_blur_end",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "screen_blur_set_radial",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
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
	name= "screen_dof_set_focus_chr",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), INT(3)],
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
	name= "set_game_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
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
	name= "sound_set_se_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "ui_close_wait_calender",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_calender",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
#original file addr: 0x26f0c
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
#original file addr: 0x26f1e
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
#original file addr: 0x26f39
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
#original file addr: 0x26f4f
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
#original file addr: 0x26f79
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
#original file addr: 0x26f9e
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
#original file addr: 0x26fb9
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
#original file addr: 0x26fd4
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
#original file addr: 0x26ff9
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
#original file addr: 0x27019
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
#original file addr: 0x27043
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
#original file addr: 0x2705e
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
#original file addr: 0x27092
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
#original file addr: 0x270bc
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
#original file addr: 0x270d2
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
#original file addr: 0x270ed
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
#original file addr: 0x2710d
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
#original file addr: 0x27137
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
#original file addr: 0x2714d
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
#original file addr: 0x27172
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
#original file addr: 0x27197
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
#original file addr: 0x271bc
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
#original file addr: 0x271e6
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
#original file addr: 0x27215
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
#original file addr: 0x27244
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
#original file addr: 0x27273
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
#original file addr: 0x27298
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
#original file addr: 0x272bd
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
#original file addr: 0x272d8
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
#original file addr: 0x272ee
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
#original file addr: 0x27313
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
#original file addr: 0x27338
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
#original file addr: 0x2734e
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
#original file addr: 0x2735b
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
#original file addr: 0x2737b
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
#original file addr: 0x273b4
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
#original file addr: 0x273cf
    set_current_function("sound_set_se_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_se_volume

    Command("Cmd_sound_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x273ef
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
#original file addr: 0x27401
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
#original file addr: 0x27417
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
#original file addr: 0x27424
    set_current_function("set_game_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_game_speed

    Command("Cmd_system_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27449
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
#original file addr: 0x27460
    set_current_function("map_change_env")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_change_env

    Command("Cmd_map_0A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27476
    set_current_function("map_set_wind_force")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_wind_force

    Command("Cmd_map_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27491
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
#original file addr: 0x274ac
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
#original file addr: 0x274c7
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
#original file addr: 0x274ec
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
#original file addr: 0x27511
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
#original file addr: 0x27527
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
#original file addr: 0x2753d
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
#original file addr: 0x27558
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
#original file addr: 0x2757d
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
#original file addr: 0x2759d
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
#original file addr: 0x275bd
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
#original file addr: 0x275dd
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
#original file addr: 0x275f3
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
#original file addr: 0x27618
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
#original file addr: 0x2763d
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
#original file addr: 0x27658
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
#original file addr: 0x27673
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
#original file addr: 0x27689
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
#original file addr: 0x276a4
    set_current_function("chr_set_joint_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(131), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_pos

    Command("Cmd_characters_83", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x276dd
    set_current_function("chr_set_joint_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(132), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_rot

    Command("Cmd_characters_84", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27716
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
#original file addr: 0x2774a
    set_current_function("EMO_PA")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27789
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x277c8
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27807
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27846
    set_current_function("EMO_WBIKKURI")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WBIKKURI

    CallFunction("chr_show_emotion", [INT(30), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27885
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
#original file addr: 0x278b4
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
#original file addr: 0x278d4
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
#original file addr: 0x278fe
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
#original file addr: 0x27919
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
#original file addr: 0x2794d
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
#original file addr: 0x2798b
    set_current_function("camera_follow_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr

    Command("Cmd_camera_20", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x279ba
    set_current_function("camera_follow_chr_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_reset

    Command("Cmd_camera_21", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x279d0
    set_current_function("camera_follow_chr_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_follow_chr_offset

    Command("Cmd_camera_22", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x279ff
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
#original file addr: 0x27a1e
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
#original file addr: 0x27a36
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
#original file addr: 0x27a5a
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
#original file addr: 0x27a67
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
#original file addr: 0x27a74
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
#original file addr: 0x27a94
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
#original file addr: 0x27aa1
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
#original file addr: 0x27ab7
    set_current_function("mes_effect_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_effect_coordinate

    Command("Cmd_text_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27ad7
    set_current_function("mes_effect_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

#Instructions mes_effect_close_wait

    Command("Cmd_text_0F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27ae4
    set_current_function("mes_set_auto")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_auto

    Command("Cmd_text_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27afa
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
#original file addr: 0x27b1f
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
#original file addr: 0x27b4e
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
#original file addr: 0x27b73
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
#original file addr: 0x27bbb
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
#original file addr: 0x27c12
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
#original file addr: 0x27c69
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
#original file addr: 0x27c93
    set_current_function("effect_set_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_speed

    Command("Cmd_unknown_5_1E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27cbd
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
#original file addr: 0x27cd8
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
#original file addr: 0x27d0c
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
#original file addr: 0x27d4c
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
#original file addr: 0x27d80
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
#original file addr: 0x27d96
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
#original file addr: 0x27dac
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
#original file addr: 0x27dd1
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
#original file addr: 0x27dfb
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
#original file addr: 0x27e25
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
#original file addr: 0x27e63
    set_current_function("screen_blur_set_radial")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_radial

    Command("Cmd_unknown_8_02", [LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_15", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27ebf
    set_current_function("screen_blur_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_end

    Command("Cmd_unknown_8_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27eda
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
#original file addr: 0x27ef0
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
#original file addr: 0x27f10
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
#original file addr: 0x27f2b
    set_current_function("screen_dof_set_focus_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_chr

    Command("Cmd_unknown_8_08", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27f64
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
#original file addr: 0x27f89
    set_current_function("ui_open_calender")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_calender

    Command("Cmd_ui_05", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27fc3
    set_current_function("ui_close_wait_calender")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

#Instructions ui_close_wait_calender

    Command("Cmd_ui_06", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27fd0
    set_current_function("CROSS_FADE")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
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
#original file addr: 0x28010
    set_current_function("DOF_ON")
    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 141,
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
#original file addr: 0x280be
    set_current_function("DOF_OFF")
    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions DOF_OFF

    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x280dc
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
#original file addr: 0x28112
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
#original file addr: 0x28148
    set_current_function("CHR_HEAD_AROUND_L")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_look_dir_AroundL', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_AROUND_L

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_look_dir_AroundL', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2817e
    set_current_function("CHR_SHOW")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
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
#original file addr: 0x281bd
    set_current_function("CHR_ERASE")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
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
#original file addr: 0x281fc
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2823e
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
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
#original file addr: 0x28329
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28359
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2837e
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x283a3
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_3')

    Label("Loc_5")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_3")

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
#original file addr: 0x285fd
    set_current_function("OBJ_SET_POS")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions OBJ_SET_POS

    CallFunction("map_obj_set_pos", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    CallFunction("map_obj_set_rot", [LoadVar("PARAM_4"), INT(0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28650
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 100,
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
#original file addr: 0x286e7
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EFFECT_PLAY_CHR

    CallFunction("effect_play", [LoadVar("PARAM_15"), LoadVar("PARAM_14"), LoadVar("PARAM_13"), INT(0), LoadVar("PARAM_2"), INT(-1)])
    CallFunction("effect_set_transform_chr", [LoadVar("PARAM_15"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_16", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28776
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 105,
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
#original file addr: 0x287f6
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x287ff
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_6", isfalse(LoadResult(0)))

    Label("Loc_6")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28852
    set_current_function("LPST_setting")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_7", LoadResult(0))

    Label("Loc_7")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28877
    set_current_function("OBJECT_setting")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(32316), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(32316), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = ['EV_ship_mel', UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_group_set_noload", ['EV_ship_mel'])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_8", LoadResult(0))
    CallFunction("global_work", [INT(12)])
    AssignVar("VAR_0", equal(LoadResult(0), INT(17)))
    CallFunction("flag", [INT(32316)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("map_group_reset_noload", ['EV_ship_mel'])

    Label("Loc_8")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28902
    set_current_function("EV_03A_01_01")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(702), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5920000076293945), UNDEF(0x0), FLOAT(11.659000396728516), UNDEF(0x0), FLOAT(-24.652999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.315998077392578), UNDEF(0x0), FLOAT(-30.6719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(93.97000122070312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane000', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'test', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37359), UNDEF(0x0), "By that night, it had been a day since we'd left", UNDEF(0x0), INT(10), UNDEF(0x0), "Basel aboard Elsaim's airship, the Haurvatat.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(13), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37360), UNDEF(0x0), 'While doing our best to avoid the surveillance of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Republican Army and the CID, we got in touch with', UNDEF(0x0), INT(10), UNDEF(0x0), 'our various allies.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.779998779296875), UNDEF(0x0), FLOAT(14.578998565673828), UNDEF(0x0), FLOAT(-13.233997344970703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.724998474121094), UNDEF(0x0), FLOAT(2.788999557495117), UNDEF(0x0), FLOAT(-46.95599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.4329986572265625), UNDEF(0x0), FLOAT(5.966999053955078), UNDEF(0x0), FLOAT(25.542999267578125), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.868999481201172), UNDEF(0x0), FLOAT(2.6539993286132812), UNDEF(0x0), FLOAT(52.72698974609375), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5034), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03A_01_01

    CallFunction("EVENT_BEGIN", [INT(702)])
    CallFunction("camera_lookat", [FLOAT(1.5920000076293945), FLOAT(11.659000396728516), FLOAT(-24.652999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.315998077392578), FLOAT(-30.6719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(93.97000122070312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(40551), 'vplane000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("map_change_env", [INT(3)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(8), INT(16))])
    CallFunction("chr_play_animeclip", [INT(40551), 'test', INT(0), INT(1), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(180.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), '<#E_0#M_0#B_0>', INT(11), INT(37359), 'Naquela noite, já fazia um dia desde que deixamos', INT(10), 'Basel a bordo da aeronave de Elsaim, a Haurvatat.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(13), '<#E_0#M_0#B_0>', INT(11), INT(37360), 'Enquanto fazíamos o melhor pra evitar a vigilância do', INT(10), 'Exército Republicano e da CID, entramos em contato com', INT(10), 'nossos vários aliados.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.779998779296875), FLOAT(14.578998565673828), FLOAT(-13.233997344970703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(17.724998474121094), FLOAT(2.788999557495117), FLOAT(-46.95599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(42.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.4329986572265625), FLOAT(5.966999053955078), FLOAT(25.542999267578125), INT(8), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(14.868999481201172), FLOAT(2.6539993286132812), FLOAT(52.72698974609375), INT(8), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42119), FLOAT(-6.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5034), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("DOF_ON", [INT(80), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunction("sound_stop_se", [INT(42119), INT(2)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28e7f
    set_current_function("EV_03A_01_01_END")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03A_01_01_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x28ea3
    set_current_function("EV_03B_16_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(840), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.746999740600586), UNDEF(0x0), FLOAT(54.76300048828125), UNDEF(0x0), FLOAT(-7.8339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.199996948242188), UNDEF(0x0), FLOAT(179.9599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3289995193481445), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_3b14', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_3b14_01', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'vis3_0032', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_3b15', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter03b__39', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/ryu08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/evrid_000', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane060', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55280', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDesk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[2]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'fly', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(7.69999885559082), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(-10.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40551), UNDEF(0x0), FLOAT(-7.69999885559082), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(-10.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(2.285999298095703), UNDEF(0x0), FLOAT(-1.489999771118164), UNDEF(0x0), FLOAT(-12.801998138427734), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.489999771118164), UNDEF(0x0), FLOAT(-14.5), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['e45isu02', UNDEF(0x0), FLOAT(2.297999382019043), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(-12.864997863769531), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.7139999866485596), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.7139999866485596), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.5249998569488525), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.5249998569488525), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2496), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 11th, 9:30PM', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'Calvard Republic,', UNDEF(0x0), INT(10), UNDEF(0x0), 'Somewhere in the Sky', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6129999160766602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.4289999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1879997253417969), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(106.25198364257812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0429999977350235), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.4339998960494995), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.59999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['moon_Night2', UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), "Young Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37901), UNDEF(0x0), "<C1>Exiting the Republic's Third Fleet airspace...", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37902), UNDEF(0x0), '<C1>Disengaging stealth shards.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.230998992919922), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-4.672998428344727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.608997344970703), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.887996673583984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.268999099731445), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-4.61199951171875), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.048999786376953), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.51199722290039), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.817998886108398), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.4600000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.031000137329102), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.45699691772461), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.979999542236328), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(3.927999496459961), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.990999221801758), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.954998016357422), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2039999961853027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-12.716999053955078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.870998382568359), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.641998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.111000061035156), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.842987060546875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'Septian Church, Gralsritter', UNDEF(0x0), INT(10), UNDEF(0x0), 'New Airship, Merkabah II Unit 5', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), "Young Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37903), UNDEF(0x0), '<C1>Decrypting unofficial code from the Papal Guard.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Assembling wide-range clairvoyance network.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42119), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42177), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['moon_Night2', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4679999351501465), UNDEF(0x0), FLOAT(0.4509999752044678), UNDEF(0x0), FLOAT(-10.829998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.12799835205078), UNDEF(0x0), FLOAT(-18.207000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.178999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4389991760253906), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42019), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42068), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37904), UNDEF(0x0), "Dealing with them's gonna be a real pain in the rear.", UNDEF(0x0), INT(10), UNDEF(0x0), 'But whether we like it or not, we have to cooperate.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[#70s32]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37905), UNDEF(0x0), "We'll need to keep clear of the military, by the way.", UNDEF(0x0), INT(10), UNDEF(0x0), "I know we've got that whole nonintervention thing", UNDEF(0x0), INT(10), UNDEF(0x0), "with the CID, but it's best to be safe.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.5460000038146973), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4029998779296875), UNDEF(0x0), FLOAT(-0.2749999761581421), UNDEF(0x0), FLOAT(-12.250999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.6579999923706055), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37906), UNDEF(0x0), 'Understood, Father Kevin.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37907), UNDEF(0x0), 'Expanding stealth shards to match trajectory and', UNDEF(0x0), INT(10), UNDEF(0x0), 'speed of both aerial forces and ground divisions.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.9649996757507324), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.4119997024536133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.055999755859375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[#70s10]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37908), UNDEF(0x0), 'I see. So this ship is compatible with some of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'latest technology. Specifically the most up-to-date', UNDEF(0x0), INT(10), UNDEF(0x0), 'Epstein terminals and Xipha models.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9#100w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37909), UNDEF(0x0), "Didn't realize you were so high up the food chain.", UNDEF(0x0), INT(10), UNDEF(0x0), 'I mean, I knew you were a Dominion, but...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#70s98]#M_A#B[#70s07]', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[#70s98]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37910), UNDEF(0x0), "Yeah. Think it's only just hitting me what a big shot", UNDEF(0x0), INT(10), UNDEF(0x0), 'you are.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.1989994049072266), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.24899959564209), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.191999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.35099995136260986), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37911), UNDEF(0x0), 'Hah. Yeah, well, here it is: testament to my high', UNDEF(0x0), INT(10), UNDEF(0x0), "standing, the Merkabah. The Dominions' personal", UNDEF(0x0), INT(10), UNDEF(0x0), 'airships that work in tandem with our Stigmas.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37912), UNDEF(0x0), 'Kinda sad to leave behind all the memories I made', UNDEF(0x0), INT(10), UNDEF(0x0), "with the old ship, but we've been asked to make the", UNDEF(0x0), INT(10), UNDEF(0x0), 'switch to these shiny new ones.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37913), UNDEF(0x0), 'That said, this is only the trial model. Just got', UNDEF(0x0), INT(10), UNDEF(0x0), "rolled out, too, so we're kinda taking it for a", UNDEF(0x0), INT(10), UNDEF(0x0), 'test run right now.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.681999683380127), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(3.057999610900879), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.8909997940063477), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37914), UNDEF(0x0), 'The originals were so adorable, though.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Kind of reminded me of big slippers.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37915), UNDEF(0x0), 'Slippers, huh? Well, if you ask me, I think this new', UNDEF(0x0), INT(10), UNDEF(0x0), "design's cool just the way it is.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37916), UNDEF(0x0), 'Cool or not, I think we have more important matters', UNDEF(0x0), INT(10), UNDEF(0x0), 'to consider.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.184999465942383), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.897998809814453), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8129997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37917), UNDEF(0x0), '...Like how much this thing could sell for. Maybe you', UNDEF(0x0), INT(10), UNDEF(0x0), 'could give us an estimate, LP?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2129993438720703), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.017999649047852), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0460000038146973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37918), UNDEF(0x0), 'Hmm... With all the new tech, and the alloys', UNDEF(0x0), INT(10), UNDEF(0x0), "used on the hull—I'd put the construction cost", UNDEF(0x0), INT(10), UNDEF(0x0), 'at approximately five billion mira.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37919), UNDEF(0x0), 'And if you include the engine, which is likely an', UNDEF(0x0), INT(10), UNDEF(0x0), 'artifact of some sort—', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.13700008392334), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.377998352050781), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0349998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_7#G[7]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37920), UNDEF(0x0), 'Whoa, whoa, whoa! No need for the in-depth', UNDEF(0x0), INT(10), UNDEF(0x0), 'analysis, thank you!', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37921), UNDEF(0x0), "And where'd you even hear about that anyway?!", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#L[#70s10[autoE0]]#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37922), UNDEF(0x0), 'Well, the church has been using artifacts as engines', UNDEF(0x0), INT(10), UNDEF(0x0), 'since before the orbal airship was developed, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37923), UNDEF(0x0), 'I only came to the most probable conclusion.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.596999168395996), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.02199935913086), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1659998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37924), UNDEF(0x0), "You know, I find it rather interesting that they'd", UNDEF(0x0), INT(10), UNDEF(0x0), 'assign you a test model so soon.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37925), UNDEF(0x0), 'It speaks to how seriously the church—or rather, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Lady Saint—is taking this matter.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.346999168395996), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.421998977661133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7649998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8359999656677246), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[#70s98]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37926), UNDEF(0x0), 'You mean...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37927), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.4729995727539062), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6180000305175781), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1499996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.471999168395996), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Still can't believe how important she is to the", UNDEF(0x0), INT(10), UNDEF(0x0), 'church...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M[0]#B[7]>', UNDEF(0x0), '(...Man. And I really liked that basketball movie,', UNDEF(0x0), INT(10), UNDEF(0x0), 'too...)', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.24899959564209), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.821998596191406), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8849997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0><KR>', UNDEF(0x0), 'Oh! That reminds me, actually—I think she was the', UNDEF(0x0), INT(10), UNDEF(0x0), 'one who opened the gate in front of Trion Tower.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[#70s32]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_0#M_2#B[7]><KR>', UNDEF(0x0), 'My guess is that she was meeting with Van before the', UNDEF(0x0), INT(10), UNDEF(0x0), 'rest of us arrived.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Always alone with some girl or other... How many are', UNDEF(0x0), INT(10), UNDEF(0x0), 'we up to now?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "And all behind Aggie's back, too. Who's next?", UNDEF(0x0), INT(10), UNDEF(0x0), 'Judith?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.26200008392334), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.1429996490478516), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.1969995498657227), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Hardly surprising so many would seek his company.', UNDEF(0x0), INT(10), UNDEF(0x0), 'He has the sort of natural charisma that allows', UNDEF(0x0), INT(10), UNDEF(0x0), 'troubled souls a moment of respite.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Although I imagine that makes him rather easy to', UNDEF(0x0), INT(10), UNDEF(0x0), "take advantage of as well, doesn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[#70s98]#M_A#B_0>', UNDEF(0x0), 'Yeah. Which is why the White Orchid Dragon and', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Oathbreaker did exactly that.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), 'Man... Every time you guys bring up Arkride, I just', UNDEF(0x0), INT(10), UNDEF(0x0), 'end up feeling bad for the guy...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2049999237060547), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.952999114990234), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1349997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37928), UNDEF(0x0), "Anyway, I'll come clean. She's the Ivory Eschaton", UNDEF(0x0), INT(10), UNDEF(0x0), 'Saint.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37929), UNDEF(0x0), 'The very same saint that Her Holiness Pope Orestis', UNDEF(0x0), INT(10), UNDEF(0x0), 'has acknowledged as the one who will lead the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Septian to the end.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37930), UNDEF(0x0), 'When she first entered the Republic, she did so in', UNDEF(0x0), INT(10), UNDEF(0x0), 'disguise at the age of thirteen. Her debut as an', UNDEF(0x0), INT(10), UNDEF(0x0), 'actress, however, was unplanned.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37931), UNDEF(0x0), "But, either way, she's been prepared to fulfill her duty", UNDEF(0x0), INT(10), UNDEF(0x0), 'for a while now...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37932), UNDEF(0x0), "Prepared to mobilize the world's soldiers—", UNDEF(0x0), INT(10), UNDEF(0x0), 'the church—and face the end in a manner', UNDEF(0x0), INT(10), UNDEF(0x0), 'befitting her station.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.344999313354492), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.246999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.316999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4239997863769531), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37933), UNDEF(0x0), "...I really don't like the way you keep saying 'the end.'", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37934), UNDEF(0x0), "Is that why she didn't hesitate to pass judgment on", UNDEF(0x0), INT(10), UNDEF(0x0), 'the professor?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37935), UNDEF(0x0), 'And condemned her to receive punishment as', UNDEF(0x0), INT(10), UNDEF(0x0), 'a heretic?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2119998931884766), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.500999450683594), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0179996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.861000061035156), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSitEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37936), UNDEF(0x0), 'More or less, yeah.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37937), UNDEF(0x0), 'I mean, taking resources from the future to aid the', UNDEF(0x0), INT(10), UNDEF(0x0), "present... She's violated the providence of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Goddess, plain and simple.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37938), UNDEF(0x0), 'Almost like her real goal was to shake the Septian—', UNDEF(0x0), INT(10), UNDEF(0x0), 'the fundamental foundation of the world.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.363999366760254), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.226997375488281), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1889991760253906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37939), UNDEF(0x0), 'You mean...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37940), UNDEF(0x0), 'Those masked people the others ran into are involved', UNDEF(0x0), INT(10), UNDEF(0x0), "somehow, aren't they?", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.615999221801758), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.38699722290039), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0709996223449707), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37941), UNDEF(0x0), 'Be that as it may, the fact remains that the professor', UNDEF(0x0), INT(10), UNDEF(0x0), 'has been branded a heretic—meaning the task of', UNDEF(0x0), INT(10), UNDEF(0x0), 'meting out punishment is in your hands.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37942), UNDEF(0x0), 'Which leads me to believe you will be confronting', UNDEF(0x0), INT(10), UNDEF(0x0), 'Latoya Hamilton directly.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.239999771118164), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.253999710083008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2170000076293945), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_2#B[#70s03]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37943), UNDEF(0x0), 'Correct. And regardless of how that confrontation', UNDEF(0x0), INT(10), UNDEF(0x0), 'goes, I will carry out my duty.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37944), UNDEF(0x0), "Especially since, at this point...there's no way any of", UNDEF(0x0), INT(10), UNDEF(0x0), 'this is just some big misunderstanding.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37945), UNDEF(0x0), 'And more importantly, because the professor herself', UNDEF(0x0), INT(10), UNDEF(0x0), 'seems prepared to see things through no matter what.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37946), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37947), UNDEF(0x0), "...I have a feeling you're right about that.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'Professor Hamilton', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(15), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(38401), UNDEF(0x0), '<C8>These hands have sinned far too much already...', UNDEF(0x0), INT(10), UNDEF(0x0), "There's no going back for me now.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.38700008392334), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.6669998168945312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37948), UNDEF(0x0), "But even still, we're not changing our stance until the", UNDEF(0x0), INT(10), UNDEF(0x0), 'very end.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37949), UNDEF(0x0), "We wanna find out what the professor's true", UNDEF(0x0), INT(10), UNDEF(0x0), 'intentions are, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.4639997482299805), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.746997833251953), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[#70s32]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37950), UNDEF(0x0), "And I'll be right there with you!", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[#70s10]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37951), UNDEF(0x0), 'I would say the same... But seeing as the good Father', UNDEF(0x0), INT(10), UNDEF(0x0), 'here has linked up with his men once more, I fear he', UNDEF(0x0), INT(10), UNDEF(0x0), 'may no longer see a use for us.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.32099997997283936), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.30699992179870605), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.3700000047683716), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E[#70s98[autoE8]]#M_2#B[#70s02]', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(10), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E[#70s98[autoE8]]#M_2#B[#70s02]', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(20), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E[#70s98[autoE8]]#M_2#B[#70s20[autoB0]]', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.184000015258789), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.233997344970703), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.182999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[5]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L[1]#G[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37952), UNDEF(0x0), "Nah... Don't wanna involve them any further than", UNDEF(0x0), INT(10), UNDEF(0x0), 'they already have been. This hunt is my burden to', UNDEF(0x0), INT(10), UNDEF(0x0), 'bear, not theirs.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.9010000228881836), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.33300018310547), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7909998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37953), UNDEF(0x0), "But anyway, Iscariot's spread all over the Republic,", UNDEF(0x0), INT(10), UNDEF(0x0), "and they're closing the net on Hamilton as we speak.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2529993057250977), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.066999435424805), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7659997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2529993057250977), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37954), UNDEF(0x0), "Which means once we've gathered all the data from", UNDEF(0x0), INT(10), UNDEF(0x0), 'their clairvoyance tomorrow, we should be able to', UNDEF(0x0), INT(10), UNDEF(0x0), 'narrow down the location of our target.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37955), UNDEF(0x0), "And seeing as we've also got the saint on our side...", UNDEF(0x0), INT(10), UNDEF(0x0), "there's no amount of supernatural power in the world", UNDEF(0x0), INT(10), UNDEF(0x0), "that'll be able to keep her hidden.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2179994583129883), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.092998504638672), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1289997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37956), UNDEF(0x0), "Oh, and don't worry—I plan on keeping you guys on", UNDEF(0x0), INT(10), UNDEF(0x0), 'board with me to the end.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37957), UNDEF(0x0), "So I'll be counting on each and every one of you.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.545999526977539), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.852999687194824), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4670000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[33333332]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37958), UNDEF(0x0), 'Understood.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37959), UNDEF(0x0), "No objections here. It's not as if I've anywhere else to", UNDEF(0x0), INT(10), UNDEF(0x0), 'be, impoverished as I am.', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#L[1]#G[5]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.24899959564209), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.546998977661133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.941999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtama', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[P]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37960), UNDEF(0x0), "Which reminds me—I'll be expecting a big, fat bonus", UNDEF(0x0), INT(10), UNDEF(0x0), "once we're done here!", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[33333332]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37961), UNDEF(0x0), 'Mhm! Oh, AND I want some treats from Arteria!', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.175999641418457), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.427000045776367), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3989996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2239999771118164), UNDEF(0x0), FLOAT(-0.3669999837875366), UNDEF(0x0), FLOAT(-12.858997344970703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.066999912261963), UNDEF(0x0), FLOAT(100.427001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.555999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskStandUp', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41065), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5026), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.25099992752075195), UNDEF(0x0), FLOAT(1.8819999694824219), UNDEF(0x0), FLOAT(-6.420000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.106998443603516), UNDEF(0x0), FLOAT(-89.81298828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.748998641967773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.6150000095367432), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.22299998998641968), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37962), UNDEF(0x0), 'How about some dinner, everyone?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37963), UNDEF(0x0), 'Seeing as we have foods from all over Arteria, we', UNDEF(0x0), INT(10), UNDEF(0x0), 'should be able to prepare you some local cuisine.', UNDEF(0x0), INT(10), UNDEF(0x0), "If that'd be to your liking, of course.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2100000381469727), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.98699951171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1319999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37964), UNDEF(0x0), '<S5>Oh, absolutely! And I was just', UNDEF(0x0), INT(10), UNDEF(0x0), 'getting hungry, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.3199996948242188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.6269989013671875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3729991912841797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37965), UNDEF(0x0), "The way she acts, you'd think we never feed her...", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37966), UNDEF(0x0), "To be fair, we haven't really eaten anything since this", UNDEF(0x0), INT(10), UNDEF(0x0), 'afternoon...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[#70s10]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[#70s10]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[5]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.3289999961853027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.17300033569336), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.265998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37967), UNDEF(0x0), 'Hey, uh, heads up? That one eats even more than', UNDEF(0x0), INT(10), UNDEF(0x0), 'Ries does.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6200), UNDEF(0x0), '<#E[E#130w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37968), UNDEF(0x0), '<S5>WHA—?!', UNDEF(0x0), INT(10), UNDEF(0x0), '<S4>U-Understood!', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.0889997482299805), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.2159996032714844), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.4210000038146973), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04899999499320984), UNDEF(0x0), FLOAT(-0.3240000009536743), UNDEF(0x0), FLOAT(-14.468997955322266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.569999694824219), UNDEF(0x0), FLOAT(53.610992431640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1579999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(25), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E[#70s98[autoE8]]#M_2#B[#70s02]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37969), UNDEF(0x0), '...I understand these are unique circumstances, sir,', UNDEF(0x0), INT(10), UNDEF(0x0), 'but are you sure about all this?', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6201), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E_8#M_2#B[2]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37970), UNDEF(0x0), 'I worry it might be a bit unfair to Sister Ries to do', UNDEF(0x0), INT(10), UNDEF(0x0), 'this without her...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.2100000381469727), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.510000228881836), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.182999610900879), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.869998931884766), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0179996490478516), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37971), UNDEF(0x0), "Yeah. I know I'm being selfish.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37972), UNDEF(0x0), 'But all I want is for her to walk a normal path in life.', UNDEF(0x0), INT(10), UNDEF(0x0), "She shouldn't have to dirty her hands with something", UNDEF(0x0), INT(10), UNDEF(0x0), 'like this.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#50s8]#M[#50sA]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37973), UNDEF(0x0), '...Sorry for putting this on you guys. And for dragging', UNDEF(0x0), INT(10), UNDEF(0x0), 'you around all the time.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.05399999022483826), UNDEF(0x0), FLOAT(-0.3399999141693115), UNDEF(0x0), FLOAT(-14.496997833251953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.3199996948242188), UNDEF(0x0), FLOAT(69.65499877929688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2379999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3389997482299805), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6201), UNDEF(0x0), '<#E[#70s98#100w2]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37974), UNDEF(0x0), "Oh, not at all, sir. Remember, we're your squires.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.5289993286132812), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.99599838256836), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.567999839782715), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.5260000228881836), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37975), UNDEF(0x0), '(His competence and expertise are clear—but I knew', UNDEF(0x0), INT(10), UNDEF(0x0), 'it. This task weighs heavy on him.)', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(37976), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[#70s10[autoE0]]#M_0#B[#70s07]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(2.59999942779541), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.715999603271484), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2249999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3249998092651367), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E[1#300w0[autoE0]]#M[2#300w0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(37977), UNDEF(0x0), '(Tomorrow will be a decisive day on many levels—', UNDEF(0x0), INT(10), UNDEF(0x0), 'but where, I wonder, will the stage be set?)', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_16_00

    CallFunction("EVENT_BEGIN", [INT(840)])
    CallFunction("camera_lookat", [FLOAT(-3.746999740600586), FLOAT(54.76300048828125), FLOAT(-7.8339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.199996948242188), FLOAT(179.9599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3289995193481445), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.79998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_3b14'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_3b14_01'])
    CallFunction("PTRT_LOAD", [INT(2), 'vis3_0032'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_3b15'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter03b__39', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/ryu08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/evrid_000', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(6201), '', '', INT(0)])
    CallFunction("chr_create", [INT(6200), '', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vplane060', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6201), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6200), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(17), INT(2)])
    CallFunction("chr_set_flag", [INT(18), INT(2)])
    CallFunction("chr_set_flag", [INT(23), INT(2)])
    CallFunction("chr_set_flag", [INT(24), INT(2)])
    CallFunction("chr_set_flag", [INT(173), INT(2)])
    CallFunction("chr_set_flag", [INT(6201), INT(2)])
    CallFunction("chr_set_flag", [INT(6200), INT(2)])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_alpha", [INT(40551), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEv55280', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvDesk', INT(0)])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[2]#M[H]#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("map_set_wind_force", [FLOAT(0.09999999403953552), FLOAT(0.0)])
    CallFunction("chr_set_flag", [INT(40551), INT(8)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("chr_play_animeclip", [INT(40551), 'fly', INT(0), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3003), INT(520), INT(40551), FLOAT(7.69999885559082), FLOAT(0.5), FLOAT(-10.89999771118164), INT(0), INT(180), INT(0), INT(3), INT(4), INT(2), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3003), INT(521), INT(40551), FLOAT(-7.69999885559082), FLOAT(0.5), FLOAT(-10.89999771118164), INT(0), INT(180), INT(0), INT(3), INT(4), INT(2), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), FLOAT(0.009999997913837433), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), FLOAT(0.009999997913837433), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(40551), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(17), multiply(FLOAT(-0.45299994945526123), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.21299934387207), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(18), multiply(FLOAT(-0.8619999885559082), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.726999282836914), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(23), multiply(FLOAT(0.0), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(7.799999237060547), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(24), multiply(FLOAT(0.5669999122619629), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.177000045776367), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(173), multiply(FLOAT(0.995999813079834), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.8489990234375), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(6200), FLOAT(2.285999298095703), FLOAT(-1.489999771118164), FLOAT(-12.801998138427734), FLOAT(165.0)])
    CallFunction("chr_set_pos", [INT(6201), FLOAT(0.0), FLOAT(-1.489999771118164), FLOAT(-14.5), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(0.0), add(FLOAT(0.0), INT(50)), FLOAT(0.0), FLOAT(180.0)])
    CallFunction("OBJ_SET_POS", ['e45isu02', FLOAT(2.297999382019043), FLOAT(-1.5), FLOAT(-12.864997863769531), FLOAT(165.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(6200), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), multiply(FLOAT(-2.0099992752075195), FLOAT(-1.0)), FLOAT(-0.7139999866485596), multiply(FLOAT(13.92599868774414), FLOAT(-1.0)), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), multiply(FLOAT(-2.0099992752075195), FLOAT(-1.0)), FLOAT(-0.7139999866485596), multiply(FLOAT(13.92599868774414), FLOAT(-1.0)), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), multiply(FLOAT(0.29100000858306885), FLOAT(-1.0)), FLOAT(-0.5249998569488525), multiply(FLOAT(15.137996673583984), FLOAT(-1.0)), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), multiply(FLOAT(0.29100000858306885), FLOAT(-1.0)), FLOAT(-0.5249998569488525), multiply(FLOAT(15.137996673583984), FLOAT(-1.0)), FLOAT(0.5)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_OFF", [])
    CallFunction("sound_play_se", [INT(42177), FLOAT(-8.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42119), FLOAT(-8.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_fov", [FLOAT(42.59999084472656), INT(10), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(2.0), FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(2496), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_set_se_volume", [INT(42177), FLOAT(-10.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_set_se_volume", [INT(42119), FLOAT(-10.0), FLOAT(0.2999999523162842)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), '11 de Julho, 21:30'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), 'República de Calvard,', INT(10), 'Em Algum Lugar no Céu'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_se_volume", [INT(42177), FLOAT(-15.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_set_se_volume", [INT(42119), FLOAT(-15.0), FLOAT(0.2999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.6129999160766602), add(FLOAT(-14.035999298095703), INT(50)), FLOAT(0.4289999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.1879997253417969), add(FLOAT(-25.31800079345703), INT(50)), FLOAT(106.25198364257812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0429999977350235), add(FLOAT(-2.6869993209838867), INT(50)), FLOAT(0.4339998960494995), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(32.59999084472656), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("map_set_wind_force", [INT(-1), FLOAT(0.0)])
    CallFunction("MAPOBJ_DISABLE", ['moon_Night2'])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(6201), 'Voz de Jovem Homem'])
    Command("Cmd_text_06", [INT(6201), '<#E_2#M_2#B_0>', INT(11), INT(37901), '<C1>Saindo do espaço aéreo da Terceira Frota da República...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6201), '<#E_2#M_2#B_0>', INT(11), INT(37902), '<C1>Desativando shards de camuflagem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(6201), ''])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.0), FLOAT(2.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40551), FLOAT(1.0), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), FLOAT(0.19999998807907104), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), FLOAT(0.19999998807907104), FLOAT(2.0), INT(0)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("sound_set_se_volume", [INT(42177), FLOAT(-11.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_set_se_volume", [INT(42119), FLOAT(-11.0), FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.230998992919922), add(FLOAT(2.7679996490478516), INT(50)), FLOAT(-4.672998428344727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.608997344970703), add(FLOAT(-136.82696533203125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.887996673583984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.268999099731445), add(FLOAT(2.8119993209838867), INT(50)), FLOAT(-4.61199951171875), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.048999786376953), add(FLOAT(-127.50698852539062), INT(180)), FLOAT(-0.0), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.51199722290039), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(510), INT(40551), INT(0), INT(0), INT(0), INT(0), INT(180), INT(0), INT(3), INT(3), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-7.817998886108398), add(FLOAT(1.6469998359680176), INT(50)), FLOAT(2.4600000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.031000137329102), add(FLOAT(-53.30699157714844), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.45699691772461), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.979999542236328), add(FLOAT(0.8420000076293945), INT(50)), FLOAT(3.927999496459961), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.990999221801758), add(FLOAT(-57.506988525390625), INT(180)), FLOAT(-0.0), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.954998016357422), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-1.2039999961853027), add(FLOAT(-0.13999998569488525), INT(50)), FLOAT(-12.716999053955078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.870998382568359), add(FLOAT(-161.22698974609375), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(33.641998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.111000061035156), add(FLOAT(-163.18695068359375), INT(180)), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(37.842987060546875), INT(20), INT(2), INT(-1)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), 'Igreja Septiana, Gralsritter', INT(10), 'Nova Aeronave, Merkabah II Unidade 5'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(6200), 'Voz de Jovem Homem'])
    Command("Cmd_text_06", [INT(6200), '<#E_2#M_2#B_0>', INT(11), INT(37903), '<C1>Descriptografando código não oficial da Guarda Papal.', INT(10), 'Montando rede de clarividência de longo alcance.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(6200), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("sound_stop_se", [INT(42119), INT(1)])
    CallFunction("sound_stop_se", [INT(42177), INT(1)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("chr_reset_flag", [INT(17), INT(2)])
    CallFunction("chr_reset_flag", [INT(18), INT(2)])
    CallFunction("chr_reset_flag", [INT(23), INT(2)])
    CallFunction("chr_reset_flag", [INT(24), INT(2)])
    CallFunction("chr_reset_flag", [INT(173), INT(2)])
    CallFunction("chr_reset_flag", [INT(6201), INT(2)])
    CallFunction("chr_reset_flag", [INT(6200), INT(2)])
    CallFunction("chr_set_flag", [INT(40551), INT(2)])
    CallFunction("MAPOBJ_ENABLE", ['moon_Night2'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(1.4679999351501465), FLOAT(0.4509999752044678), FLOAT(-10.829998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.12799835205078), FLOAT(-18.207000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.178999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4389991760253906), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(5.0)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(-1.0), INT(2)])
    CallFunction("sound_play_se", [INT(42019), FLOAT(-20.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42068), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_2#B_0>', INT(11), INT(37904), 'Lidar com eles vai ser um verdadeiro pé no saco.', INT(10), 'Mas querendo ou não, temos que colaborar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(6201), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(23), '<#E[#70s32]#M_2#B_0>', INT(11), INT(37905), 'Precisamos ficar longe dos militares, aliás.', INT(10), 'Sei que temos aquele lance de não intervenção', INT(10), 'com a CID, mas é melhor garantir.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-1.1380000114440918), FLOAT(-1.0)), FLOAT(-0.5460000038146973), multiply(FLOAT(13.81399917602539), FLOAT(-1.0)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.4029998779296875), FLOAT(-0.2749999761581421), FLOAT(-12.250999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-1.3179998397827148), FLOAT(-1.0)), FLOAT(-0.6579999923706055), multiply(FLOAT(14.027999877929688), FLOAT(-1.0)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(6201), '<#E_2#M_2#B_0>', INT(11), INT(37906), 'Entendido, Padre Kevin.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6200), '<#E_2#M_2#B_0>', INT(11), INT(37907), 'Expandindo shards de camuflagem para igualar trajetória e', INT(10), 'velocidade tanto das forças aéreas quanto das divisões terrestres.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.06299999356269836), FLOAT(-1.0)), FLOAT(1.9649996757507324), add(multiply(FLOAT(7.68699836730957), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(-0.3739999532699585), FLOAT(-1.0)), FLOAT(1.4119997024536133), add(multiply(FLOAT(10.558998107910156), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.0059999991208314896), FLOAT(-1.0)), FLOAT(2.055999755859375), add(multiply(FLOAT(7.678998947143555), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(24), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(173), '<#E[#70s10]#M_0#B_0>', INT(11), INT(37908), 'Entendi. Então esta nave é compatível com algumas das', INT(10), 'tecnologias mais recentes. Especificamente os terminais', INT(10), 'Epstein e modelos Xipha mais atuais.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(18), '<#E[9#100w8[autoE8]]#M_0#B_0>', INT(11), INT(37909), 'Não sabia que você estava tão no topo da cadeia alimentar.', INT(10), 'Quer dizer, eu sabia que você era um Dominium, mas...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[#70s98]#M_A#B[#70s07]'])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(17), '<#E[#70s98]#M_A#B_0>', INT(11), INT(37910), 'É. Acho que só agora caiu a ficha do quão', INT(10), 'importante você é.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.026000000536441803), FLOAT(-1.0)), FLOAT(2.1989994049072266), add(multiply(FLOAT(7.755998611450195), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.24899959564209), add(FLOAT(-154.56695556640625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.191999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.35099995136260986), add(FLOAT(-149.5269775390625), INT(180)), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_0#B_0>', INT(11), INT(37911), 'Hah. É, bom, aqui está: o testamento da minha alta', INT(10), 'posição, a Merkabah. As aeronaves pessoais dos Dominions', INT(10), 'que funcionam em conjunto com nossos Estigmas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B[7]>', INT(11), INT(37912), 'Meio triste deixar pra trás todas as memórias que fiz', INT(10), 'com a nave antiga, mas pediram pra gente fazer a', INT(10), 'troca por essas novinhas em folha.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B[7]>', INT(11), INT(37913), 'Dito isso, este é só o modelo de teste. Acabou de', INT(10), 'sair do forno também, então estamos meio que fazendo um', INT(10), 'test-drive agora mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(1.0489997863769531), FLOAT(-1.0)), FLOAT(1.681999683380127), add(multiply(FLOAT(7.493999481201172), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(3.4049997329711914), FLOAT(-1.0)), FLOAT(3.057999610900879), add(multiply(FLOAT(2.881999969482422), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.750999927520752), FLOAT(-1.0)), FLOAT(1.8909997940063477), add(multiply(FLOAT(7.328998565673828), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', INT(11), INT(37914), 'As originais eram tão adoráveis, no entanto.', INT(10), 'Meio que me lembravam pantufas gigantes.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_A#B_0>', INT(11), INT(37915), 'Pantufas, é? Bom, se quer saber, acho que esse novo', INT(10), 'design é maneiro do jeito que tá.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(18), add(FLOAT(90.65597534179688), INT(180)), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(18), '<#E[1]#M_0#B_0>', INT(11), INT(37916), 'Maneiro ou não, acho que temos assuntos mais importantes', INT(10), 'para considerar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("chr_stop_turn", [INT(18)])
    CallFunction("chr_move_to", [INT(18), multiply(FLOAT(0.27300000190734863), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.785999298095703), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(18)])
    Command("SetAnimation", [INT(18), INT(2), 'AniWait', FLOAT(0.5)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(18), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.21399998664855957), FLOAT(-1.0)), FLOAT(2.184999465942383), add(multiply(FLOAT(7.303998947143555), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.897998809814453), add(FLOAT(-41.05799865722656), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8129997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E[5]#M_0#B_0>', INT(11), INT(37917), '...Tipo por quanto daria pra vender essa coisa. Talvez você', INT(10), 'possa nos dar uma estimativa, LP?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.19999998807907104)])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.994999885559082), FLOAT(-1.0)), FLOAT(2.2129993438720703), add(multiply(FLOAT(6.920000076293945), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.017999649047852), add(FLOAT(-158.37799072265625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0460000038146973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_pos", [INT(24), multiply(FLOAT(0.6429998874664307), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.177000045776367), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(173), '<#E[1]#M_2#B_0>', INT(11), INT(37918), 'Hmm... Com toda a tecnologia nova, e as ligas', INT(10), 'usadas no casco—eu estimaria o custo de construção', INT(10), 'em aproximadamente cinco bilhões de mira.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_2#B[3]>', INT(11), INT(37919), 'E se você incluir o motor, que provavelmente é algum', INT(10), 'tipo de artefato—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [multiply(FLOAT(0.6610000133514404), FLOAT(-1.0)), FLOAT(2.13700008392334), add(multiply(FLOAT(6.9589996337890625), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.377998352050781), add(FLOAT(149.46197509765625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0349998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(23), '<#L_7#G[7]#M_6#B_0#S_1>', INT(11), INT(37920), 'Opa, opa, opa! Não precisa dessa análise', INT(10), 'profunda, obrigado!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#L_7#G[4]#M_2#B_0#S_1>', INT(11), INT(37921), 'E onde você ouviu falar sobre isso, afinal?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvSianEnd'])
    Command("Cmd_text_06", [INT(173), '<#L[#70s10[autoE0]]#G[2]#M_2#B_0>', INT(11), INT(37922), 'Bom, a igreja tem usado artefatos como motores', INT(10), 'desde antes da aeronave orbal ser desenvolvida, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_0#B_0>', INT(11), INT(37923), 'Eu só cheguei à conclusão mais provável.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[9]#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5959999561309814), FLOAT(-1.0)), FLOAT(2.596999168395996), add(multiply(FLOAT(6.18699836730957), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.02199935913086), add(FLOAT(168.22198486328125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1659998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(24), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(37924), 'Sabe, acho bem interessante que eles designariam', INT(10), 'um modelo de teste pra você tão cedo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(18), INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(23), INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(173), INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(37925), 'Isso mostra o quão a sério a igreja—ou melhor, a', INT(10), 'Senhorita Santa—está levando esse assunto.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.28199994564056396), FLOAT(-1.0)), FLOAT(2.346999168395996), add(multiply(FLOAT(6.894998550415039), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.421998977661133), add(FLOAT(174.74200439453125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7649998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8359999656677246), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_turn_to", [INT(18), add(FLOAT(45.26799011230469), INT(180)), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(18), '<#E[#70s98]#M_2#B_0>', INT(11), INT(37926), 'Você quer dizer...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M[2]#B_0>', INT(11), INT(37927), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.3909999132156372), FLOAT(-1.0)), FLOAT(2.4729995727539062), add(multiply(FLOAT(6.27400016784668), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6180000305175781), add(FLOAT(165.302001953125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1499996185302734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.4469999074935913), FLOAT(-1.0)), FLOAT(2.471999168395996), add(multiply(FLOAT(6.258998870849609), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(15), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(17), '<#E[3]#M_2#B_0>', 'Ainda não acredito no quão importante ela é pra', INT(10), 'igreja...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M[0]#B[7]>', '(...Cara. E eu realmente gostei daquele filme de basquete,', INT(10), 'também...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.4289999008178711), FLOAT(-1.0)), FLOAT(2.24899959564209), add(multiply(FLOAT(6.698999404907227), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.821998596191406), add(FLOAT(-125.2979736328125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8849997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(173), INT(17), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTeburi'])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0><KR>', 'Ah! Isso me lembra, na verdade—acho que foi ela', INT(10), 'quem abriu o portão na frente da Torre Trion.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.5)])
    CallFunction("chr_face", [INT(17), '#E[#70s10]#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E[#70s32]#M_2#B_0'])
    Command("Cmd_text_06", [INT(173), '<#E_0#M_2#B[7]><KR>', 'Meu palpite é que ela estava se encontrando com o Van antes', INT(10), 'do resto de nós chegar.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0>', 'Sempre sozinho com alguma garota... Em quantas já', INT(10), 'estamos agora?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_0#B_0>', 'E tudo pelas costas da Aggie, também. Quem é a próxima?', INT(10), 'A Judith?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.20099997520446777), FLOAT(-1.0)), FLOAT(2.26200008392334), add(multiply(FLOAT(7.168998718261719), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(0.03999999165534973), FLOAT(-1.0)), FLOAT(2.1429996490478516), add(multiply(FLOAT(8.865997314453125), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.0949999988079071), FLOAT(-1.0)), FLOAT(2.1969995498657227), add(multiply(FLOAT(7.161998748779297), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(17), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(18), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiTeburi'])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', 'Não surpreende que tantos procurem a companhia dele.', INT(10), 'Ele tem aquele tipo de carisma natural que dá', INT(10), 'às almas perturbadas um momento de descanso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', 'Embora eu imagine que isso o torne bem fácil de', INT(10), 'se aproveitar também, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(24), FLOAT(0.5)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumiEnd'])
    Command("Cmd_text_06", [INT(17), '<#E[#70s98]#M_A#B_0>', 'É. E é por isso que o Dragão da Orquídea Branca e', INT(10), 'o Quebrador de Juramentos fizeram exatamente isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(23), INT(-8), INT(0), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(23), '<#E[9]#M_A#B_0>', 'Cara... Toda vez que vocês falam do Arkride, eu só', INT(10), 'acabo sentindo pena do sujeito...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.03399999439716339), FLOAT(-1.0)), FLOAT(2.2049999237060547), add(multiply(FLOAT(7.761999130249023), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.952999114990234), add(FLOAT(-123.34698486328125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1349997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiSit'])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37928), 'Enfim, vou abrir o jogo. Ela é a Santa', INT(10), 'do Fim de Marfim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B[3]>', INT(11), INT(37929), 'A mesmíssima santa que Sua Santidade, o Papa Orestis,', INT(10), 'reconheceu como aquela que guiará o', INT(10), 'Septiano até o fim.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0999999046325684), INT(30)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_pos", [INT(18), multiply(FLOAT(0.3140000104904175), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.684999465942383), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(24.52099609375), INT(180))])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37930), 'Quando ela entrou na República pela primeira vez, fez isso', INT(10), 'disfarçada aos treze anos. Sua estreia como', INT(10), 'atriz, no entanto, não foi planejada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37931), 'Mas, de qualquer forma, ela está preparada pra cumprir seu dever', INT(10), 'já faz um tempo...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37932), 'Preparada para mobilizar os soldados do mundo—', INT(10), 'a igreja—e encarar o fim de uma maneira', INT(10), 'digna de sua posição.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.12799996137619019), FLOAT(-1.0)), FLOAT(2.344999313354492), add(multiply(FLOAT(6.73499870300293), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.246999740600586), add(FLOAT(-138.6669921875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.316999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4239997863769531), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(37933), "...Eu realmente não gosto do jeito que você fica dizendo 'o fim'."])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E[3]#M_2#B_0>', INT(11), INT(37934), 'É por isso que ela não hesitou em julgar', INT(10), 'a professora?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(37935), 'E a condenou a receber punição como', INT(10), 'herege?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.01499999687075615), FLOAT(-1.0)), FLOAT(2.2119998931884766), add(multiply(FLOAT(7.748998641967773), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.500999450683594), add(FLOAT(-140.490966796875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0179996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.861000061035156), add(FLOAT(-149.2509765625), INT(180)), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(0), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvUdegumiSitEnd'])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', INT(11), INT(37936), 'Mais ou menos, é.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37937), 'Quer dizer, pegar recursos do futuro para ajudar o', INT(10), 'presente... Ela violou a providência da', INT(10), 'Deusa, simples assim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(37938), 'Quase como se o objetivo real dela fosse abalar o Septiano—', INT(10), 'a fundação fundamental do mundo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5019998550415039), FLOAT(-1.0)), FLOAT(2.363999366760254), add(multiply(FLOAT(6.5839996337890625), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.226997375488281), add(FLOAT(174.13995361328125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1889991760253906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(17), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(18), '<#E_E#M_2#B_0>', INT(11), INT(37939), 'Você quer dizer...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(173), '<#E_2#M_2#B_0>', INT(11), INT(37940), 'Aquelas pessoas mascaradas que os outros encontraram estão envolvidas', INT(10), 'de alguma forma, não estão?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.560999870300293), FLOAT(-1.0)), FLOAT(2.615999221801758), add(multiply(FLOAT(6.208000183105469), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.38699722290039), add(FLOAT(-158.05999755859375), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0709996223449707), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(24), '<#E[3]#M_2#B_0>', INT(11), INT(37941), 'Seja como for, o fato é que a professora', INT(10), 'foi marcada como herege—o que significa que a tarefa de', INT(10), 'aplicar a punição está em suas mãos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', INT(11), INT(37942), 'O que me leva a crer que você vai confrontar', INT(10), 'Latoya Hamilton diretamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.010999999940395355), FLOAT(-1.0)), FLOAT(2.239999771118164), add(multiply(FLOAT(7.718999862670898), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(0.9519999027252197), FLOAT(-1.0)), FLOAT(2.253999710083008), add(multiply(FLOAT(7.927999496459961), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.0), FLOAT(-1.0)), FLOAT(2.2170000076293945), add(multiply(FLOAT(7.77400016784668), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(30), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(23), '<#E[#70s32[autoE2]]#M_2#B[#70s03]>', INT(11), INT(37943), 'Correto. E independentemente de como esse confronto', INT(10), 'for, eu vou cumprir meu dever.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37944), 'Especialmente porque, a esta altura... não tem como nada', INT(10), 'disso ser apenas um grande mal-entendido.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(37945), 'E mais importante, porque a própria professora', INT(10), 'parece preparada para ir até o fim, custe o que custar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M[2]#B_0>', INT(11), INT(37946), '...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E[3]#M_2#B_0>', INT(11), INT(37947), '...Tenho um pressentimento de que você tá certo sobre isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40551), 'Professora Hamilton'])
    Command("Cmd_text_06", [INT(40551), INT(15), '<#E_0#M_0#B_0>', INT(11), INT(38401), '<C8>Estas mãos já pecaram demais...', INT(10), 'Não há mais volta para mim agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40551), ''])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.07099997997283936), FLOAT(-1.0)), FLOAT(2.38700008392334), add(multiply(FLOAT(6.5019989013671875), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.6669998168945312), add(FLOAT(-138.21697998046875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(17), '<#E_2#M_2#B_0>', INT(11), INT(37948), 'Mas mesmo assim, não vamos mudar nossa postura até o', INT(10), 'finalzinho.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(18), '<#E_2#M_0#B_0>', INT(11), INT(37949), 'Nós queremos descobrir quais são as verdadeiras', INT(10), 'intenções da professora também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.7109999656677246), FLOAT(-1.0)), FLOAT(2.4639997482299805), add(multiply(FLOAT(6.257999420166016), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.746997833251953), add(FLOAT(-170.5369873046875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(173), '<#E[#70s32]#M_0#B_0>', INT(11), INT(37950), 'E eu vou estar bem lá com vocês!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(24), INT(6201), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E[#70s10]#M_0#B_0>', INT(11), INT(37951), 'Eu diria o mesmo... Mas vendo que o bom Padre', INT(10), 'aqui se reuniu com seus homens mais uma vez, temo que ele', INT(10), 'talvez não veja mais utilidade para nós.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.32499992847442627), FLOAT(-1.0)), FLOAT(-0.32099997997283936), add(multiply(FLOAT(14.308998107910156), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(0.6719999313354492), FLOAT(-1.0)), FLOAT(-0.30699992179870605), add(multiply(FLOAT(15.74599838256836), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.3909999132156372), FLOAT(-1.0)), FLOAT(-0.3700000047683716), add(multiply(FLOAT(14.356998443603516), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvGyuRyoteEnd'])
    CallFunction("chr_face", [INT(17), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(17), INT(6201), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(18), INT(6201), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(173), INT(6201), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(23), INT(6201), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(6201), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6200), '#E_E#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(6201), '#E[#70s98[autoE8]]#M_2#B[#70s02]'])
    CallFunction("chr_look_dir", [INT(6201), INT(10), INT(8), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(6200), '#E[#70s98[autoE8]]#M_2#B[#70s02]'])
    CallFunction("chr_look_dir", [INT(6200), INT(20), INT(35), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_look_reset", [INT(6200), FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(6200), '#E[#70s98[autoE8]]#M_2#B[#70s20[autoB0]]'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.02199999988079071), FLOAT(-1.0)), FLOAT(2.184000015258789), add(multiply(FLOAT(7.753999710083008), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.233997344970703), add(FLOAT(-147.5489501953125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.182999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(23), '#L_0#G[5]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("CHR_HEAD_NO", [INT(23), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(23), '<#L[1]#G[5]#M_0#B_0>', INT(11), INT(37952), 'Que nada... Não quero envolver eles mais do que', INT(10), 'já foram. Essa caçada é um fardo meu pra', INT(10), 'carregar, não deles.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(90), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.11599999666213989), FLOAT(-1.0)), FLOAT(1.9010000228881836), add(multiply(FLOAT(8.294998168945312), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.33300018310547), add(FLOAT(-30.492996215820312), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7909998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', INT(11), INT(37953), 'Mas enfim, a Iscariot está espalhada por toda a República,', INT(10), 'e estão fechando o cerco na Hamilton neste exato momento.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.13199996948242188), FLOAT(-1.0)), FLOAT(2.2529993057250977), add(multiply(FLOAT(7.279998779296875), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.066999435424805), add(FLOAT(178.94696044921875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7659997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.0729999840259552), FLOAT(-1.0)), FLOAT(2.2529993057250977), add(multiply(FLOAT(7.2779998779296875), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.5)])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', INT(11), INT(37954), 'O que significa que assim que reunirmos todos os dados da', INT(10), 'clarividência deles amanhã, devemos ser capazes de', INT(10), 'restringir a localização do nosso alvo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(37955), 'E visto que também temos a santa do nosso lado...', INT(10), 'não há quantidade de poder sobrenatural no mundo', INT(10), 'que será capaz de mantê-la escondida.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.052999988198280334), FLOAT(-1.0)), FLOAT(2.2179994583129883), add(multiply(FLOAT(7.681999206542969), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.092998504638672), add(FLOAT(-131.052978515625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1289997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(18), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(23), '<#E_0#M_0#B_0>', INT(11), INT(37956), 'Ah, e não se preocupem—planejo manter vocês a', INT(10), 'bordo comigo até o fim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_0#B_0>', INT(11), INT(37957), 'Então vou contar com cada um de vocês.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.25899994373321533), FLOAT(-1.0)), FLOAT(2.545999526977539), add(multiply(FLOAT(6.306999206542969), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.852999687194824), add(FLOAT(-108.33297729492188), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4670000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(17), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("CHR_HEAD_YES", [INT(17), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(17), '<#E[33333332]#M_A#B_0>', INT(11), INT(37958), 'Entendido.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(24), '<#E[1]#M_0#B_0>', INT(11), INT(37959), 'Sem objeções aqui. Não é como se eu tivesse outro lugar pra', INT(10), 'estar, pobre como sou.'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(24), '#L[1]#G[5]#M_0#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5049998760223389), FLOAT(-1.0)), FLOAT(2.24899959564209), add(multiply(FLOAT(6.590999603271484), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.546998977661133), add(FLOAT(-145.6529541015625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.941999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteAtama'])
    Command("Cmd_text_06", [INT(18), '<#E[P]#M_0#B_0>', INT(11), INT(37960), 'O que me lembra—vou esperar um bônus bem gordo', INT(10), 'assim que terminarmos aqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[33333332]#M_0#B_0>', INT(11), INT(37961), 'Uhum! Ah, E eu quero uns doces de Arteria!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.057999998331069946), FLOAT(-1.0)), FLOAT(2.175999641418457), add(multiply(FLOAT(7.719999313354492), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.427000045776367), add(FLOAT(-150.49298095703125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3989996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(6201), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6200), INT(23), FLOAT(0.5)])
    CallFunction("chr_face", [INT(6200), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(173), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(23), '#E[#70s10]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(6200), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_lookat", [FLOAT(2.2239999771118164), FLOAT(-0.3669999837875366), FLOAT(-12.858997344970703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.066999912261963), FLOAT(100.427001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.555999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(6200), '#L_0#G[2]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(6200), '#E[1]#M_0#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(6200), FLOAT(1.0999999046325684), FLOAT(0.7999999523162842), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvRyoteAtamaEnd'])
    CallFunction("chr_look_reset", [INT(6200), FLOAT(0.5)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvDeskStandUp', INT(-1), INT(1), INT(64)])
    CallFunction("sound_play_se", [INT(41065), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5026), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.25099992752075195), FLOAT(1.8819999694824219), FLOAT(-6.420000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.106998443603516), FLOAT(-89.81298828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.748998641967773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_set_pos", [INT(17), multiply(FLOAT(-0.45299994945526123), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.06199836730957), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(0.0), INT(180))])
    CallFunction("chr_set_pos", [INT(18), multiply(FLOAT(0.10400000214576721), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.489999771118164), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(313.033935546875), INT(180))])
    CallFunction("chr_set_pos", [INT(173), multiply(FLOAT(0.995999813079834), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.8489990234375), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(312.2769775390625), INT(180))])
    CallFunction("chr_set_pos", [INT(6200), multiply(FLOAT(-3.631999969482422), FLOAT(-1.0)), FLOAT(-0.6150000095367432), add(multiply(FLOAT(8.13699722290039), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(172.510986328125), INT(180))])
    CallFunction("chr_update", [INT(17)])
    CallFunction("chr_update", [INT(18)])
    CallFunction("chr_update", [INT(173)])
    CallFunction("chr_update", [INT(6200)])
    CallFunction("chr_look_chr", [INT(17), INT(6200), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(6200), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(6200), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(6200), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(6200), INT(0)])
    CallFunction("chr_move_to", [INT(6200), multiply(FLOAT(-3.483999252319336), FLOAT(-1.0)), FLOAT(-0.22299998998641968), add(multiply(FLOAT(7.005998611450195), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(6200), INT(17), FLOAT(0.5)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(6200)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniWait', FLOAT(0.5)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(6200), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(6200), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(37962), 'Que tal um jantar, pessoal?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6200), INT(173), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6200), '<#E_0#M_0#B_0>', INT(11), INT(37963), 'Visto que temos alimentos de toda Arteria, devemos', INT(10), 'ser capazes de preparar culinária local pra vocês.', INT(10), 'Se isso for do agrado, claro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(173), '#E_E#M_4#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(173), add(FLOAT(272.6119384765625), INT(180)), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("EMO_WBIKKURI", [INT(173), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [multiply(FLOAT(1.0289998054504395), FLOAT(-1.0)), FLOAT(2.2100000381469727), add(multiply(FLOAT(6.85099983215332), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.98699951171875), add(FLOAT(74.74697875976562), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1319999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(173), '<#E[5]#M_0#B_0>', INT(11), INT(37964), '<S5>Ah, com certeza! E eu estava', INT(10), 'ficando com fome mesmo!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_0#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_0#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(17), add(FLOAT(145.35699462890625), INT(180)), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(18), add(FLOAT(200.88397216796875), INT(180)), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(24), add(FLOAT(260.868896484375), INT(180)), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(17), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(24), INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.3999999761581421)])
    CallFunction("chr_move_to", [INT(173), multiply(FLOAT(-1.5779995918273926), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(3.1489992141723633), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(2.0), INT(2), INT(4194304)])
    CallFunction("chr_set_move_end_turn", [INT(173), add(FLOAT(298.10400390625), INT(180)), FLOAT(170.0), INT(3), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.1899999976158142), FLOAT(-1.0)), FLOAT(2.3199996948242188), add(multiply(FLOAT(6.268999099731445), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.6269989013671875), add(FLOAT(-19.45299530029297), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3729991912841797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_2#B_0>', INT(11), INT(37965), 'Do jeito que ela age, pensariam que a gente nunca alimenta ela...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_A#B_0>', INT(11), INT(37966), 'Pra ser justo, a gente não comeu nada mesmo desde esta', INT(10), 'tarde...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(17), '#E[#70s10]#M_A#B_0'])
    CallFunction("chr_move_to", [INT(17), multiply(FLOAT(-0.6519999504089355), FLOAT(-1.0)), FLOAT(-0.0), add(multiply(FLOAT(3.684000015258789), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(4194304)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(18), '#E[#70s10]#M_0#B_0'])
    CallFunction("chr_move_to", [INT(18), multiply(FLOAT(-0.16699999570846558), FLOAT(-1.0)), FLOAT(-0.0), add(multiply(FLOAT(3.243000030517578), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(4194304)])
    CallFunction("chr_set_pos", [INT(6200), multiply(FLOAT(-2.192999839782715), FLOAT(-1.0)), FLOAT(-0.0), add(multiply(FLOAT(3.5139999389648438), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(125.73300170898438), INT(180))])
    CallFunction("chr_look_chr", [INT(6200), INT(173), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(6200), INT(0)])
    CallFunction("chr_face", [INT(173), '#E[5]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [multiply(FLOAT(-1.3259997367858887), FLOAT(-1.0)), FLOAT(1.3289999961853027), add(multiply(FLOAT(4.076000213623047), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.17300033569336), add(FLOAT(-164.01300048828125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.265998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(37967), 'Ei, uh, um aviso? Aquela ali come ainda mais do que', INT(10), 'a Ries.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6200), INT(23), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(6200), '<#E[E#130w8[autoE8]]#M_2#B_0>', INT(11), INT(37968), '<S5>O QUÊ—?!', INT(10), '<S4>E-Entendido!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.13099998235702515), FLOAT(-1.0)), FLOAT(1.0889997482299805), add(multiply(FLOAT(1.239999771118164), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(-0.6970000267028809), FLOAT(-1.0)), FLOAT(1.2159996032714844), add(multiply(FLOAT(-1.13100004196167), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.29600000381469727), FLOAT(-1.0)), FLOAT(1.4210000038146973), add(multiply(FLOAT(1.3489999771118164), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvWait', INT(0)])
    CallFunction("chr_look_reset", [INT(17), INT(0)])
    CallFunction("chr_look_reset", [INT(18), INT(0)])
    CallFunction("chr_look_reset", [INT(173), INT(0)])
    CallFunction("chr_look_reset", [INT(6200), INT(0)])
    CallFunction("chr_set_pos", [INT(24), multiply(FLOAT(0.6429998874664307), FLOAT(-1.0)), FLOAT(1.0), add(multiply(FLOAT(6.177000045776367), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(214.36199951171875), INT(180))])
    CallFunction("chr_set_pos", [INT(17), multiply(FLOAT(-0.26399993896484375), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(1.7579998970031738), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(180.0), INT(180))])
    CallFunction("chr_set_pos", [INT(18), multiply(FLOAT(0.35099995136260986), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(1.996999740600586), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(180.0), INT(180))])
    CallFunction("chr_set_pos", [INT(173), multiply(FLOAT(-0.19099998474121094), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(0.935999870300293), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(180.0), INT(180))])
    CallFunction("chr_set_pos", [INT(6200), multiply(FLOAT(0.07899999618530273), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(0.560999870300293), FLOAT(-1.0)), FLOAT(0.2999999523162842)), add(FLOAT(180.0), INT(180))])
    CallFunction("chr_move_to", [INT(17), multiply(FLOAT(-0.26399993896484375), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(-3.703000068664551), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(18), multiply(FLOAT(0.35099995136260986), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(-3.4639997482299805), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(173), multiply(FLOAT(-0.19099998474121094), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(-4.52400016784668), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(6200), multiply(FLOAT(0.07899999618530273), FLOAT(-1.0)), FLOAT(0.0), add(multiply(FLOAT(-4.899999618530273), FLOAT(-1.0)), FLOAT(0.2999999523162842)), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_23"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_23")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_24"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_24")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_25"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_25")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_26"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6200), LoadResult(0)])

    Label("Loc_26")

    CallFunction("screen_dof_set_focus_chr", [INT(24), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.04899999499320984), FLOAT(-0.3240000009536743), FLOAT(-14.468997955322266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.569999694824219), FLOAT(53.610992431640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1579999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_look_dir", [INT(6201), INT(25), INT(8), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6201), '<#E[#70s98[autoE8]]#M_2#B[#70s02]>', INT(11), INT(37969), '...Entendo que estas são circunstâncias únicas, senhor,', INT(10), 'mas tem certeza de tudo isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(23), INT(6201), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(24), add(FLOAT(319.739013671875), INT(180)), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(6201), '<#E_8#M_2#B[2]>', INT(11), INT(37970), 'Me preocupo que possa ser um pouco injusto com a Irmã Ries fazer', INT(10), 'isso sem ela...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.015999995172023773), FLOAT(-1.0)), FLOAT(2.2100000381469727), add(multiply(FLOAT(7.718999862670898), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.510000228881836), add(FLOAT(-150.18896484375), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.034999996423721313), FLOAT(-1.0)), FLOAT(2.182999610900879), add(multiply(FLOAT(7.774999618530273), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.869998931884766), add(FLOAT(-146.78900146484375), INT(180)), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0179996490478516), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0>', INT(11), INT(37971), 'É. Eu sei que tô sendo egoísta.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', INT(11), INT(37972), 'Mas tudo que eu quero é que ela siga um caminho normal na vida.', INT(10), 'Ela não deveria ter que sujar as mãos com algo', INT(10), 'assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[#50s8]#M[#50sA]#B_0'])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_A#B_0>', INT(11), INT(37973), '...Desculpe por jogar isso em vocês. E por arrastar', INT(10), 'vocês por aí o tempo todo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.05399999022483826), FLOAT(-0.3399999141693115), FLOAT(-14.496997833251953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.3199996948242188), FLOAT(69.65499877929688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2379999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3389997482299805), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(6201), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(6201), '<#E[#70s98#100w2]#M_A#B_0>', INT(11), INT(37974), 'Ah, de jeito nenhum, senhor. Lembre-se, somos seus escudeiros.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5139999389648438), FLOAT(-1.0)), FLOAT(2.5289993286132812), add(multiply(FLOAT(6.116998672485352), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.99599838256836), add(FLOAT(167.115966796875), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.567999839782715), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5690000057220459), FLOAT(-1.0)), FLOAT(2.5260000228881836), add(multiply(FLOAT(6.129999160766602), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumi', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_2#M[2]#B_0>', INT(11), INT(37975), '(Sua competência e perícia são claras—mas eu', INT(10), 'sabia. Essa tarefa pesa muito sobre ele.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_voice", [INT(65535), INT(37976), FLOAT(-8.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(24), '#E[#70s10[autoE0]]#M_0#B[#70s07]'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumiTeburi', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5639998912811279), FLOAT(-1.0)), FLOAT(2.59999942779541), add(multiply(FLOAT(6.184000015258789), FLOAT(-1.0)), FLOAT(0.2999999523162842)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.715999603271484), add(FLOAT(-172.9239501953125), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2249999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3249998092651367), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(24), '<#E[1#300w0[autoE0]]#M[2#300w0]#B_0>', INT(11), INT(37977), '(Amanhã será um dia decisivo em muitos níveis—', INT(10), 'mas onde, eu me pergunto, será o palco?)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(2.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x313f2
    set_current_function("EV_03B_16_00_END")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['moon_Night2', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_16_00_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunction("MAPOBJ_ENABLE", ['moon_Night2'])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31440
    set_current_function("EV_03B_17_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(841), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.022999994456768036), UNDEF(0x0), FLOAT(2.5769996643066406), UNDEF(0x0), FLOAT(-7.943998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.050998687744141), UNDEF(0x0), FLOAT(-5.476999282836914), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5119996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3chapter02b__02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3chapter03b__50', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E_2#M[#70sX232X2322X23222X232222#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(-0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.13499999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-5.923999786376953), UNDEF(0x0), FLOAT(177.1219482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.6740000247955322), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-6.1829986572265625), UNDEF(0x0), FLOAT(190.3909912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-1.169999599456787), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-6.322999954223633), UNDEF(0x0), FLOAT(175.8179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.6789999008178711), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-6.531999588012695), UNDEF(0x0), FLOAT(170.59100341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(-8.154998779296875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6201), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.489999771118164), UNDEF(0x0), FLOAT(-14.5), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['e45isu02', UNDEF(0x0), FLOAT(2.297999382019043), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(-12.864997863769531), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55280', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKaiwa', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), INT(7), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1209), UNDEF(0x0), INT(1209), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5035), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The following day—', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Making use of the Merkabah II's superb", UNDEF(0x0), INT(10), UNDEF(0x0), 'Stigma-enhancing capabilities...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>As well as the efforts of roughly 100 Iscariot monks', UNDEF(0x0), INT(10), UNDEF(0x0), 'linking to the orbal net via numerous spiritual seals...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.01499999687075615), UNDEF(0x0), FLOAT(2.5399999618530273), UNDEF(0x0), FLOAT(-8.173999786376953), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.85099983215332), UNDEF(0x0), FLOAT(-6.276998519897461), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6399998664855957), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41158), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41265), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The Dominion Kevin Graham and his crew aboard', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Unit 5, and the Iscariot contingent led by', UNDEF(0x0), INT(10), UNDEF(0x0), 'Ashladd...', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>...cast a massive clairvoyance net over the entirety of', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Republic.', UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.3119993209838867), UNDEF(0x0), FLOAT(-1.4449996948242188), UNDEF(0x0), FLOAT(-13.012996673583984), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.4789996147155762), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.4709997177124023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.496999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-2.9759998321533203), UNDEF(0x0), FLOAT(-1.489999771118164), UNDEF(0x0), FLOAT(-12.579998016357422), UNDEF(0x0), FLOAT(130.2550048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M[#70sX232X2232X23222#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(17), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(6200), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6201), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55280', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(0.6809999942779541), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(1.7969999313354492), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.24699997901916504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42019), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42068), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.812000274658203), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4049997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(-0.2409999966621399), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.411998748779297), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.4789996147155762), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousa', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E[2#70w332[autoE2]]#M[#70sX232X22232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[33333332[autoE2]]#M[#70sX2232X232X232]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>With the data now acquired, Lapis, Nadia, Swin, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Rufus worked to analyze its contents—', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.096999168395996), UNDEF(0x0), FLOAT(-0.1979999542236328), UNDEF(0x0), FLOAT(-12.962997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.663997650146484), UNDEF(0x0), FLOAT(-35.631988525390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1469998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.12399959564209), UNDEF(0x0), FLOAT(-0.2239999771118164), UNDEF(0x0), FLOAT(-12.955997467041016), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.452999114990234), UNDEF(0x0), FLOAT(-34.628997802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.186999797821045), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6200), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[#70s32[autoE2]]#M[#70sX2232X232X232]#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[11111110[autoE0]]#M[#70sX232X232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(0.13799995183944702), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.227996826171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1479997634887695), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M[#70sX23222X232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>And in the light of early dawn, they were finally able', UNDEF(0x0), INT(10), UNDEF(0x0), "to ascertain Latoya Hamilton's current location.", UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_17_00

    CallFunction("EVENT_BEGIN", [INT(841)])
    CallFunction("camera_lookat", [FLOAT(0.022999994456768036), FLOAT(2.5769996643066406), FLOAT(-7.943998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.050998687744141), FLOAT(-5.476999282836914), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5119996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3chapter02b__02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3chapter03b__50', INT(1)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(6201), '', '', INT(0)])
    CallFunction("chr_create", [INT(6200), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6201), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6200), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(17), INT(16)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("chr_set_flag", [INT(23), INT(16)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("chr_set_flag", [INT(173), INT(16)])
    CallFunction("chr_set_flag", [INT(6201), INT(16)])
    CallFunction("chr_set_flag", [INT(6200), INT(16)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6200), '#E_2#M[#70sX232X2322X23222X232222#0x]#B_0'])
    CallFunction("chr_face", [INT(6201), '#E_2#M_2#B_0'])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(23), FLOAT(0.04999999701976776), FLOAT(1.299999713897705), FLOAT(-0.2999999523162842), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(501), INT(23), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(0.13499999046325684), FLOAT(1.0), FLOAT(-5.923999786376953), FLOAT(177.1219482421875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(0.6740000247955322), FLOAT(1.0), FLOAT(-6.1829986572265625), FLOAT(190.3909912109375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-1.169999599456787), FLOAT(1.0), FLOAT(-6.322999954223633), FLOAT(175.8179931640625)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-0.6789999008178711), FLOAT(1.0), FLOAT(-6.531999588012695), FLOAT(170.59100341796875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(0.0), FLOAT(1.0), FLOAT(-8.154998779296875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6200), multiply(FLOAT(-0.3349999189376831), FLOAT(-1.0)), FLOAT(-1.5), add(multiply(FLOAT(13.73699951171875), FLOAT(-1.0)), INT(1)), add(FLOAT(51.332000732421875), INT(180))])
    CallFunction("chr_set_pos", [INT(6201), FLOAT(0.0), FLOAT(-1.489999771118164), FLOAT(-14.5), FLOAT(180.0)])
    CallFunction("OBJ_SET_POS", ['e45isu02', FLOAT(2.297999382019043), FLOAT(-1.5), FLOAT(-12.864997863769531), FLOAT(165.0)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvGoureiLoop', INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvTekosiLoop', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvUdegumiLoop', INT(0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEv55280', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvKaiwa', INT(-1), INT(1)])
    CallFunction("chr_look_chr", [INT(17), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(23), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("ui_open_calender", [INT(7), INT(11), INT(2), INT(7), INT(12), INT(3), INT(0), INT(1209), INT(1209)])
    CallFunction("ui_close_wait_calender", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(5035), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("Cmd_text_06", [INT(65535), '<C1>No dia seguinte—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Usando as soberbas capacidades da Merkabah II', INT(10), 'de aprimoramento de Estigma...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Assim como os esforços de cerca de 100 monges Iscariotes', INT(10), 'ligando-se à rede orbal via numerosos selos espirituais...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.01499999687075615), FLOAT(2.5399999618530273), FLOAT(-8.173999786376953), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.85099983215332), FLOAT(-6.276998519897461), FLOAT(4.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6399998664855957), INT(20), INT(2), INT(-1)])
    CallFunction("set_game_speed", [FLOAT(0.0), INT(0), INT(3), INT(1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(0.3999999761581421), FLOAT(200.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41158), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41265), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>O Dominium Kevin Graham e sua tripulação a bordo', INT(10), 'da Unidade 5, e o contingente Iscariotes liderado por', INT(10), 'Ashladd...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>...lançaram uma rede massiva de clarividência sobre toda a', INT(10), 'República.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("screen_blur_end", [INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(17), INT(8)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(2.3119993209838867), FLOAT(-1.4449996948242188), FLOAT(-13.012996673583984), FLOAT(165.0)])
    CallFunction("chr_set_pos", [INT(18), multiply(FLOAT(1.9609999656677246), FLOAT(-1.0)), FLOAT(-1.4789996147155762), multiply(FLOAT(13.078998565673828), FLOAT(-1.0)), add(FLOAT(97.85198974609375), INT(180))])
    CallFunction("chr_set_pos", [INT(23), multiply(FLOAT(0.6189999580383301), FLOAT(-1.0)), FLOAT(-1.4709997177124023), add(multiply(FLOAT(14.091999053955078), FLOAT(-1.0)), INT(1)), add(FLOAT(249.44097900390625), INT(180))])
    CallFunction("chr_set_pos", [INT(24), multiply(FLOAT(-1.6429996490478516), FLOAT(-1.0)), FLOAT(-1.496999740600586), multiply(FLOAT(12.631999969482422), FLOAT(-1.0)), add(FLOAT(334.948974609375), INT(180))])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-2.9759998321533203), FLOAT(-1.489999771118164), FLOAT(-12.579998016357422), FLOAT(130.2550048828125)])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M[#70sX232X2232X23222#0x]#B_0'])
    CallFunction("chr_look_chr", [INT(24), INT(17), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(18), INT(173), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(18), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(23), INT(6200), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(6200), INT(23), FLOAT(0.0)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(-10.0), FLOAT(40.0), FLOAT(0.0)])
    CallFunction("set_game_speed", [FLOAT(1.0), INT(0), INT(3), INT(1)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(6201), INT(2), 'AniEv55280', INT(0)])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvKeyboardSit', INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTekosiRyoteLoop', INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSianLoop', INT(-1), INT(1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(-0.30199992656707764), FLOAT(-1.0)), FLOAT(0.6809999942779541), multiply(FLOAT(11.802997589111328), FLOAT(-1.0)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [multiply(FLOAT(5.642000198364258), FLOAT(-1.0)), FLOAT(1.7969999313354492), multiply(FLOAT(4.226999282836914), FLOAT(-1.0)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.8149998188018799), FLOAT(-1.0)), FLOAT(-0.24699997901916504), multiply(FLOAT(12.56399917602539), FLOAT(-1.0)), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("sound_play_se", [INT(42019), FLOAT(-20.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42068), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvUdegumi', INT(-1), INT(1)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTekosiRyoteEnd', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvSianEnd', INT(-1), INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(2.538999557495117), FLOAT(-1.0)), FLOAT(-0.25), multiply(FLOAT(12.877998352050781), FLOAT(-1.0)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.812000274658203), add(FLOAT(84.81500244140625), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4049997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [multiply(FLOAT(2.5319995880126953), FLOAT(-1.0)), FLOAT(-0.2409999966621399), multiply(FLOAT(12.970996856689453), FLOAT(-1.0)), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.411998748779297), add(FLOAT(82.85498046875), INT(180)), FLOAT(-0.0), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(173), multiply(FLOAT(2.810999870300293), FLOAT(-1.0)), FLOAT(-1.4789996147155762), multiply(FLOAT(12.805000305175781), FLOAT(-1.0)), add(FLOAT(310.2550048828125), INT(180))])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvPhoneSousa', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(173), '#E[2#70w332[autoE2]]#M[#70sX232X22232X2]#B_0'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvTeburi', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(18), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(18), '#E[33333332[autoE2]]#M[#70sX2232X232X232]#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(65535), '<C1>Com os dados agora adquiridos, Lapis, Nadia, Swin e', INT(10), 'Rufus trabalharam para analisar seu conteúdo—'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.096999168395996), FLOAT(-0.1979999542236328), FLOAT(-12.962997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.663997650146484), FLOAT(-35.631988525390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1469998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.12399959564209), FLOAT(-0.2239999771118164), FLOAT(-12.955997467041016), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.452999114990234), FLOAT(-34.628997802734375), FLOAT(-0.0), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.186999797821045), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(6200), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(6200), INT(2), 'AniEvWait', FLOAT(0.5)])
    CallFunction("chr_face", [INT(17), '#E[#70s32[autoE2]]#M[#70sX2232X232X232]#B[3]'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("CHR_HEAD_YES", [INT(24), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(24), '#E[11111110[autoE0]]#M[#70sX232X232X2]#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [multiply(FLOAT(0.5449998378753662), FLOAT(-1.0)), FLOAT(0.13799995183944702), add(multiply(FLOAT(14.0989990234375), FLOAT(-1.0)), INT(1)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.227996826171875), add(FLOAT(21.774993896484375), INT(180)), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1479997634887695), INT(15), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(23), '#E_2#M[#70sX23222X232X2]#B_0'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiTeburi'])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("chr_face", [INT(23), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(90), FLOAT(0.7999999523162842)])
    CallFunction("chr_set_look_ik_influence", [INT(23), FLOAT(0.19999998807907104), FLOAT(0.7999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    Command("Cmd_text_06", [INT(65535), '<C1>E sob a luz do amanhecer, eles finalmente conseguiram', INT(10), 'determinar a localização atual de Latoya Hamilton.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x32ff7
    set_current_function("EV_03B_17_00_END")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03B_17_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3301b
    set_current_function("EV_04_13_05")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1042), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-54.17698669433594), UNDEF(0x0), FLOAT(-982.61279296875), UNDEF(0x0), FLOAT(44.8489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-112.5780029296875), UNDEF(0x0), FLOAT(-642.02783203125), UNDEF(0x0), FLOAT(99.37698364257812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), 'event/ev3my00_00_00_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), 'event/ev3my00_00_00_09b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'vplane080', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0), 'chr5401_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), 'e4400', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), 'Up_Point', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(185), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55260', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2000.10595703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3056), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2500.6806640625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(600), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-66.18499755859375), UNDEF(0x0), FLOAT(-476.14892578125), UNDEF(0x0), FLOAT(57.930999755859375), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-199.44195556640625), UNDEF(0x0), FLOAT(-888.27197265625), UNDEF(0x0), FLOAT(185.54498291015625), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(424), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.125), UNDEF(0x0), FLOAT(1.0460000038146973), UNDEF(0x0), FLOAT(0.13599997758865356), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.21699994802474976), UNDEF(0x0), FLOAT(104.52798461914062), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8399999141693115), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(185), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1769999861717224), UNDEF(0x0), FLOAT(1.0159997940063477), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(185), UNDEF(0x0), '<#E[6]#e[H]#M[FFFFFFFFFFFFFFFFFFFFFFFFFF4]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40036), UNDEF(0x0), '(Kh... Training with Marduk and Ikaruga sure', UNDEF(0x0), INT(10), UNDEF(0x0), 'paid off.)', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04899999499320984), UNDEF(0x0), FLOAT(1.0799999237060547), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.974998474121094), UNDEF(0x0), FLOAT(148.760986328125), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7389998435974121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42012), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_05

    CallFunction("EVENT_BEGIN", [INT(1042)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-54.17698669433594), FLOAT(-982.61279296875), FLOAT(44.8489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-112.5780029296875), FLOAT(-642.02783203125), FLOAT(99.37698364257812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3054), 'event/ev3my00_00_00_09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3056), 'event/ev3my00_00_00_09b', INT(1)])
    CallFunction("chr_create", [INT(185), '', '', INT(0)])
    CallFunction("chr_create", [INT(40603), 'vplane080', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(40601), 'chrx010', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(185), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40603), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(185), 'chr5401_c01', INT(0)])
    CallFunction("chr_attach_load_model", [INT(40601), INT(0), 'e4400', INT(0)])
    CallFunction("chr_attach_obj", [INT(40601), INT(0), 'Up_Point', ''])
    Command("SetAnimation", [INT(185), INT(2), 'AniEv55260', INT(0)])
    CallFunction("CHR_ERASE", [INT(185)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("chr_set_pos", [INT(40603), FLOAT(0.0), FLOAT(-2000.10595703125), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("effect_play", [INT(65535), INT(3054), INT(551), INT(128), FLOAT(2.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(551), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3056), INT(552), INT(128), FLOAT(3.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(552), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(4.5), FLOAT(4.5), FLOAT(4.5), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40603), FLOAT(0.0), FLOAT(2500.6806640625), FLOAT(0.0), INT(600), INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-66.18499755859375), FLOAT(-476.14892578125), FLOAT(57.930999755859375), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-199.44195556640625), FLOAT(-888.27197265625), FLOAT(185.54498291015625), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_OFF", [])
    CallFunction("SOUND_PLAY_BGM", [INT(424), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_play_se", [INT(41535), FLOAT(2.0), INT(2), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42158), FLOAT(0.0), INT(2), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_se", [INT(41535), INT(2)])
    CallFunction("sound_set_se_volume", [INT(42158), FLOAT(-6.0), INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.125), FLOAT(1.0460000038146973), FLOAT(0.13599997758865356), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.21699994802474976), FLOAT(104.52798461914062), FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8399999141693115), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(185)])
    CallFunction("CHR_SHOW", [INT(40601)])
    CallFunction("sound_play_se", [INT(42012), FLOAT(-6.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41535), FLOAT(-3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.5), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_vibrate", [FLOAT(0.0299999937415123), FLOAT(0.0299999937415123), INT(0), INT(0), INT(1), INT(0), INT(2), divide(INT(1), INT(10)), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.1769999861717224), FLOAT(1.0159997940063477), FLOAT(-0.04999999701976776), INT(2), INT(3), INT(-1)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(185), '<#E[6]#e[H]#M[FFFFFFFFFFFFFFFFFFFFFFFFFF4]#B_0>', INT(11), INT(40036), '(Kh... Treinar com a Marduk e a Ikaruga com certeza', INT(10), 'valeu a pena.)'])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(0.04899999499320984), FLOAT(1.0799999237060547), FLOAT(-0.19999998807907104), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.974998474121094), FLOAT(148.760986328125), FLOAT(20.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7389998435974121), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("sound_stop_se", [INT(41535), INT(1)])
    CallFunction("sound_stop_se", [INT(42012), INT(1)])
    CallFunction("sound_stop_se", [INT(42158), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33a95
    set_current_function("EV_04_13_05_END")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_05_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33ab9
    set_current_function("EV_04_13_14_JOINT_ROT")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_JOINT_ROT

    CallFunction("chr_set_joint_rot", [INT(65534), 'world', LoadVar("PARAM_5"), INT(0), LoadVar("PARAM_4"), INT(0), LoadVar("PARAM_3"), INT(3)])
    CallFunction("wait", [LoadVar("PARAM_3")])
    CallFunction("chr_set_joint_rot", [INT(65534), 'world', LoadVar("PARAM_2"), INT(0), LoadVar("PARAM_1"), INT(0), LoadVar("PARAM_0"), INT(3)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33b50
    set_current_function("EV_04_13_14_ENEMY_STOP_EFF")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_ENEMY_STOP_EFF

    CallFunction("effect_stop", [LoadVar("PARAM_0"), INT(0), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [LoadVar("PARAM_0"), INT(1), INT(0), FLOAT(0.0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33ba7
    set_current_function("EV_04_13_14_ALL_ENEMY_PLAY_EFF")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40511), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40512), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40513), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40514), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40516), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40517), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40518), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40519), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40520), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40521), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40609), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40610), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40611), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40612), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40613), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40614), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40615), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40616), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40617), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40618), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40619), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40620), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40621), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

#Instructions EV_04_13_14_ALL_ENEMY_PLAY_EFF

    Command("SetAnimation", [INT(40501), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40502), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40503), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40504), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40505), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40506), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40507), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40508), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40509), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40510), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40511), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40512), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40513), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40514), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40515), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40516), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40517), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40518), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40519), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40520), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40521), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40601), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40602), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40603), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40604), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40605), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40606), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40607), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40608), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40609), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40610), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40611), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40612), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40613), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40614), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40615), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40616), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40617), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40618), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40619), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40620), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40621), INT(3), 'InitEffPlay'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x33fa0
    set_current_function("EV_04_13_14_ALL_ENEMY_STOP_EFF")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_ALL_ENEMY_STOP_EFF

    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40501)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40502)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40503)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40504)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40505)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40506)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40507)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40508)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40509)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40510)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40511)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40512)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40513)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40514)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40515)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40516)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40517)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40518)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40519)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40520)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40521)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40601)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40602)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40603)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40604)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40605)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40606)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40607)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40608)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40609)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40610)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40611)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40612)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40613)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40614)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40615)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40616)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40617)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40618)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40619)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40620)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40621)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3431b
    set_current_function("EV_04_13_14_GUNSHIP_GUN")
    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), FLOAT(14.5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_GUNSHIP_GUN

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("wait", [LoadVar("PARAM_1")])

    Label("Loc_16")

    JumpWhenFalse("Loc_9", INT(1))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("rand", [FLOAT(0.0), FLOAT(2.0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    JumpWhenFalse("Loc_10", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_10")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_11", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_11")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_12", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_12")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_13", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_13")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_14", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_14")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_15", LoadVar("PARAM_0"))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(-2), INT(65534), INT(0), FLOAT(2.299999237060547), FLOAT(14.5), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'world', INT(3)])

    Label("Loc_15")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JUMP('Loc_16')

    Label("Loc_9")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34765
    set_current_function("EV_04_13_14_ALBA_LASER")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(527), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(12.699996948242188), UNDEF(0x0), FLOAT(5.539999008178711), UNDEF(0x0), FLOAT(-6.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(528), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-12.699996948242188), UNDEF(0x0), FLOAT(5.539999008178711), UNDEF(0x0), FLOAT(-6.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(529), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(12.699996948242188), UNDEF(0x0), FLOAT(3.049999237060547), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(530), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-12.699996948242188), UNDEF(0x0), FLOAT(3.049999237060547), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_ALBA_LASER


    Label("Loc_18")

    JumpWhenFalse("Loc_17", INT(1))
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(527), INT(65534), FLOAT(12.699996948242188), FLOAT(5.539999008178711), FLOAT(-6.099998474121094), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(528), INT(65534), FLOAT(-12.699996948242188), FLOAT(5.539999008178711), FLOAT(-6.099998474121094), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(529), INT(65534), FLOAT(12.699996948242188), FLOAT(3.049999237060547), FLOAT(-6.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(530), INT(65534), FLOAT(-12.699996948242188), FLOAT(3.049999237060547), FLOAT(-6.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    JUMP('Loc_18')

    Label("Loc_17")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34964
    set_current_function("EV_04_13_14_ALBA_MISSILE")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(500), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(23.897994995117188), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(501), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(23.897994995117188), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(502), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(23.12799835205078), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(503), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(23.12799835205078), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(22.347999572753906), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(505), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(22.347999572753906), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(506), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(21.599998474121094), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(507), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(21.599998474121094), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(508), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(20.816993713378906), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(509), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(20.816993713378906), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(510), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(20.041000366210938), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(511), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.3899993896484375), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(20.041000366210938), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(512), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(19.27399444580078), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(513), UNDEF(0x0), INT(65534), UNDEF(0x0), FLOAT(-4.715000152587891), UNDEF(0x0), FLOAT(13.689998626708984), UNDEF(0x0), FLOAT(19.27399444580078), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_ALBA_MISSILE

    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(500), INT(65534), FLOAT(4.715000152587891), FLOAT(13.689998626708984), FLOAT(23.897994995117188), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(501), INT(65534), FLOAT(-4.715000152587891), FLOAT(13.689998626708984), FLOAT(23.897994995117188), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(502), INT(65534), FLOAT(4.3899993896484375), FLOAT(13.689998626708984), FLOAT(23.12799835205078), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(503), INT(65534), FLOAT(-4.3899993896484375), FLOAT(13.689998626708984), FLOAT(23.12799835205078), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(504), INT(65534), FLOAT(4.715000152587891), FLOAT(13.689998626708984), FLOAT(22.347999572753906), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(505), INT(65534), FLOAT(-4.715000152587891), FLOAT(13.689998626708984), FLOAT(22.347999572753906), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(506), INT(65534), FLOAT(4.3899993896484375), FLOAT(13.689998626708984), FLOAT(21.599998474121094), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(507), INT(65534), FLOAT(-4.3899993896484375), FLOAT(13.689998626708984), FLOAT(21.599998474121094), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(508), INT(65534), FLOAT(4.715000152587891), FLOAT(13.689998626708984), FLOAT(20.816993713378906), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(509), INT(65534), FLOAT(-4.715000152587891), FLOAT(13.689998626708984), FLOAT(20.816993713378906), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(510), INT(65534), FLOAT(4.3899993896484375), FLOAT(13.689998626708984), FLOAT(20.041000366210938), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(511), INT(65534), FLOAT(-4.3899993896484375), FLOAT(13.689998626708984), FLOAT(20.041000366210938), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(512), INT(65534), FLOAT(4.715000152587891), FLOAT(13.689998626708984), FLOAT(19.27399444580078), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(513), INT(65534), FLOAT(-4.715000152587891), FLOAT(13.689998626708984), FLOAT(19.27399444580078), INT(-90), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34ffd
    set_current_function("EV_04_13_14_FAR_LASER")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions EV_04_13_14_FAR_LASER

    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(-2), LoadVar("PARAM_2"), LoadVar("PARAM_1"), subtract(LoadVar("PARAM_0"), INT(500)), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_20")

    JumpWhenFalse("Loc_19", INT(1))
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(-2), LoadVar("PARAM_2"), LoadVar("PARAM_1"), subtract(LoadVar("PARAM_0"), INT(500)), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    JUMP('Loc_20')

    Label("Loc_19")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35104
    set_current_function("EV_04_13_14_FAR_BTL")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(-2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EV_04_13_14_FAR_BTL


    Label("Loc_22")

    JumpWhenFalse("Loc_21", INT(1))
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(300.0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(50.0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(300.0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("rand", [FLOAT(0.19999998807907104), FLOAT(0.34999990463256836)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3012), INT(-2), add(LoadVar("PARAM_2"), LoadVar("VAR_3")), add(LoadVar("PARAM_1"), LoadVar("VAR_4")), add(LoadVar("PARAM_0"), LoadVar("VAR_5")), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0)])
    CallFunction("wait", [LoadVar("VAR_6")])
    POP(16)
    JUMP('Loc_22')

    Label("Loc_21")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35241
    set_current_function("EV_04_13_14")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(1051), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3final__051', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3final__050', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3final__050b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle/ryu08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/ev3final__052', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3final__053', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'event/evrid_000', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/evrid_002', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'battle/npca0000_0', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'battle/atk_chr5003_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'battle/atk_mon3018_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/evbom000', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'event/evbom003', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'event/ev3final__050c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vplane011', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vplane011', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vplane011', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), 'vplane020', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), '', UNDEF(0x0), 'mon3018', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40567), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40568), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40569), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40570), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40571), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(502), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), 'world', UNDEF(0x0), INT(-2), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'world', UNDEF(0x0), INT(-3), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'world', UNDEF(0x0), INT(-3), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), '', UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(40302), UNDEF(0x0), FLOAT(-6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), 'world', UNDEF(0x0), INT(40304), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), FLOAT(-808.5068359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), FLOAT(-859.803955078125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), FLOAT(-922.8779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(18.425994873046875), UNDEF(0x0), FLOAT(-758.1318359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(12.779998779296875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(3.684999465942383), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(30.27899932861328), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-19.40399932861328), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(351.208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-31.65899658203125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.746999740600586), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(2.408999443054199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(9.317996978759766), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-38.24598693847656), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(357.0289306640625), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-27.422996520996094), UNDEF(0x0), FLOAT(-777.3798828125), UNDEF(0x0), FLOAT(16.472999572753906), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-1.371999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(17.02899932861328), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-27.787994384765625), UNDEF(0x0), FLOAT(-851.58984375), UNDEF(0x0), FLOAT(11.571998596191406), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(23.64299774169922), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(12.935997009277344), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-6.754999160766602), UNDEF(0x0), FLOAT(-793.968017578125), UNDEF(0x0), FLOAT(6.771999359130859), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(7.328998565673828), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(356.7080078125), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(244.36199951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(58.38999938964844), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(277.010009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(102.62997436523438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(246.00396728515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(286.5799560546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(242.29296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(200.46099853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(276.906005859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(176.80096435546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(-110.302978515625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(199.19000244140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(181.740966796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(76.06298828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(288.85791015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(-50.852996826171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(266.7939453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(31.264999389648438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(289.8599853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(33.18699645996094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(188.86199951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(216.7259521484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(-20.56999969482422), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(242.29498291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(-3.758999824523926), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(205.3909912109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(245.0789794921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(-100.38998413085938), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(270.366943359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(-16.672996520996094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(300.85595703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(284.8089599609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(0.21599996089935303), UNDEF(0x0), FLOAT(5.222999572753906), UNDEF(0x0), FLOAT(-0.2409999966621399), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.639999389648438), UNDEF(0x0), FLOAT(-87.91998291015625), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.005996704101562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.924999713897705), UNDEF(0x0), FLOAT(5.313999176025391), UNDEF(0x0), FLOAT(4.967998504638672), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.319999694824219), UNDEF(0x0), FLOAT(-84.44000244140625), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.912994384765625), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.599998474121094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(98.69998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.69998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.19998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(98.29998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.29998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(97.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.29998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(98.19998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(99.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(102.0999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(103.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(99.39999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(100.39999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(99.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(100.5999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(99.0999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(102.19998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(97.19998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(101.89999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40511), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40512), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40513), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40514), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40516), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40517), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40518), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40519), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40520), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40521), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40609), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40610), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40611), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40612), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40613), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40614), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40615), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40616), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40617), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40618), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40619), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40620), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40621), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(700), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.059999465942383), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.59999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.199996948242188), UNDEF(0x0), FLOAT(-87.07998657226562), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(5.224998474121094), UNDEF(0x0), FLOAT(3.045999526977539), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.69300079345703), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(301.7698974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.069999694824219), UNDEF(0x0), FLOAT(-5.319999694824219), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(694.60498046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(49.35398864746094), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.09000015258789), UNDEF(0x0), FLOAT(-2.9200000762939453), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(876.7099609375), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3000.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(41535), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(626.600830078125), UNDEF(0x0), FLOAT(331.5458984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(58.38999938964844), UNDEF(0x0), FLOAT(661.60400390625), UNDEF(0x0), FLOAT(357.9249267578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(102.62997436523438), UNDEF(0x0), FLOAT(559.16796875), UNDEF(0x0), FLOAT(341.449951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(579.551025390625), UNDEF(0x0), FLOAT(376.783935546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(589.031982421875), UNDEF(0x0), FLOAT(332.864990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), FLOAT(651.56201171875), UNDEF(0x0), FLOAT(288.7769775390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(543.0), UNDEF(0x0), FLOAT(377.554931640625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(699.90185546875), UNDEF(0x0), FLOAT(249.2349853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(-110.302978515625), UNDEF(0x0), FLOAT(692.23291015625), UNDEF(0x0), FLOAT(284.803955078125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(721.169921875), UNDEF(0x0), FLOAT(258.2760009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(730.599853515625), UNDEF(0x0), FLOAT(363.3939208984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(-50.852996826171875), UNDEF(0x0), FLOAT(651.69189453125), UNDEF(0x0), FLOAT(357.2889404296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(31.264999389648438), UNDEF(0x0), FLOAT(494.1279296875), UNDEF(0x0), FLOAT(400.8409423828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(33.18699645996094), UNDEF(0x0), FLOAT(515.86181640625), UNDEF(0x0), FLOAT(289.5909423828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(628.414794921875), UNDEF(0x0), FLOAT(303.471923828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(-20.56999969482422), UNDEF(0x0), FLOAT(569.544921875), UNDEF(0x0), FLOAT(335.77490234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(-3.758999824523926), UNDEF(0x0), FLOAT(714.875), UNDEF(0x0), FLOAT(276.9110107421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(633.052978515625), UNDEF(0x0), FLOAT(333.5699462890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(-100.38998413085938), UNDEF(0x0), FLOAT(601.2490234375), UNDEF(0x0), FLOAT(367.972900390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(-16.672996520996094), UNDEF(0x0), FLOAT(726.140869140625), UNDEF(0x0), FLOAT(378.8218994140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(605.5859375), UNDEF(0x0), FLOAT(378.368896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(488.2039794921875), UNDEF(0x0), FLOAT(290.4259033203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(2.621999740600586), UNDEF(0x0), FLOAT(602.2548828125), UNDEF(0x0), FLOAT(201.48699951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(1.6409997940063477), UNDEF(0x0), FLOAT(638.473876953125), UNDEF(0x0), FLOAT(461.27392578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(162.10296630859375), UNDEF(0x0), FLOAT(539.19482421875), UNDEF(0x0), FLOAT(372.8599853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(-191.6219482421875), UNDEF(0x0), FLOAT(751.202880859375), UNDEF(0x0), FLOAT(300.9599609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(93.63299560546875), UNDEF(0x0), FLOAT(471.64697265625), UNDEF(0x0), FLOAT(263.989990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(-98.60498046875), UNDEF(0x0), FLOAT(557.517822265625), UNDEF(0x0), FLOAT(238.39898681640625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(162.595947265625), UNDEF(0x0), FLOAT(738.14990234375), UNDEF(0x0), FLOAT(274.906982421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(-114.0159912109375), UNDEF(0x0), FLOAT(724.076904296875), UNDEF(0x0), FLOAT(432.6839599609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), FLOAT(95.77398681640625), UNDEF(0x0), FLOAT(880.554931640625), UNDEF(0x0), FLOAT(184.99200439453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), FLOAT(126.75997924804688), UNDEF(0x0), FLOAT(661.7998046875), UNDEF(0x0), FLOAT(397.4749755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), FLOAT(-127.59597778320312), UNDEF(0x0), FLOAT(510.3909912109375), UNDEF(0x0), FLOAT(263.4949951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), FLOAT(81.93399047851562), UNDEF(0x0), FLOAT(783.33984375), UNDEF(0x0), FLOAT(271.1409912109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(837.072021484375), UNDEF(0x0), FLOAT(365.740966796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), FLOAT(-92.87197875976562), UNDEF(0x0), FLOAT(827.1669921875), UNDEF(0x0), FLOAT(334.1739501953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(807.35986328125), UNDEF(0x0), FLOAT(358.9569091796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), FLOAT(-61.04399108886719), UNDEF(0x0), FLOAT(783.114990234375), UNDEF(0x0), FLOAT(314.1959228515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), FLOAT(-17.808998107910156), UNDEF(0x0), FLOAT(853.291015625), UNDEF(0x0), FLOAT(380.281982421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), FLOAT(24.995994567871094), UNDEF(0x0), FLOAT(881.11083984375), UNDEF(0x0), FLOAT(271.4129638671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), FLOAT(-18.751998901367188), UNDEF(0x0), FLOAT(928.783935546875), UNDEF(0x0), FLOAT(309.741943359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), FLOAT(-78.68399047851562), UNDEF(0x0), FLOAT(871.77294921875), UNDEF(0x0), FLOAT(221.4599609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-298.447998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(441.364990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(437.1239013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(80.677001953125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(469.510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-202.27996826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(329.1309814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(333.7650146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(443.48193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-16.516998291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(342.222900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-223.43499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(322.116943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-183.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(380.282958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(347.906982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(469.510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-384.8590087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(405.5289306640625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(-396.7340087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(436.1658935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-7), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(5), UNDEF(0x0), INT(-3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(-13), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-4), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-12), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-5), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(-15), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-5), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(-15), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-12), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(13), UNDEF(0x0), FLOAT(3.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-5), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-3), UNDEF(0x0), INT(-12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-5), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(-18), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-8), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(-22), UNDEF(0x0), INT(-7), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(-5), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(-18), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(512), UNDEF(0x0), INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(513), UNDEF(0x0), INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(514), UNDEF(0x0), INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(515), UNDEF(0x0), INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41239), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40654), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41239), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(2.7239999771118164), UNDEF(0x0), FLOAT(14.454998016357422), UNDEF(0x0), FLOAT(23.388999938964844), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2899999618530273), UNDEF(0x0), FLOAT(-86.75997924804688), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.31599426269531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.246999740600586), UNDEF(0x0), FLOAT(13.10799789428711), UNDEF(0x0), FLOAT(20.240997314453125), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.329999923706055), UNDEF(0x0), FLOAT(-85.07998657226562), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.144989013671875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(800.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-100.0), UNDEF(0x0), FLOAT(12.525997161865234), UNDEF(0x0), FLOAT(-719.385986328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(146.88897705078125), UNDEF(0x0), FLOAT(12.525997161865234), UNDEF(0x0), FLOAT(-770.682861328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-371.3099365234375), UNDEF(0x0), FLOAT(12.525997161865234), UNDEF(0x0), FLOAT(-833.7568359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(-55.96199035644531), UNDEF(0x0), FLOAT(-22.722999572753906), UNDEF(0x0), FLOAT(-1099.36865234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(-190.78594970703125), UNDEF(0x0), FLOAT(-3.0169992446899414), UNDEF(0x0), FLOAT(-732.3349609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(184.45599365234375), UNDEF(0x0), FLOAT(-17.837997436523438), UNDEF(0x0), FLOAT(-1021.386962890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(-238.73095703125), UNDEF(0x0), FLOAT(-20.29399871826172), UNDEF(0x0), FLOAT(-1138.2236328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(13.627998352050781), UNDEF(0x0), FLOAT(-58.753997802734375), UNDEF(0x0), FLOAT(-897.77783203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(-427.9649658203125), UNDEF(0x0), FLOAT(23.589996337890625), UNDEF(0x0), FLOAT(-1064.546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(-319.0919189453125), UNDEF(0x0), FLOAT(-2.49899959564209), UNDEF(0x0), FLOAT(-877.058837890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-345.39794921875), UNDEF(0x0), FLOAT(-38.49699401855469), UNDEF(0x0), FLOAT(-1406.296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(-216.21197509765625), UNDEF(0x0), FLOAT(-110.42498779296875), UNDEF(0x0), FLOAT(-1421.6826171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(149.7989501953125), UNDEF(0x0), FLOAT(-11.364997863769531), UNDEF(0x0), FLOAT(-1230.65576171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(-113.15298461914062), UNDEF(0x0), FLOAT(-22.52099609375), UNDEF(0x0), FLOAT(-1253.3046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-511.7698974609375), UNDEF(0x0), FLOAT(-10.24599838256836), UNDEF(0x0), FLOAT(-1206.85595703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(99.36398315429688), UNDEF(0x0), FLOAT(45.48500061035156), UNDEF(0x0), FLOAT(-703.1279296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(21.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(20.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(183.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(190.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(177.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(198.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(193.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(196.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(181.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(190.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(173.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(175.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(526), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(527), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41472), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(40654), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(96.28500366210938), UNDEF(0x0), FLOAT(279.343994140625), UNDEF(0x0), FLOAT(798.807861328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(82.48397827148438), UNDEF(0x0), FLOAT(173.74896240234375), UNDEF(0x0), FLOAT(473.1219482421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(74.38497924804688), UNDEF(0x0), FLOAT(334.4449462890625), UNDEF(0x0), FLOAT(727.684814453125), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(85.864990234375), UNDEF(0x0), FLOAT(329.971923828125), UNDEF(0x0), FLOAT(719.663818359375), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(800.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(700), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(589.031982421875), UNDEF(0x0), FLOAT(910.223876953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(730.599853515625), UNDEF(0x0), FLOAT(958.343994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(559.16796875), UNDEF(0x0), FLOAT(934.121826171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(543.0), UNDEF(0x0), FLOAT(952.669921875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(626.600830078125), UNDEF(0x0), FLOAT(917.02783203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(628.414794921875), UNDEF(0x0), FLOAT(886.23583984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(633.052978515625), UNDEF(0x0), FLOAT(925.331787109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(605.5859375), UNDEF(0x0), FLOAT(971.927001953125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(579.551025390625), UNDEF(0x0), FLOAT(967.19482421875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(721.169921875), UNDEF(0x0), FLOAT(842.390869140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(488.2039794921875), UNDEF(0x0), FLOAT(875.433837890625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(837.072021484375), UNDEF(0x0), FLOAT(953.02197265625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(807.35986328125), UNDEF(0x0), FLOAT(947.139892578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(699.90185546875), UNDEF(0x0), FLOAT(840.56494140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(526.139892578125), UNDEF(0x0), FLOAT(921.31396484375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(435.4859619140625), UNDEF(0x0), FLOAT(891.886962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(354.1529541015625), UNDEF(0x0), FLOAT(784.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(321.239013671875), UNDEF(0x0), FLOAT(494.0579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(618.426025390625), UNDEF(0x0), FLOAT(978.122802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(464.0069580078125), UNDEF(0x0), FLOAT(958.512939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(355.427001953125), UNDEF(0x0), FLOAT(812.845947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(114.010986328125), UNDEF(0x0), FLOAT(319.0198974609375), UNDEF(0x0), FLOAT(524.73681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(525.0478515625), UNDEF(0x0), FLOAT(940.137939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(438.3289794921875), UNDEF(0x0), FLOAT(925.349853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(338.3109130859375), UNDEF(0x0), FLOAT(757.544921875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(308.281005859375), UNDEF(0x0), FLOAT(516.48779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(520.4580078125), UNDEF(0x0), FLOAT(956.64501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(395.3489990234375), UNDEF(0x0), FLOAT(953.429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(286.5289306640625), UNDEF(0x0), FLOAT(800.682861328125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-42.66899108886719), UNDEF(0x0), FLOAT(240.719970703125), UNDEF(0x0), FLOAT(498.56201171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(561.074951171875), UNDEF(0x0), FLOAT(928.10791015625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(415.3939208984375), UNDEF(0x0), FLOAT(889.02783203125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(324.1658935546875), UNDEF(0x0), FLOAT(730.076904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(6.3769989013671875), UNDEF(0x0), FLOAT(277.1009521484375), UNDEF(0x0), FLOAT(497.1329345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(566.89501953125), UNDEF(0x0), FLOAT(978.75), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(429.9239501953125), UNDEF(0x0), FLOAT(917.176025390625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(300.8179931640625), UNDEF(0x0), FLOAT(735.0048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-13.079998016357422), UNDEF(0x0), FLOAT(259.44091796875), UNDEF(0x0), FLOAT(530.511962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(543.136962890625), UNDEF(0x0), FLOAT(973.615966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(406.958984375), UNDEF(0x0), FLOAT(909.89697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(328.3109130859375), UNDEF(0x0), FLOAT(753.23779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(286.7349853515625), UNDEF(0x0), FLOAT(506.91796875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(560.345947265625), UNDEF(0x0), FLOAT(870.7490234375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(424.0570068359375), UNDEF(0x0), FLOAT(842.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(344.6239013671875), UNDEF(0x0), FLOAT(737.083984375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(54.79399108886719), UNDEF(0x0), FLOAT(299.7659912109375), UNDEF(0x0), FLOAT(527.52490234375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(584.241943359375), UNDEF(0x0), FLOAT(997.60302734375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(443.8919677734375), UNDEF(0x0), FLOAT(909.933837890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(361.4749755859375), UNDEF(0x0), FLOAT(749.43701171875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(96.75799560546875), UNDEF(0x0), FLOAT(310.4110107421875), UNDEF(0x0), FLOAT(506.4619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(648.392822265625), UNDEF(0x0), FLOAT(975.1689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(486.5059814453125), UNDEF(0x0), FLOAT(930.740966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(369.5069580078125), UNDEF(0x0), FLOAT(756.40087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(22.12799835205078), UNDEF(0x0), FLOAT(301.388916015625), UNDEF(0x0), FLOAT(522.619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(480.7239990234375), UNDEF(0x0), FLOAT(876.7529296875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(351.7869873046875), UNDEF(0x0), FLOAT(829.52587890625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(276.7178955078125), UNDEF(0x0), FLOAT(714.872802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-21.703994750976562), UNDEF(0x0), FLOAT(229.88299560546875), UNDEF(0x0), FLOAT(513.06689453125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(529.68994140625), UNDEF(0x0), FLOAT(903.643798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(368.6669921875), UNDEF(0x0), FLOAT(836.14892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(261.118896484375), UNDEF(0x0), FLOAT(659.544921875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-60.347991943359375), UNDEF(0x0), FLOAT(221.64398193359375), UNDEF(0x0), FLOAT(499.56298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(559.751953125), UNDEF(0x0), FLOAT(938.2568359375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(414.9439697265625), UNDEF(0x0), FLOAT(888.995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(334.8179931640625), UNDEF(0x0), FLOAT(722.89892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(283.137939453125), UNDEF(0x0), FLOAT(518.683837890625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), FLOAT(520.364990234375), UNDEF(0x0), FLOAT(903.239990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), FLOAT(386.94091796875), UNDEF(0x0), FLOAT(878.8330078125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), FLOAT(284.3529052734375), UNDEF(0x0), FLOAT(745.8408203125), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-35.66499328613281), UNDEF(0x0), FLOAT(230.74395751953125), UNDEF(0x0), FLOAT(588.014892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(567.35400390625), UNDEF(0x0), FLOAT(863.93701171875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(412.8590087890625), UNDEF(0x0), FLOAT(820.73681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(301.6309814453125), UNDEF(0x0), FLOAT(712.826904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(254.51995849609375), UNDEF(0x0), FLOAT(554.962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), 'world', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_JOINT_ROT', UNDEF(0x0), INT(110), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(-0.8299999237060547), UNDEF(0x0), FLOAT(3.809999465942383), UNDEF(0x0), FLOAT(14.493000030517578), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.966999053955078), UNDEF(0x0), FLOAT(-106.65798950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.74899673461914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6619999408721924), UNDEF(0x0), FLOAT(3.190999984741211), UNDEF(0x0), FLOAT(11.833999633789062), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.086997985839844), UNDEF(0x0), FLOAT(-113.61798095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.58599853515625), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(700), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40556), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40558), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40562), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40563), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40564), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(-55.96199035644531), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(-51.5419921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(-238.73095703125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(-427.9649658203125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(-140.44195556640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-345.39794921875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-511.7698974609375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(27.894996643066406), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(166.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(157.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(172.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(163.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(162.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(514), UNDEF(0x0), INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(515), UNDEF(0x0), INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42188), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(526), UNDEF(0x0), INT(40560), UNDEF(0x0), FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40555), UNDEF(0x0), FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40559), UNDEF(0x0), FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.057999998331069946), UNDEF(0x0), FLOAT(3.5769996643066406), UNDEF(0x0), FLOAT(12.916999816894531), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.246997833251953), UNDEF(0x0), FLOAT(-117.65798950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.924999237060547), UNDEF(0x0), INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40554), UNDEF(0x0), FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40566), UNDEF(0x0), FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40565), UNDEF(0x0), FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40557), UNDEF(0x0), FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(1.9449996948242188), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(-5.282999038696289), UNDEF(0x0), FLOAT(7.232999801635742), UNDEF(0x0), FLOAT(3.8929996490478516), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0329999923706055), UNDEF(0x0), FLOAT(-68.77798461914062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.30699920654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(4.730998992919922), UNDEF(0x0), FLOAT(2.482999801635742), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.71299934387207), UNDEF(0x0), FLOAT(-71.53799438476562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.55500030517578), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40511), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40518), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40521), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40614), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40616), UNDEF(0x0), INT(2), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(22.190994262695312), UNDEF(0x0), FLOAT(-17.044998168945312), UNDEF(0x0), FLOAT(660.19287109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(77.62997436523438), UNDEF(0x0), FLOAT(-35.13299560546875), UNDEF(0x0), FLOAT(632.2587890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-71.15798950195312), UNDEF(0x0), FLOAT(-29.672996520996094), UNDEF(0x0), FLOAT(672.307861328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(54.79798889160156), UNDEF(0x0), FLOAT(-10.847000122070312), UNDEF(0x0), FLOAT(634.255859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(6.94999885559082), UNDEF(0x0), FLOAT(-38.891998291015625), UNDEF(0x0), FLOAT(717.620849609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-32.92498779296875), UNDEF(0x0), FLOAT(-57.39299011230469), UNDEF(0x0), FLOAT(695.2919921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(-33.19200134277344), UNDEF(0x0), FLOAT(-22.166000366210938), UNDEF(0x0), FLOAT(715.5029296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(78.37298583984375), UNDEF(0x0), FLOAT(-55.9949951171875), UNDEF(0x0), FLOAT(690.870849609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(63.019989013671875), UNDEF(0x0), FLOAT(-21.001998901367188), UNDEF(0x0), FLOAT(750.65380859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(-45.21699523925781), UNDEF(0x0), FLOAT(-45.85099792480469), UNDEF(0x0), FLOAT(651.825927734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(-81.11697387695312), UNDEF(0x0), FLOAT(0.25799989700317383), UNDEF(0x0), FLOAT(733.3369140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(-35.727996826171875), UNDEF(0x0), FLOAT(-26.83599853515625), UNDEF(0x0), FLOAT(626.57080078125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(22.308998107910156), UNDEF(0x0), FLOAT(-39.68299865722656), UNDEF(0x0), FLOAT(600.996826171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(36.35099792480469), UNDEF(0x0), FLOAT(3.714999198913574), UNDEF(0x0), FLOAT(760.5029296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(-30.71599578857422), UNDEF(0x0), FLOAT(-0.19199997186660767), UNDEF(0x0), FLOAT(770.243896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(152.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(143.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(158.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(145.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(153.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(142.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(146.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(151.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(157.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(152.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(146.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(149.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0), 'world', UNDEF(0x0), INT(-14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40508), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), 'world', UNDEF(0x0), INT(20), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40506), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(350.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40521), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0), 'world', UNDEF(0x0), INT(-10), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40515), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(150.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.21999996900558472), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-300), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0), INT(5), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(350.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40515), UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-300), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3399999141693115), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40507), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42188), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(0.06499999761581421), UNDEF(0x0), FLOAT(3.8559999465942383), UNDEF(0x0), FLOAT(16.402000427246094), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.072999954223633), UNDEF(0x0), FLOAT(-68.0579833984375), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.053997039794922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.497999668121338), UNDEF(0x0), FLOAT(2.932999610900879), UNDEF(0x0), FLOAT(12.381999969482422), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.312999725341797), UNDEF(0x0), FLOAT(-78.697998046875), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.371994018554688), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40511), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40515), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40518), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40521), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40614), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40616), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(207.5069580078125), UNDEF(0x0), FLOAT(65.55697631835938), UNDEF(0x0), FLOAT(-702.462890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(155.69097900390625), UNDEF(0x0), FLOAT(57.31999206542969), UNDEF(0x0), FLOAT(-655.533935546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(24.737998962402344), UNDEF(0x0), FLOAT(102.40798950195312), UNDEF(0x0), FLOAT(-669.85791015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(-164.4959716796875), UNDEF(0x0), FLOAT(32.76100158691406), UNDEF(0x0), FLOAT(-651.033935546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(123.0269775390625), UNDEF(0x0), FLOAT(82.37100219726562), UNDEF(0x0), FLOAT(-640.471923828125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(-81.92898559570312), UNDEF(0x0), FLOAT(43.00299072265625), UNDEF(0x0), FLOAT(-770.532958984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(-248.30096435546875), UNDEF(0x0), FLOAT(90.74697875976562), UNDEF(0x0), FLOAT(-719.495849609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(142.9169921875), UNDEF(0x0), FLOAT(47.64698791503906), UNDEF(0x0), FLOAT(-731.261962890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(514), UNDEF(0x0), INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(515), UNDEF(0x0), INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_GUNSHIP_GUN', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(166.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(157.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(172.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(163.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(162.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(165.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42106), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40560), UNDEF(0x0), FLOAT(6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40566), UNDEF(0x0), FLOAT(1.2170000076293945), UNDEF(0x0), FLOAT(1.6449999809265137), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40560), UNDEF(0x0), FLOAT(6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-300), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'world', UNDEF(0x0), INT(-8), UNDEF(0x0), INT(-50), UNDEF(0x0), INT(-230), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0), 'world', UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40133), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40554), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(40134), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40559), UNDEF(0x0), FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(1.6449999809265137), UNDEF(0x0), FLOAT(9.113998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41415), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40555), UNDEF(0x0), FLOAT(-6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41198), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40302), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40555), UNDEF(0x0), FLOAT(-6.222999572753906), UNDEF(0x0), FLOAT(4.354999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'world', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-300), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(10), UNDEF(0x0), INT(-50), UNDEF(0x0), INT(-200), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), 'world', UNDEF(0x0), INT(5), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42106), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(4.543998718261719), UNDEF(0x0), FLOAT(8.625), UNDEF(0x0), FLOAT(14.181999206542969), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-4.672998428344727), UNDEF(0x0), FLOAT(228.6619873046875), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.87199401855469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.562999725341797), UNDEF(0x0), FLOAT(5.2779998779296875), UNDEF(0x0), FLOAT(20.59099578857422), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-5.552999496459961), UNDEF(0x0), FLOAT(231.1820068359375), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(54.769989013671875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1000.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40555), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40560), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40557), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40559), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40561), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40565), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40566), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(515), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(516), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(517), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(518), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(519), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_l01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r00', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(526), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'vernier_r01', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-100.0), UNDEF(0x0), FLOAT(78.57199096679688), UNDEF(0x0), FLOAT(-241.54296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(146.88897705078125), UNDEF(0x0), FLOAT(78.20599365234375), UNDEF(0x0), FLOAT(-295.81689453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(-371.3099365234375), UNDEF(0x0), FLOAT(78.38897705078125), UNDEF(0x0), FLOAT(-357.407958984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(24.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), FLOAT(27.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41631), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_ALBA_LASER', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_ALBA_LASER', UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41630), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(1), UNDEF(0x0), 'EV_04_13_14_ALBA_MISSILE', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42120), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(41631), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.225997924804688), UNDEF(0x0), FLOAT(-117.90899658203125), UNDEF(0x0), FLOAT(1038.46484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.740997314453125), UNDEF(0x0), FLOAT(-174.64697265625), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(65.65298461914062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5149993896484375), UNDEF(0x0), FLOAT(-111.41799926757812), UNDEF(0x0), FLOAT(1042.255859375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.14099884033203), UNDEF(0x0), FLOAT(-169.44696044921875), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(151.41400146484375), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1000.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(519), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(529), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(530), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_FAR_BTL', UNDEF(0x0), FLOAT(-96.75698852539062), UNDEF(0x0), FLOAT(274.06689453125), UNDEF(0x0), FLOAT(-112.9229736328125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40552), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_FAR_BTL', UNDEF(0x0), FLOAT(146.88897705078125), UNDEF(0x0), FLOAT(250.8399658203125), UNDEF(0x0), FLOAT(-23.756996154785156), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40553), UNDEF(0x0), INT(0), UNDEF(0x0), 'EV_04_13_14_FAR_BTL', UNDEF(0x0), FLOAT(-370.325927734375), UNDEF(0x0), FLOAT(262.5599365234375), UNDEF(0x0), FLOAT(-127.21600341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(-96.75698852539062), UNDEF(0x0), FLOAT(274.06689453125), UNDEF(0x0), FLOAT(112.9229736328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40512), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40513), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40514), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40516), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40517), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40519), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40520), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40609), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40610), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40611), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40612), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40613), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40615), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40617), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40618), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40619), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40620), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40621), UNDEF(0x0), INT(3), UNDEF(0x0), 'InitEffPlay', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(58.38999938964844), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1004.73681640625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(-110.302978515625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(929.10498046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(-50.852996826171875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1029.73388671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(31.264999389648438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1051.1748046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(33.18699645996094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(944.947998046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(-20.56999969482422), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(992.135986328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(-3.758999824523926), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(925.73779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(-100.38998413085938), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1032.375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(-16.672996520996094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1018.099853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(2.621999740600586), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(848.2998046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(1.6409997940063477), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1123.16796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(162.10296630859375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1032.23583984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(-191.6219482421875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(945.761962890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(93.63299560546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(923.867919921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(-98.60498046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(880.68994140625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(162.595947265625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(934.784912109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(-114.0159912109375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1076.98681640625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), FLOAT(95.77398681640625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(837.3359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), FLOAT(126.75997924804688), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1061.3779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), FLOAT(-127.59597778320312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(935.94091796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), FLOAT(81.93399047851562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(921.473876953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), FLOAT(-92.87197875976562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(985.010009765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), FLOAT(-61.04399108886719), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(963.02294921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), FLOAT(-17.808998107910156), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1041.1689453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), FLOAT(24.995994567871094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(935.81591796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), FLOAT(-18.751998901367188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(949.02001953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), FLOAT(-78.68399047851562), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(884.35400390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(80), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), FLOAT(1000.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40512), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40513), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40517), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40519), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40520), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40610), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40611), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40612), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40618), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40619), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40620), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40621), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(42188), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(41258), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_14

    CallFunction("EVENT_BEGIN", [INT(1051)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3final__051', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3final__050', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3final__050b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle/ryu08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/ev3final__052', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/ev3final__053', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'event/evrid_000', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/evrid_002', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'battle/npca0000_0', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'battle/atk_chr5003_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'battle/atk_mon3018_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/evbom000', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'event/evbom003', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'event/ev3final__050c', INT(1)])
    CallFunction("chr_create", [INT(40551), 'vplane011', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vplane011', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vplane011', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40555), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40556), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40557), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40558), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40559), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40560), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40561), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40562), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40563), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40564), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40565), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40566), 'vplane020', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40504), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40505), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40506), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40507), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40508), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40509), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40510), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40511), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40512), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40513), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40514), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40515), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40516), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40517), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40518), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40519), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40520), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40521), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40601), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40602), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40603), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40604), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40605), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40606), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40607), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40608), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40609), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40610), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40611), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40612), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40613), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40614), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40615), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40616), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40617), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40618), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40619), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40620), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40621), '', 'mon3018', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr8998', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40555), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40556), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40557), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40558), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40559), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40560), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40561), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40562), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40563), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40564), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40565), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40566), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40567), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40568), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40569), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40570), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40571), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40503), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40504), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40505), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40506), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40507), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40508), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40509), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40510), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40511), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40512), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40513), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40514), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40515), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40516), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40517), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40518), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40519), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40520), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40521), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40602), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40603), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40604), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40605), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40606), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40607), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40608), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40609), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40610), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40611), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40612), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40613), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40614), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40615), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40616), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40617), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40618), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40619), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40620), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40621), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40301), or1(INT(2), INT(8))])
    CallFunction("chr_set_flag", [INT(40302), or1(INT(2), INT(8))])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40552), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40553), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40554), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40555), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40556), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40557), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40558), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40559), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40560), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40561), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40562), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40563), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40564), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40565), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40566), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40501), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40502), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40503), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40504), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40505), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40506), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40507), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40508), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40509), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40510), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40511), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40512), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40513), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40514), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40515), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40516), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40517), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40518), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40519), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40520), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40521), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40601), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40602), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40603), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40604), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40605), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40606), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40607), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40608), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40609), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40610), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40611), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40612), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40613), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40614), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40615), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40616), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40617), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40618), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40619), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40620), or1(INT(16), INT(8))])
    CallFunction("chr_set_flag", [INT(40621), or1(INT(16), INT(8))])
    CallFunction("EV_04_13_14_ALL_ENEMY_PLAY_EFF", [])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(40501), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(501), INT(40507), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(502), INT(40504), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(503), INT(40512), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(504), INT(40519), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(505), INT(40515), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(506), INT(40506), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(507), INT(40518), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(508), INT(40509), INT(0), INT(5), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(40554), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40555), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40556), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40557), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40558), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40559), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40560), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40561), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40562), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40563), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40564), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40565), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40566), 'world'])
    CallFunction("chr_set_joint_rot", [INT(40554), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40555), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40556), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40557), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40558), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40559), 'world', INT(-2), INT(-10), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40560), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40561), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40562), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40563), 'world', INT(-3), INT(-7), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40564), 'world', INT(-3), INT(-4), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40565), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40566), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(40501), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40503), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40504), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40505), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40506), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40507), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40508), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40510), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40511), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40515), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40518), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40521), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40601), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40614), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40616), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40301), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40302), 'world'])
    CallFunction("chr_create_joint_controller", [INT(40304), 'world'])
    CallFunction("chr_attach_chr", [INT(40560), '', INT(40301), FLOAT(6.222999572753906), FLOAT(4.354999542236328), FLOAT(1.309999942779541)])
    CallFunction("chr_attach_chr", [INT(40555), 'world', INT(40302), FLOAT(-6.222999572753906), FLOAT(4.354999542236328), FLOAT(1.309999942779541)])
    CallFunction("chr_attach_chr", [INT(40515), 'world', INT(40304), FLOAT(-1.0), FLOAT(5.5), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40551), subtract(FLOAT(0.0), INT(100)), FLOAT(0.0), FLOAT(-808.5068359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), subtract(FLOAT(246.88897705078125), INT(100)), FLOAT(0.0), FLOAT(-859.803955078125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), subtract(FLOAT(-271.3099365234375), INT(100)), FLOAT(0.0), FLOAT(-922.8779296875), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40551), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40552), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40553), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(40554), subtract(add(FLOAT(-123.8909912109375), INT(50)), INT(100)), FLOAT(18.425994873046875), FLOAT(-758.1318359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40555), subtract(FLOAT(73.45700073242188), INT(100)), FLOAT(12.779998779296875), subtract(FLOAT(-758.664794921875), INT(400)), FLOAT(3.684999465942383)])
    CallFunction("chr_set_pos", [INT(40556), subtract(FLOAT(0.0), INT(100)), FLOAT(30.27899932861328), subtract(FLOAT(-729.98681640625), INT(300)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40557), subtract(add(FLOAT(-159.126953125), INT(50)), INT(100)), FLOAT(-19.40399932861328), subtract(FLOAT(-870.365966796875), INT(100)), FLOAT(351.208984375)])
    CallFunction("chr_set_pos", [INT(40558), subtract(FLOAT(49.59098815917969), INT(100)), FLOAT(-31.65899658203125), subtract(FLOAT(-865.73193359375), INT(500)), FLOAT(2.746999740600586)])
    CallFunction("chr_set_pos", [INT(40559), subtract(FLOAT(187.58294677734375), INT(100)), FLOAT(2.408999443054199), subtract(FLOAT(-756.014892578125), INT(500)), FLOAT(9.317996978759766)])
    CallFunction("chr_set_pos", [INT(40560), subtract(add(FLOAT(-54.07798767089844), INT(50)), INT(100)), FLOAT(-38.24598693847656), subtract(FLOAT(-857.27392578125), INT(100)), FLOAT(357.0289306640625)])
    CallFunction("chr_set_pos", [INT(40561), subtract(FLOAT(302.19091796875), INT(100)), FLOAT(-27.422996520996094), FLOAT(-777.3798828125), FLOAT(16.472999572753906)])
    CallFunction("chr_set_pos", [INT(40562), subtract(subtract(FLOAT(330.8209228515625), INT(100)), INT(100)), FLOAT(-1.371999740600586), subtract(FLOAT(-819.2138671875), INT(100)), FLOAT(17.02899932861328)])
    CallFunction("chr_set_pos", [INT(40563), subtract(FLOAT(214.53594970703125), INT(100)), FLOAT(-27.787994384765625), FLOAT(-851.58984375), FLOAT(11.571998596191406)])
    CallFunction("chr_set_pos", [INT(40564), subtract(subtract(FLOAT(268.5928955078125), INT(200)), INT(160)), FLOAT(23.64299774169922), subtract(FLOAT(-729.98681640625), INT(300)), FLOAT(12.935997009277344)])
    CallFunction("chr_set_pos", [INT(40565), subtract(add(FLOAT(151.25396728515625), INT(100)), INT(50)), FLOAT(-6.754999160766602), FLOAT(-793.968017578125), FLOAT(6.771999359130859)])
    CallFunction("chr_set_pos", [INT(40566), subtract(add(FLOAT(-65.34500122070312), INT(50)), INT(100)), FLOAT(7.328998565673828), subtract(FLOAT(-763.330810546875), INT(100)), FLOAT(356.7080078125)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(6.3769989013671875), add(subtract(FLOAT(321.0369873046875), INT(200)), INT(1000)), FLOAT(244.36199951171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(58.38999938964844), add(subtract(FLOAT(320.5), INT(200)), INT(1000)), FLOAT(277.010009765625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(102.62997436523438), add(subtract(FLOAT(300.4739990234375), INT(200)), INT(1000)), FLOAT(246.00396728515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-71.15798950195312), add(subtract(FLOAT(291.1229248046875), INT(200)), INT(1000)), FLOAT(286.5799560546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(54.79798889160156), add(subtract(FLOAT(302.69189453125), INT(200)), INT(1000)), FLOAT(242.29296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(-35.66499328613281), add(subtract(FLOAT(352.428955078125), INT(200)), INT(1000)), FLOAT(200.46099853515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-42.66899108886719), add(subtract(FLOAT(313.81201171875), INT(200)), INT(1000)), FLOAT(276.906005859375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(-33.19200134277344), add(subtract(FLOAT(310.6959228515625), INT(200)), INT(1000)), FLOAT(176.80096435546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(-110.302978515625), add(subtract(FLOAT(377.7698974609375), INT(200)), INT(1000)), FLOAT(199.19000244140625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(54.79399108886719), add(subtract(FLOAT(355.2239990234375), INT(200)), INT(1000)), FLOAT(181.740966796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40511), FLOAT(76.06298828125), add(subtract(FLOAT(353.31298828125), INT(200)), INT(1000)), FLOAT(288.85791015625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40512), FLOAT(-50.852996826171875), add(subtract(FLOAT(364.9169921875), INT(200)), INT(1000)), FLOAT(266.7939453125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40513), FLOAT(31.264999389648438), add(subtract(FLOAT(323.5299072265625), INT(200)), INT(1000)), FLOAT(289.8599853515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40514), FLOAT(33.18699645996094), add(subtract(FLOAT(287.1229248046875), INT(200)), INT(1000)), FLOAT(188.86199951171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40515), FLOAT(-60.347991943359375), add(subtract(FLOAT(320.3829345703125), INT(200)), INT(1000)), FLOAT(216.7259521484375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40516), FLOAT(-20.56999969482422), add(subtract(FLOAT(279.68994140625), INT(200)), INT(1000)), FLOAT(242.29498291015625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40517), FLOAT(-3.758999824523926), add(subtract(FLOAT(320.4849853515625), INT(200)), INT(1000)), FLOAT(205.3909912109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40518), FLOAT(-81.11697387695312), add(subtract(FLOAT(334.9110107421875), INT(200)), INT(1000)), FLOAT(245.0789794921875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40519), FLOAT(-100.38998413085938), add(subtract(FLOAT(354.8079833984375), INT(200)), INT(1000)), FLOAT(270.366943359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40520), FLOAT(-16.672996520996094), add(subtract(FLOAT(368.3109130859375), INT(200)), INT(1000)), FLOAT(300.85595703125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40521), FLOAT(-13.079998016357422), add(subtract(FLOAT(336.18896484375), INT(200)), INT(1000)), FLOAT(284.8089599609375), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40501), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40502), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40503), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40504), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40505), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40506), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40507), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40508), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40509), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40510), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40511), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40512), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40513), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40514), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40515), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40516), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40517), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40518), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40519), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40520), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40521), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40601), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40602), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40603), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40604), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40605), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40606), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40607), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40608), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40609), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40610), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40611), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40612), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40613), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40614), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40615), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40616), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40617), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40618), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40619), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40620), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40621), INT(80), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_follow_chr", [INT(40501), FLOAT(0.21599996089935303), FLOAT(5.222999572753906), FLOAT(-0.2409999966621399), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.639999389648438), FLOAT(-87.91998291015625), FLOAT(-15.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.005996704101562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(1.924999713897705), FLOAT(5.313999176025391), FLOAT(4.967998504638672), FLOAT(1.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.319999694824219), FLOAT(-84.44000244140625), FLOAT(-15.0), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(25.912994384765625), FLOAT(1.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.599998474121094), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("chr_move_forward", [INT(40501), FLOAT(1000.0), FLOAT(100.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40502), FLOAT(1000.0), FLOAT(98.69998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40503), FLOAT(1000.0), FLOAT(101.69998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40504), FLOAT(1000.0), FLOAT(101.19998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40505), FLOAT(1000.0), FLOAT(98.29998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40506), FLOAT(1000.0), FLOAT(101.29998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40507), FLOAT(1000.0), FLOAT(97.79998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40508), FLOAT(1000.0), FLOAT(101.29998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40509), FLOAT(1000.0), FLOAT(98.19998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40510), FLOAT(1000.0), FLOAT(99.79998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40511), FLOAT(1000.0), FLOAT(102.0999755859375), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40512), FLOAT(1000.0), FLOAT(103.79998779296875), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40513), FLOAT(1000.0), FLOAT(99.39999389648438), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40514), FLOAT(1000.0), FLOAT(100.39999389648438), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40515), FLOAT(1000.0), FLOAT(99.5), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40516), FLOAT(1000.0), FLOAT(100.5999755859375), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40517), FLOAT(1000.0), FLOAT(99.0999755859375), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40518), FLOAT(1000.0), FLOAT(101.5), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40519), FLOAT(1000.0), FLOAT(102.19998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40520), FLOAT(1000.0), FLOAT(97.19998168945312), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40521), FLOAT(1000.0), FLOAT(101.89999389648438), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40507), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40508), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40509), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40510), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40511), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40512), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40513), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40514), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40515), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40516), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40517), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40518), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40519), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40520), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40521), INT(0), INT(0)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40503), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40504), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40505), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40506), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40507), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40508), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40509), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40510), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40511), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40512), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40513), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40514), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40515), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40516), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40517), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40518), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40519), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40520), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40521), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40601), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40602), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40603), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40604), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40605), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40606), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40607), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40608), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40609), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40610), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40611), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40612), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40613), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40614), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40615), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40616), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40617), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40618), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40619), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40620), INT(2), 'AniEvBtlWalk', INT(0)])
    Command("SetAnimation", [INT(40621), INT(2), 'AniEvBtlWalk', INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_27"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40501), LoadResult(0)])

    Label("Loc_27")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_28"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40502), LoadResult(0)])

    Label("Loc_28")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_29"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40503), LoadResult(0)])

    Label("Loc_29")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_30"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40504), LoadResult(0)])

    Label("Loc_30")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_31"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40505), LoadResult(0)])

    Label("Loc_31")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_32"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40506), LoadResult(0)])

    Label("Loc_32")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_33"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40507), LoadResult(0)])

    Label("Loc_33")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_34"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40508), LoadResult(0)])

    Label("Loc_34")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_35"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40509), LoadResult(0)])

    Label("Loc_35")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_36"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40510), LoadResult(0)])

    Label("Loc_36")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_37"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40511), LoadResult(0)])

    Label("Loc_37")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_38"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40512), LoadResult(0)])

    Label("Loc_38")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_39"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40513), LoadResult(0)])

    Label("Loc_39")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_40"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40514), LoadResult(0)])

    Label("Loc_40")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_41"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40515), LoadResult(0)])

    Label("Loc_41")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_42"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40516), LoadResult(0)])

    Label("Loc_42")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_43"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40517), LoadResult(0)])

    Label("Loc_43")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_44"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40518), LoadResult(0)])

    Label("Loc_44")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_45"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40519), LoadResult(0)])

    Label("Loc_45")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_46"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40520), LoadResult(0)])

    Label("Loc_46")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_47"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40521), LoadResult(0)])

    Label("Loc_47")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_48"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40601), LoadResult(0)])

    Label("Loc_48")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_49"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40602), LoadResult(0)])

    Label("Loc_49")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_50"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40603), LoadResult(0)])

    Label("Loc_50")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_51"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40604), LoadResult(0)])

    Label("Loc_51")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_52"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40605), LoadResult(0)])

    Label("Loc_52")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_53"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40606), LoadResult(0)])

    Label("Loc_53")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_54"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40607), LoadResult(0)])

    Label("Loc_54")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_55"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40608), LoadResult(0)])

    Label("Loc_55")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_56"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40609), LoadResult(0)])

    Label("Loc_56")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_57"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40610), LoadResult(0)])

    Label("Loc_57")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_58"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40611), LoadResult(0)])

    Label("Loc_58")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_59"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40612), LoadResult(0)])

    Label("Loc_59")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_60"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40613), LoadResult(0)])

    Label("Loc_60")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40614), LoadResult(0)])

    Label("Loc_61")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40615), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40616), LoadResult(0)])

    Label("Loc_63")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40617), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40618), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40619), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40620), LoadResult(0)])

    Label("Loc_67")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_68"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(40621), LoadResult(0)])

    Label("Loc_68")

    CallFunction("screen_blur_set_camera", [INT(700), FLOAT(0.6999998092651367), FLOAT(50.0), FLOAT(200.0), INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3004), INT(520), INT(40501), INT(0), FLOAT(5.5), INT(0), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(1.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(40124), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41215), FLOAT(0.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41535), FLOAT(-4.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(4), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(2.299999237060547), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(2.09999942779541), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(2.1999998092651367), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(2.059999465942383), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(2.799999237060547), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(2.59999942779541), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(2.3999996185302734), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(2.5), INT(0)])
    CallFunction("camera_rotate", [FLOAT(-10.199996948242188), FLOAT(-87.07998657226562), FLOAT(-11.0), FLOAT(2.799999237060547), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_follow_chr_offset", [FLOAT(2.185999870300293), FLOAT(5.224998474121094), FLOAT(3.045999526977539), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.69300079345703), INT(3), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_lookat", [subtract(FLOAT(84.98199462890625), INT(100)), add(FLOAT(304.574951171875), INT(30)), FLOAT(301.7698974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.069999694824219), FLOAT(-5.319999694824219), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(694.60498046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [subtract(FLOAT(102.2039794921875), INT(100)), add(FLOAT(171.41900634765625), INT(30)), FLOAT(49.35398864746094), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.09000015258789), FLOAT(-2.9200000762939453), FLOAT(5.0), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(876.7099609375), FLOAT(4.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3000.0), FLOAT(100.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("sound_stop_se", [INT(41535), FLOAT(0.5)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(40501), INT(0)])
    CallFunction("chr_stop_move", [INT(40502), INT(0)])
    CallFunction("chr_stop_move", [INT(40503), INT(0)])
    CallFunction("chr_stop_move", [INT(40504), INT(0)])
    CallFunction("chr_stop_move", [INT(40505), INT(0)])
    CallFunction("chr_stop_move", [INT(40506), INT(0)])
    CallFunction("chr_stop_move", [INT(40507), INT(0)])
    CallFunction("chr_stop_move", [INT(40508), INT(0)])
    CallFunction("chr_stop_move", [INT(40509), INT(0)])
    CallFunction("chr_stop_move", [INT(40510), INT(0)])
    CallFunction("chr_stop_move", [INT(40511), INT(0)])
    CallFunction("chr_stop_move", [INT(40512), INT(0)])
    CallFunction("chr_stop_move", [INT(40513), INT(0)])
    CallFunction("chr_stop_move", [INT(40514), INT(0)])
    CallFunction("chr_stop_move", [INT(40515), INT(0)])
    CallFunction("chr_stop_move", [INT(40516), INT(0)])
    CallFunction("chr_stop_move", [INT(40517), INT(0)])
    CallFunction("chr_stop_move", [INT(40518), INT(0)])
    CallFunction("chr_stop_move", [INT(40519), INT(0)])
    CallFunction("chr_stop_move", [INT(40520), INT(0)])
    CallFunction("chr_stop_move", [INT(40521), INT(0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(6.3769989013671875), FLOAT(626.600830078125), FLOAT(331.5458984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(58.38999938964844), FLOAT(661.60400390625), FLOAT(357.9249267578125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(102.62997436523438), FLOAT(559.16796875), FLOAT(341.449951171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-71.15798950195312), FLOAT(579.551025390625), FLOAT(376.783935546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(54.79798889160156), FLOAT(589.031982421875), FLOAT(332.864990234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(-35.66499328613281), FLOAT(651.56201171875), FLOAT(288.7769775390625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-42.66899108886719), FLOAT(543.0), FLOAT(377.554931640625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(-33.19200134277344), FLOAT(699.90185546875), FLOAT(249.2349853515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(-110.302978515625), FLOAT(692.23291015625), FLOAT(284.803955078125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(54.79399108886719), FLOAT(721.169921875), FLOAT(258.2760009765625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40511), FLOAT(114.010986328125), FLOAT(730.599853515625), FLOAT(363.3939208984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40512), FLOAT(-50.852996826171875), FLOAT(651.69189453125), FLOAT(357.2889404296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40513), FLOAT(31.264999389648438), FLOAT(494.1279296875), FLOAT(400.8409423828125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40514), FLOAT(33.18699645996094), FLOAT(515.86181640625), FLOAT(289.5909423828125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40515), FLOAT(-60.347991943359375), FLOAT(628.414794921875), FLOAT(303.471923828125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40516), FLOAT(-20.56999969482422), FLOAT(569.544921875), FLOAT(335.77490234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40517), FLOAT(-3.758999824523926), FLOAT(714.875), FLOAT(276.9110107421875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40518), FLOAT(-81.11697387695312), FLOAT(633.052978515625), FLOAT(333.5699462890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40519), FLOAT(-100.38998413085938), FLOAT(601.2490234375), FLOAT(367.972900390625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40520), FLOAT(-16.672996520996094), FLOAT(726.140869140625), FLOAT(378.8218994140625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40521), FLOAT(-13.079998016357422), FLOAT(605.5859375), FLOAT(378.368896484375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(-21.703994750976562), FLOAT(488.2039794921875), FLOAT(290.4259033203125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40602), FLOAT(2.621999740600586), FLOAT(602.2548828125), FLOAT(201.48699951171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40603), FLOAT(1.6409997940063477), FLOAT(638.473876953125), FLOAT(461.27392578125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40604), FLOAT(162.10296630859375), FLOAT(539.19482421875), FLOAT(372.8599853515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40605), FLOAT(-191.6219482421875), FLOAT(751.202880859375), FLOAT(300.9599609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40606), FLOAT(93.63299560546875), FLOAT(471.64697265625), FLOAT(263.989990234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40607), FLOAT(-98.60498046875), FLOAT(557.517822265625), FLOAT(238.39898681640625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40608), FLOAT(162.595947265625), FLOAT(738.14990234375), FLOAT(274.906982421875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(-114.0159912109375), FLOAT(724.076904296875), FLOAT(432.6839599609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40610), FLOAT(95.77398681640625), FLOAT(880.554931640625), FLOAT(184.99200439453125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40611), FLOAT(126.75997924804688), FLOAT(661.7998046875), FLOAT(397.4749755859375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40612), FLOAT(-127.59597778320312), FLOAT(510.3909912109375), FLOAT(263.4949951171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40613), FLOAT(81.93399047851562), FLOAT(783.33984375), FLOAT(271.1409912109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40614), FLOAT(96.75799560546875), FLOAT(837.072021484375), FLOAT(365.740966796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40615), FLOAT(-92.87197875976562), FLOAT(827.1669921875), FLOAT(334.1739501953125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40616), FLOAT(22.12799835205078), FLOAT(807.35986328125), FLOAT(358.9569091796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40617), FLOAT(-61.04399108886719), FLOAT(783.114990234375), FLOAT(314.1959228515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40618), FLOAT(-17.808998107910156), FLOAT(853.291015625), FLOAT(380.281982421875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40619), FLOAT(24.995994567871094), FLOAT(881.11083984375), FLOAT(271.4129638671875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40620), FLOAT(-18.751998901367188), FLOAT(928.783935546875), FLOAT(309.741943359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40621), FLOAT(-78.68399047851562), FLOAT(871.77294921875), FLOAT(221.4599609375), FLOAT(0.0)])
    CallFunction("chr_move_forward", [INT(40501), FLOAT(1000.0), add(FLOAT(100.0), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40502), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40503), FLOAT(1000.0), add(FLOAT(101.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40504), FLOAT(1000.0), add(FLOAT(101.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40505), FLOAT(1000.0), add(FLOAT(98.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40506), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40507), FLOAT(1000.0), add(FLOAT(97.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40508), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40509), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40510), FLOAT(1000.0), add(FLOAT(99.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40511), FLOAT(1000.0), add(FLOAT(102.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40512), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40513), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40514), FLOAT(1000.0), add(FLOAT(100.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40515), FLOAT(1000.0), add(FLOAT(99.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40516), FLOAT(1000.0), add(FLOAT(100.5999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40517), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40518), FLOAT(1000.0), add(FLOAT(101.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40519), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40520), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40521), FLOAT(1000.0), add(FLOAT(101.89999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40601), FLOAT(1000.0), add(FLOAT(100.0), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40602), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40603), FLOAT(1000.0), add(FLOAT(101.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40604), FLOAT(1000.0), add(FLOAT(101.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40605), FLOAT(1000.0), add(FLOAT(98.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40606), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40607), FLOAT(1000.0), add(FLOAT(97.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40608), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40609), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40610), FLOAT(1000.0), add(FLOAT(99.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40611), FLOAT(1000.0), add(FLOAT(102.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40612), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40613), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40614), FLOAT(1000.0), add(FLOAT(100.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40615), FLOAT(1000.0), add(FLOAT(99.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40616), FLOAT(1000.0), add(FLOAT(100.5999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40617), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40618), FLOAT(1000.0), add(FLOAT(101.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40619), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40620), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40621), FLOAT(1000.0), add(FLOAT(101.89999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40507), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40508), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40509), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40510), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40511), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40512), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40513), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40514), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40515), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40516), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40517), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40518), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40519), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40520), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40521), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40602), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40603), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40604), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40605), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40606), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40607), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40608), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40609), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40610), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40611), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40612), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40613), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40614), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40615), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40616), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40617), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40618), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40619), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40620), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40621), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40501), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40502), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40503), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40504), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40505), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40506), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40507), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40508), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40509), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40510), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40511), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40512), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40513), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40514), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40515), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40516), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40517), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40518), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40519), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40520), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40521), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40601), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40602), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40603), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40604), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40605), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40606), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40607), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40608), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40609), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40610), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40611), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40612), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40613), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40614), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40615), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40616), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40617), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40618), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40619), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40620), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40621), INT(80), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40552), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40553), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40554)])
    CallFunction("chr_curve_add", [INT(40554), subtract(add(FLOAT(-286.4769287109375), INT(50)), INT(100)), add(FLOAT(101.21197509765625), INT(100)), FLOAT(-298.447998046875)])
    CallFunction("chr_curve_add", [INT(40554), subtract(add(FLOAT(-123.8909912109375), INT(50)), INT(100)), add(FLOAT(324.1239013671875), INT(100)), FLOAT(441.364990234375)])
    CallFunction("chr_curve_to", [INT(40554), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40555)])
    CallFunction("chr_curve_add", [INT(40555), subtract(FLOAT(-78.04998779296875), INT(100)), add(FLOAT(4.27400016784668), INT(10)), subtract(FLOAT(-317.677001953125), INT(400))])
    CallFunction("chr_curve_add", [INT(40555), subtract(FLOAT(71.5679931640625), INT(100)), add(FLOAT(318.5458984375), INT(100)), FLOAT(437.1239013671875)])
    CallFunction("chr_curve_to", [INT(40555), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40556)])
    CallFunction("chr_curve_add", [INT(40556), subtract(FLOAT(36.438995361328125), INT(100)), FLOAT(80.677001953125), subtract(FLOAT(-146.39697265625), INT(300))])
    CallFunction("chr_curve_add", [INT(40556), subtract(FLOAT(0.0), INT(100)), add(FLOAT(345.9769287109375), INT(100)), FLOAT(469.510009765625)])
    CallFunction("chr_curve_to", [INT(40556), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40557)])
    CallFunction("chr_curve_add", [INT(40557), subtract(add(FLOAT(-254.5469970703125), INT(50)), INT(100)), add(FLOAT(66.76498413085938), INT(100)), FLOAT(-202.27996826171875)])
    CallFunction("chr_curve_add", [INT(40557), subtract(add(FLOAT(-159.126953125), INT(50)), INT(100)), add(FLOAT(286.2939453125), INT(100)), FLOAT(329.1309814453125)])
    CallFunction("chr_curve_to", [INT(40557), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40558)])
    CallFunction("chr_curve_add", [INT(40558), subtract(FLOAT(98.31399536132812), INT(100)), subtract(FLOAT(63.35099792480469), INT(50)), subtract(FLOAT(-306.4039306640625), INT(300))])
    CallFunction("chr_curve_add", [INT(40558), subtract(FLOAT(29.59099578857422), INT(100)), add(FLOAT(274.0389404296875), INT(100)), FLOAT(333.7650146484375)])
    CallFunction("chr_curve_to", [INT(40558), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40559)])
    CallFunction("chr_curve_add", [INT(40559), subtract(FLOAT(227.58294677734375), INT(100)), subtract(FLOAT(82.73797607421875), INT(50)), subtract(FLOAT(-287.8709716796875), INT(400))])
    CallFunction("chr_curve_add", [INT(40559), subtract(FLOAT(187.58294677734375), INT(100)), add(FLOAT(308.10693359375), INT(100)), FLOAT(443.48193359375)])
    CallFunction("chr_curve_to", [INT(40559), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40560)])
    CallFunction("chr_curve_add", [INT(40560), subtract(add(FLOAT(-83.22598266601562), INT(50)), INT(100)), add(FLOAT(138.2259521484375), INT(100)), FLOAT(-16.516998291015625)])
    CallFunction("chr_curve_add", [INT(40560), subtract(add(FLOAT(-54.07798767089844), INT(50)), INT(100)), add(FLOAT(267.451904296875), INT(100)), FLOAT(342.222900390625)])
    CallFunction("chr_curve_to", [INT(40560), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40561)])
    CallFunction("chr_curve_add", [INT(40561), subtract(FLOAT(332.93701171875), INT(100)), add(FLOAT(107.92599487304688), INT(100)), FLOAT(-223.43499755859375)])
    CallFunction("chr_curve_add", [INT(40561), subtract(FLOAT(281.48291015625), INT(100)), add(FLOAT(278.27490234375), INT(100)), FLOAT(322.116943359375)])
    CallFunction("chr_curve_to", [INT(40561), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40562)])
    CallFunction("chr_curve_add", [INT(40562), subtract(subtract(FLOAT(512.600830078125), INT(100)), INT(100)), add(FLOAT(119.39398193359375), INT(100)), FLOAT(-183.8709716796875)])
    CallFunction("chr_curve_add", [INT(40562), subtract(subtract(FLOAT(330.8209228515625), INT(100)), INT(100)), add(FLOAT(304.325927734375), INT(100)), FLOAT(380.282958984375)])
    CallFunction("chr_curve_to", [INT(40562), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40563)])
    CallFunction("chr_curve_add", [INT(40563), subtract(FLOAT(263.053955078125), INT(100)), add(FLOAT(20.519996643066406), INT(100)), subtract(FLOAT(-160.5689697265625), INT(100))])
    CallFunction("chr_curve_add", [INT(40563), subtract(FLOAT(214.53594970703125), INT(100)), add(FLOAT(277.909912109375), INT(100)), FLOAT(347.906982421875)])
    CallFunction("chr_curve_to", [INT(40563), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40564)])
    CallFunction("chr_curve_add", [INT(40564), subtract(subtract(FLOAT(296.7249755859375), INT(110)), INT(100)), add(FLOAT(11.216999053955078), INT(95)), subtract(FLOAT(-231.2469482421875), INT(200))])
    CallFunction("chr_curve_add", [INT(40564), subtract(subtract(FLOAT(233.64300537109375), INT(150)), INT(100)), add(FLOAT(357.23193359375), INT(110)), FLOAT(469.510009765625)])
    CallFunction("chr_curve_to", [INT(40564), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40565)])
    CallFunction("chr_curve_add", [INT(40565), subtract(subtract(FLOAT(208.552978515625), INT(110)), INT(100)), add(FLOAT(-21.854995727539062), INT(175)), FLOAT(-384.8590087890625)])
    CallFunction("chr_curve_add", [INT(40565), subtract(subtract(FLOAT(131.25396728515625), INT(60)), INT(100)), add(FLOAT(298.9429931640625), INT(140)), FLOAT(405.5289306640625)])
    CallFunction("chr_curve_to", [INT(40565), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_curve_reset", [INT(40566)])
    CallFunction("chr_curve_add", [INT(40566), subtract(add(FLOAT(-183.51397705078125), INT(50)), INT(100)), add(FLOAT(19.26099395751953), INT(100)), FLOAT(-396.7340087890625)])
    CallFunction("chr_curve_add", [INT(40566), subtract(add(FLOAT(-65.34500122070312), INT(50)), INT(100)), add(FLOAT(313.0269775390625), INT(100)), FLOAT(436.1658935546875)])
    CallFunction("chr_curve_to", [INT(40566), FLOAT(150.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40555), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40556), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40557), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40558), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40559), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40560), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40562), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40563), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40564), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40554), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-7), INT(10), FLOAT(1.5), INT(-10), INT(-20), FLOAT(3.5)])
    Command("Cmd_system_03", [INT(40555), INT(0), 'EV_04_13_14_JOINT_ROT', INT(5), INT(-3), FLOAT(1.0), INT(-15), INT(-13), FLOAT(3.5)])
    Command("Cmd_system_03", [INT(40556), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-4), INT(-5), FLOAT(2.0), INT(-10), INT(-12), FLOAT(3.5)])
    Command("Cmd_system_03", [INT(40557), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-5), INT(7), FLOAT(0.5), INT(-15), INT(-15), FLOAT(4.0)])
    Command("Cmd_system_03", [INT(40558), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-5), INT(2), FLOAT(1.5), INT(-12), INT(-15), FLOAT(4.0)])
    Command("Cmd_system_03", [INT(40559), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-12), INT(1), FLOAT(1.5), INT(-15), INT(13), FLOAT(3.299999237060547)])
    Command("Cmd_system_03", [INT(40560), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-5), INT(5), FLOAT(2.0), INT(-12), INT(-10), FLOAT(3.0)])
    Command("Cmd_system_03", [INT(40561), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-3), INT(-12), FLOAT(0.5), INT(-12), INT(18), FLOAT(4.5)])
    Command("Cmd_system_03", [INT(40562), INT(0), 'EV_04_13_14_JOINT_ROT', INT(3), INT(0), FLOAT(1.5), INT(-12), INT(18), FLOAT(2.5)])
    Command("Cmd_system_03", [INT(40563), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-3), INT(3), FLOAT(1.0), INT(-12), INT(12), FLOAT(4.5)])
    Command("Cmd_system_03", [INT(40564), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-5), INT(5), FLOAT(1.0), INT(-18), INT(14), FLOAT(3.5)])
    Command("Cmd_system_03", [INT(40565), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-8), INT(-2), FLOAT(0.5), INT(-22), INT(-7), FLOAT(3.0)])
    Command("Cmd_system_03", [INT(40566), INT(0), 'EV_04_13_14_JOINT_ROT', INT(-5), INT(10), FLOAT(1.5), INT(-12), INT(-18), FLOAT(3.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(503), INT(40554), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(504), INT(40555), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(505), INT(40556), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(506), INT(40557), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(507), INT(40558), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(508), INT(40559), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(509), INT(40560), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(510), INT(40561), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(511), INT(40562), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(512), INT(40563), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(513), INT(40564), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(514), INT(40565), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(515), INT(40566), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-2.0), FLOAT(0.3999999761581421), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41239), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40654), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41239), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_follow_chr", [INT(40552), FLOAT(2.7239999771118164), FLOAT(14.454998016357422), FLOAT(23.388999938964844), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.2899999618530273), FLOAT(-86.75997924804688), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(35.31599426269531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(4.246999740600586), FLOAT(13.10799789428711), FLOAT(20.240997314453125), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.329999923706055), FLOAT(-85.07998657226562), FLOAT(0.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(36.144989013671875), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(800.0), FLOAT(50.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_joint_rot", [INT(40554), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40555), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40556), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40557), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40558), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40559), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40560), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40561), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40562), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40563), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40564), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40565), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40566), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_stop_move", [INT(40554), INT(0)])
    CallFunction("chr_stop_move", [INT(40555), INT(0)])
    CallFunction("chr_stop_move", [INT(40556), INT(0)])
    CallFunction("chr_stop_move", [INT(40557), INT(0)])
    CallFunction("chr_stop_move", [INT(40558), INT(0)])
    CallFunction("chr_stop_move", [INT(40559), INT(0)])
    CallFunction("chr_stop_move", [INT(40560), INT(0)])
    CallFunction("chr_stop_move", [INT(40561), INT(0)])
    CallFunction("chr_stop_move", [INT(40562), INT(0)])
    CallFunction("chr_stop_move", [INT(40563), INT(0)])
    CallFunction("chr_stop_move", [INT(40564), INT(0)])
    CallFunction("chr_stop_move", [INT(40565), INT(0)])
    CallFunction("chr_stop_move", [INT(40566), INT(0)])
    CallFunction("chr_stop_move", [INT(40501), INT(0)])
    CallFunction("chr_stop_move", [INT(40502), INT(0)])
    CallFunction("chr_stop_move", [INT(40503), INT(0)])
    CallFunction("chr_stop_move", [INT(40504), INT(0)])
    CallFunction("chr_stop_move", [INT(40505), INT(0)])
    CallFunction("chr_stop_move", [INT(40506), INT(0)])
    CallFunction("chr_stop_move", [INT(40507), INT(0)])
    CallFunction("chr_stop_move", [INT(40508), INT(0)])
    CallFunction("chr_stop_move", [INT(40509), INT(0)])
    CallFunction("chr_stop_move", [INT(40510), INT(0)])
    CallFunction("chr_stop_move", [INT(40511), INT(0)])
    CallFunction("chr_stop_move", [INT(40512), INT(0)])
    CallFunction("chr_stop_move", [INT(40513), INT(0)])
    CallFunction("chr_stop_move", [INT(40514), INT(0)])
    CallFunction("chr_stop_move", [INT(40515), INT(0)])
    CallFunction("chr_stop_move", [INT(40516), INT(0)])
    CallFunction("chr_stop_move", [INT(40517), INT(0)])
    CallFunction("chr_stop_move", [INT(40518), INT(0)])
    CallFunction("chr_stop_move", [INT(40519), INT(0)])
    CallFunction("chr_stop_move", [INT(40520), INT(0)])
    CallFunction("chr_stop_move", [INT(40521), INT(0)])
    CallFunction("chr_stop_move", [INT(40601), INT(0)])
    CallFunction("chr_stop_move", [INT(40602), INT(0)])
    CallFunction("chr_stop_move", [INT(40603), INT(0)])
    CallFunction("chr_stop_move", [INT(40604), INT(0)])
    CallFunction("chr_stop_move", [INT(40605), INT(0)])
    CallFunction("chr_stop_move", [INT(40606), INT(0)])
    CallFunction("chr_stop_move", [INT(40607), INT(0)])
    CallFunction("chr_stop_move", [INT(40608), INT(0)])
    CallFunction("chr_stop_move", [INT(40609), INT(0)])
    CallFunction("chr_stop_move", [INT(40610), INT(0)])
    CallFunction("chr_stop_move", [INT(40611), INT(0)])
    CallFunction("chr_stop_move", [INT(40612), INT(0)])
    CallFunction("chr_stop_move", [INT(40613), INT(0)])
    CallFunction("chr_stop_move", [INT(40614), INT(0)])
    CallFunction("chr_stop_move", [INT(40615), INT(0)])
    CallFunction("chr_stop_move", [INT(40616), INT(0)])
    CallFunction("chr_stop_move", [INT(40617), INT(0)])
    CallFunction("chr_stop_move", [INT(40618), INT(0)])
    CallFunction("chr_stop_move", [INT(40619), INT(0)])
    CallFunction("chr_stop_move", [INT(40620), INT(0)])
    CallFunction("chr_stop_move", [INT(40621), INT(0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-100.0), FLOAT(12.525997161865234), FLOAT(-719.385986328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(146.88897705078125), FLOAT(12.525997161865234), FLOAT(-770.682861328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-371.3099365234375), FLOAT(12.525997161865234), FLOAT(-833.7568359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(-55.96199035644531), FLOAT(-22.722999572753906), FLOAT(-1099.36865234375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(-190.78594970703125), FLOAT(-3.0169992446899414), FLOAT(-732.3349609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40556), FLOAT(184.45599365234375), FLOAT(-17.837997436523438), FLOAT(-1021.386962890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40557), FLOAT(-238.73095703125), FLOAT(-20.29399871826172), FLOAT(-1138.2236328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40558), FLOAT(13.627998352050781), FLOAT(-58.753997802734375), FLOAT(-897.77783203125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40559), FLOAT(-427.9649658203125), FLOAT(23.589996337890625), FLOAT(-1064.546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40560), FLOAT(-319.0919189453125), FLOAT(-2.49899959564209), FLOAT(-877.058837890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-345.39794921875), FLOAT(-38.49699401855469), FLOAT(-1406.296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40562), FLOAT(-216.21197509765625), FLOAT(-110.42498779296875), FLOAT(-1421.6826171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40563), FLOAT(149.7989501953125), FLOAT(-11.364997863769531), FLOAT(-1230.65576171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40564), FLOAT(-113.15298461914062), FLOAT(-22.52099609375), FLOAT(-1253.3046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(-511.7698974609375), FLOAT(-10.24599838256836), FLOAT(-1206.85595703125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(99.36398315429688), FLOAT(45.48500061035156), FLOAT(-703.1279296875), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40551), INT(-7), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40552), INT(-7), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40553), INT(-7), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40554), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40555), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40556), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40557), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40558), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40559), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40560), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40561), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40562), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40563), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40564), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40565), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40566), INT(-8), INT(0), INT(0)])
    CallFunction("EV_04_13_14_ALL_ENEMY_STOP_EFF", [])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(21.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40552), FLOAT(1000.0), FLOAT(20.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40553), FLOAT(1000.0), FLOAT(20.5), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40554), FLOAT(1000.0), FLOAT(175.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40555), FLOAT(1000.0), FLOAT(183.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40556), FLOAT(1000.0), FLOAT(190.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40557), FLOAT(1000.0), FLOAT(170.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40558), FLOAT(1000.0), FLOAT(160.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40559), FLOAT(1000.0), FLOAT(177.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40560), FLOAT(1000.0), FLOAT(198.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40561), FLOAT(1000.0), FLOAT(193.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40562), FLOAT(1000.0), FLOAT(196.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40563), FLOAT(1000.0), FLOAT(181.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40564), FLOAT(1000.0), FLOAT(190.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40565), FLOAT(1000.0), FLOAT(173.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40566), FLOAT(1000.0), FLOAT(175.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40555), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40556), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40557), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40558), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40559), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40560), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40562), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40563), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40564), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(520), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(521), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(522), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(523), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(524), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(525), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(526), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(527), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r01', or1(INT(3), INT(1024))])
    CallFunction("sound_play_se", [INT(42120), FLOAT(-3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41472), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40654), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42120), FLOAT(0.19999998807907104)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(96.28500366210938), FLOAT(279.343994140625), FLOAT(798.807861328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(82.48397827148438), FLOAT(173.74896240234375), FLOAT(473.1219482421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(74.38497924804688), FLOAT(334.4449462890625), FLOAT(727.684814453125), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(85.864990234375), FLOAT(329.971923828125), FLOAT(719.663818359375), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(800.0), FLOAT(1.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(512), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(513), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(514), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(526), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(527), INT(0), FLOAT(0.0)])
    CallFunction("screen_blur_set_camera", [INT(700), FLOAT(0.7999999523162842), FLOAT(5.0), FLOAT(150.0), INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("EV_04_13_14_ALL_ENEMY_PLAY_EFF", [])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("chr_stop_move", [INT(40554), INT(0)])
    CallFunction("chr_stop_move", [INT(40555), INT(0)])
    CallFunction("chr_stop_move", [INT(40556), INT(0)])
    CallFunction("chr_stop_move", [INT(40557), INT(0)])
    CallFunction("chr_stop_move", [INT(40558), INT(0)])
    CallFunction("chr_stop_move", [INT(40559), INT(0)])
    CallFunction("chr_stop_move", [INT(40560), INT(0)])
    CallFunction("chr_stop_move", [INT(40561), INT(0)])
    CallFunction("chr_stop_move", [INT(40562), INT(0)])
    CallFunction("chr_stop_move", [INT(40563), INT(0)])
    CallFunction("chr_stop_move", [INT(40564), INT(0)])
    CallFunction("chr_stop_move", [INT(40565), INT(0)])
    CallFunction("chr_stop_move", [INT(40566), INT(0)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(54.79798889160156), FLOAT(589.031982421875), FLOAT(910.223876953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40511), FLOAT(114.010986328125), FLOAT(730.599853515625), FLOAT(958.343994140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(77.62997436523438), FLOAT(559.16796875), FLOAT(934.121826171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-42.66899108886719), FLOAT(543.0), FLOAT(952.669921875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(6.3769989013671875), FLOAT(626.600830078125), FLOAT(917.02783203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40515), FLOAT(-60.347991943359375), FLOAT(628.414794921875), FLOAT(886.23583984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40518), FLOAT(-81.11697387695312), FLOAT(633.052978515625), FLOAT(925.331787109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40521), FLOAT(-13.079998016357422), FLOAT(605.5859375), FLOAT(971.927001953125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-71.15798950195312), FLOAT(579.551025390625), FLOAT(967.19482421875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(54.79399108886719), FLOAT(721.169921875), FLOAT(842.390869140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(-21.703994750976562), FLOAT(488.2039794921875), FLOAT(875.433837890625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40614), FLOAT(96.75799560546875), FLOAT(837.072021484375), FLOAT(953.02197265625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40616), FLOAT(22.12799835205078), FLOAT(807.35986328125), FLOAT(947.139892578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(-33.19200134277344), FLOAT(699.90185546875), FLOAT(840.56494140625), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40501), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40503), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40504), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40505), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40506), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40507), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40508), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40510), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40511), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40515), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40518), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40521), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40601), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40614), INT(0), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40616), INT(0), INT(180), INT(0)])
    CallFunction("chr_move_forward", [INT(40502), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40509), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40512), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40513), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40514), FLOAT(1000.0), add(FLOAT(100.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40516), FLOAT(1000.0), add(FLOAT(100.5999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40517), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40519), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40520), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40602), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40603), FLOAT(1000.0), add(FLOAT(101.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40604), FLOAT(1000.0), add(FLOAT(101.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40605), FLOAT(1000.0), add(FLOAT(98.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40606), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40607), FLOAT(1000.0), add(FLOAT(97.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40608), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40609), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40610), FLOAT(1000.0), add(FLOAT(99.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40611), FLOAT(1000.0), add(FLOAT(102.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40612), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40613), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40615), FLOAT(1000.0), add(FLOAT(99.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40617), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40618), FLOAT(1000.0), add(FLOAT(101.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40619), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40620), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40621), FLOAT(1000.0), add(FLOAT(101.89999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_curve_reset", [INT(40505)])
    CallFunction("chr_curve_add", [INT(40505), FLOAT(54.79798889160156), FLOAT(526.139892578125), FLOAT(921.31396484375)])
    CallFunction("chr_curve_add", [INT(40505), FLOAT(54.79798889160156), FLOAT(435.4859619140625), FLOAT(891.886962890625)])
    CallFunction("chr_curve_add", [INT(40505), FLOAT(54.79798889160156), FLOAT(354.1529541015625), FLOAT(784.5)])
    CallFunction("chr_curve_add", [INT(40505), FLOAT(54.79798889160156), FLOAT(321.239013671875), FLOAT(494.0579833984375)])
    CallFunction("chr_curve_to", [INT(40505), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40505), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40505), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.5), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(40511)])
    CallFunction("chr_curve_add", [INT(40511), FLOAT(114.010986328125), FLOAT(618.426025390625), FLOAT(978.122802734375)])
    CallFunction("chr_curve_add", [INT(40511), FLOAT(114.010986328125), FLOAT(464.0069580078125), FLOAT(958.512939453125)])
    CallFunction("chr_curve_add", [INT(40511), FLOAT(114.010986328125), FLOAT(355.427001953125), FLOAT(812.845947265625)])
    CallFunction("chr_curve_add", [INT(40511), FLOAT(114.010986328125), FLOAT(319.0198974609375), FLOAT(524.73681640625)])
    CallFunction("chr_curve_to", [INT(40511), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40511), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40511), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.6999998092651367), INT(10), INT(0), FLOAT(2.0)])
    CallFunction("chr_curve_reset", [INT(40503)])
    CallFunction("chr_curve_add", [INT(40503), FLOAT(77.62997436523438), FLOAT(525.0478515625), FLOAT(940.137939453125)])
    CallFunction("chr_curve_add", [INT(40503), FLOAT(77.62997436523438), FLOAT(438.3289794921875), FLOAT(925.349853515625)])
    CallFunction("chr_curve_add", [INT(40503), FLOAT(77.62997436523438), FLOAT(338.3109130859375), FLOAT(757.544921875)])
    CallFunction("chr_curve_add", [INT(40503), FLOAT(77.62997436523438), FLOAT(308.281005859375), FLOAT(516.48779296875)])
    CallFunction("chr_curve_to", [INT(40503), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40503), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40503), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.09999999403953552), INT(10), INT(0), FLOAT(1.8999996185302734)])
    CallFunction("chr_curve_reset", [INT(40507)])
    CallFunction("chr_curve_add", [INT(40507), FLOAT(-42.66899108886719), FLOAT(520.4580078125), FLOAT(956.64501953125)])
    CallFunction("chr_curve_add", [INT(40507), FLOAT(-42.66899108886719), FLOAT(395.3489990234375), FLOAT(953.429931640625)])
    CallFunction("chr_curve_add", [INT(40507), FLOAT(-42.66899108886719), FLOAT(286.5289306640625), FLOAT(800.682861328125)])
    CallFunction("chr_curve_add", [INT(40507), FLOAT(-42.66899108886719), FLOAT(240.719970703125), FLOAT(498.56201171875)])
    CallFunction("chr_curve_to", [INT(40507), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40507), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40507), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.19999998807907104), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(40501)])
    CallFunction("chr_curve_add", [INT(40501), FLOAT(6.3769989013671875), FLOAT(561.074951171875), FLOAT(928.10791015625)])
    CallFunction("chr_curve_add", [INT(40501), FLOAT(6.3769989013671875), FLOAT(415.3939208984375), FLOAT(889.02783203125)])
    CallFunction("chr_curve_add", [INT(40501), FLOAT(6.3769989013671875), FLOAT(324.1658935546875), FLOAT(730.076904296875)])
    CallFunction("chr_curve_add", [INT(40501), FLOAT(6.3769989013671875), FLOAT(277.1009521484375), FLOAT(497.1329345703125)])
    CallFunction("chr_curve_to", [INT(40501), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40501), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.5), INT(10), INT(0), FLOAT(1.799999713897705)])
    CallFunction("chr_curve_reset", [INT(40521)])
    CallFunction("chr_curve_add", [INT(40521), FLOAT(-13.079998016357422), FLOAT(566.89501953125), FLOAT(978.75)])
    CallFunction("chr_curve_add", [INT(40521), FLOAT(-13.079998016357422), FLOAT(429.9239501953125), FLOAT(917.176025390625)])
    CallFunction("chr_curve_add", [INT(40521), FLOAT(-13.079998016357422), FLOAT(300.8179931640625), FLOAT(735.0048828125)])
    CallFunction("chr_curve_add", [INT(40521), FLOAT(-13.079998016357422), FLOAT(259.44091796875), FLOAT(530.511962890625)])
    CallFunction("chr_curve_to", [INT(40521), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40521), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40521), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.2999999523162842), INT(10), INT(0), FLOAT(2.299999237060547)])
    CallFunction("chr_curve_reset", [INT(40504)])
    CallFunction("chr_curve_add", [INT(40504), FLOAT(-71.15798950195312), FLOAT(543.136962890625), FLOAT(973.615966796875)])
    CallFunction("chr_curve_add", [INT(40504), FLOAT(-71.15798950195312), FLOAT(406.958984375), FLOAT(909.89697265625)])
    CallFunction("chr_curve_add", [INT(40504), FLOAT(-71.15798950195312), FLOAT(328.3109130859375), FLOAT(753.23779296875)])
    CallFunction("chr_curve_add", [INT(40504), FLOAT(-71.15798950195312), FLOAT(286.7349853515625), FLOAT(506.91796875)])
    CallFunction("chr_curve_to", [INT(40504), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40504), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40504), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.0), INT(10), INT(0), FLOAT(1.8999996185302734)])
    CallFunction("chr_curve_reset", [INT(40510)])
    CallFunction("chr_curve_add", [INT(40510), FLOAT(54.79399108886719), FLOAT(560.345947265625), FLOAT(870.7490234375)])
    CallFunction("chr_curve_add", [INT(40510), FLOAT(54.79399108886719), FLOAT(424.0570068359375), FLOAT(842.199951171875)])
    CallFunction("chr_curve_add", [INT(40510), FLOAT(54.79399108886719), FLOAT(344.6239013671875), FLOAT(737.083984375)])
    CallFunction("chr_curve_add", [INT(40510), FLOAT(54.79399108886719), FLOAT(299.7659912109375), FLOAT(527.52490234375)])
    CallFunction("chr_curve_to", [INT(40510), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40510), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40510), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(1.1999998092651367), INT(10), INT(0), FLOAT(1.8999996185302734)])
    CallFunction("chr_curve_reset", [INT(40614)])
    CallFunction("chr_curve_add", [INT(40614), FLOAT(96.75799560546875), FLOAT(584.241943359375), FLOAT(997.60302734375)])
    CallFunction("chr_curve_add", [INT(40614), FLOAT(96.75799560546875), FLOAT(443.8919677734375), FLOAT(909.933837890625)])
    CallFunction("chr_curve_add", [INT(40614), FLOAT(96.75799560546875), FLOAT(361.4749755859375), FLOAT(749.43701171875)])
    CallFunction("chr_curve_add", [INT(40614), FLOAT(96.75799560546875), FLOAT(310.4110107421875), FLOAT(506.4619140625)])
    CallFunction("chr_curve_to", [INT(40614), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40614), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40614), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(1.1999998092651367), INT(10), INT(0), FLOAT(2.09999942779541)])
    CallFunction("chr_curve_reset", [INT(40616)])
    CallFunction("chr_curve_add", [INT(40616), FLOAT(22.12799835205078), FLOAT(648.392822265625), FLOAT(975.1689453125)])
    CallFunction("chr_curve_add", [INT(40616), FLOAT(22.12799835205078), FLOAT(486.5059814453125), FLOAT(930.740966796875)])
    CallFunction("chr_curve_add", [INT(40616), FLOAT(22.12799835205078), FLOAT(369.5069580078125), FLOAT(756.40087890625)])
    CallFunction("chr_curve_add", [INT(40616), FLOAT(22.12799835205078), FLOAT(301.388916015625), FLOAT(522.619873046875)])
    CallFunction("chr_curve_to", [INT(40616), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40616), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40616), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.8999998569488525), INT(10), INT(0), FLOAT(2.09999942779541)])
    CallFunction("chr_curve_reset", [INT(40601)])
    CallFunction("chr_curve_add", [INT(40601), FLOAT(-21.703994750976562), FLOAT(480.7239990234375), FLOAT(876.7529296875)])
    CallFunction("chr_curve_add", [INT(40601), FLOAT(-21.703994750976562), FLOAT(351.7869873046875), FLOAT(829.52587890625)])
    CallFunction("chr_curve_add", [INT(40601), FLOAT(-21.703994750976562), FLOAT(276.7178955078125), FLOAT(714.872802734375)])
    CallFunction("chr_curve_add", [INT(40601), FLOAT(-21.703994750976562), FLOAT(229.88299560546875), FLOAT(513.06689453125)])
    CallFunction("chr_curve_to", [INT(40601), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40601), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40601), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.0), INT(10), INT(0), FLOAT(2.09999942779541)])
    CallFunction("chr_curve_reset", [INT(40515)])
    CallFunction("chr_curve_add", [INT(40515), FLOAT(-60.347991943359375), FLOAT(529.68994140625), FLOAT(903.643798828125)])
    CallFunction("chr_curve_add", [INT(40515), FLOAT(-60.347991943359375), FLOAT(368.6669921875), FLOAT(836.14892578125)])
    CallFunction("chr_curve_add", [INT(40515), FLOAT(-60.347991943359375), FLOAT(261.118896484375), FLOAT(659.544921875)])
    CallFunction("chr_curve_add", [INT(40515), FLOAT(-60.347991943359375), FLOAT(221.64398193359375), FLOAT(499.56298828125)])
    CallFunction("chr_curve_to", [INT(40515), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40515), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40515), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.5), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(40518)])
    CallFunction("chr_curve_add", [INT(40518), FLOAT(-81.11697387695312), FLOAT(559.751953125), FLOAT(938.2568359375)])
    CallFunction("chr_curve_add", [INT(40518), FLOAT(-81.11697387695312), FLOAT(414.9439697265625), FLOAT(888.995849609375)])
    CallFunction("chr_curve_add", [INT(40518), FLOAT(-81.11697387695312), FLOAT(334.8179931640625), FLOAT(722.89892578125)])
    CallFunction("chr_curve_add", [INT(40518), FLOAT(-81.11697387695312), FLOAT(283.137939453125), FLOAT(518.683837890625)])
    CallFunction("chr_curve_to", [INT(40518), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40518), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40518), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.5), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(40506)])
    CallFunction("chr_curve_add", [INT(40506), FLOAT(-35.66499328613281), FLOAT(520.364990234375), FLOAT(903.239990234375)])
    CallFunction("chr_curve_add", [INT(40506), FLOAT(-35.66499328613281), FLOAT(386.94091796875), FLOAT(878.8330078125)])
    CallFunction("chr_curve_add", [INT(40506), FLOAT(-35.66499328613281), FLOAT(284.3529052734375), FLOAT(745.8408203125)])
    CallFunction("chr_curve_add", [INT(40506), FLOAT(-35.66499328613281), FLOAT(230.74395751953125), FLOAT(588.014892578125)])
    CallFunction("chr_curve_to", [INT(40506), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40506), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40506), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(1.0), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_curve_reset", [INT(40508)])
    CallFunction("chr_curve_add", [INT(40508), FLOAT(-33.19200134277344), FLOAT(567.35400390625), FLOAT(863.93701171875)])
    CallFunction("chr_curve_add", [INT(40508), FLOAT(-33.19200134277344), FLOAT(412.8590087890625), FLOAT(820.73681640625)])
    CallFunction("chr_curve_add", [INT(40508), FLOAT(-33.19200134277344), FLOAT(301.6309814453125), FLOAT(712.826904296875)])
    CallFunction("chr_curve_add", [INT(40508), FLOAT(-33.19200134277344), FLOAT(254.51995849609375), FLOAT(554.962890625)])
    CallFunction("chr_curve_to", [INT(40508), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_set_joint_rot", [INT(40508), 'world', INT(110), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_system_03", [INT(40508), INT(0), 'EV_04_13_14_JOINT_ROT', INT(110), INT(0), FLOAT(0.5), INT(10), INT(0), FLOAT(1.5)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40507), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40508), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40509), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40510), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40511), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40512), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40513), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40514), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40515), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40516), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40517), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40518), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40519), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40520), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40521), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40602), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40603), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40604), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40605), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40606), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40607), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40608), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40609), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40610), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40611), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40612), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40613), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40614), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40615), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40616), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40617), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40618), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40619), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40620), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40621), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.25), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-1.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_follow_chr", [INT(40566), FLOAT(-0.8299999237060547), FLOAT(3.809999465942383), FLOAT(14.493000030517578), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.966999053955078), FLOAT(-106.65798950195312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.74899673461914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(0.6619999408721924), FLOAT(3.190999984741211), FLOAT(11.833999633789062), FLOAT(2.0), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.086997985839844), FLOAT(-113.61798095703125), FLOAT(-0.0), FLOAT(2.0), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.58599853515625), FLOAT(2.0), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(50.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("screen_blur_set_camera", [INT(700), FLOAT(0.5), FLOAT(50.0), FLOAT(100.0), INT(0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_stop_move", [INT(40501), INT(0)])
    CallFunction("chr_stop_move", [INT(40502), INT(0)])
    CallFunction("chr_stop_move", [INT(40503), INT(0)])
    CallFunction("chr_stop_move", [INT(40504), INT(0)])
    CallFunction("chr_stop_move", [INT(40505), INT(0)])
    CallFunction("chr_stop_move", [INT(40506), INT(0)])
    CallFunction("chr_stop_move", [INT(40507), INT(0)])
    CallFunction("chr_stop_move", [INT(40508), INT(0)])
    CallFunction("chr_stop_move", [INT(40509), INT(0)])
    CallFunction("chr_stop_move", [INT(40510), INT(0)])
    CallFunction("chr_stop_move", [INT(40511), INT(0)])
    CallFunction("chr_stop_move", [INT(40512), INT(0)])
    CallFunction("chr_stop_move", [INT(40513), INT(0)])
    CallFunction("chr_stop_move", [INT(40514), INT(0)])
    CallFunction("chr_stop_move", [INT(40515), INT(0)])
    CallFunction("chr_stop_move", [INT(40516), INT(0)])
    CallFunction("chr_stop_move", [INT(40517), INT(0)])
    CallFunction("chr_stop_move", [INT(40518), INT(0)])
    CallFunction("chr_stop_move", [INT(40519), INT(0)])
    CallFunction("chr_stop_move", [INT(40520), INT(0)])
    CallFunction("chr_stop_move", [INT(40521), INT(0)])
    CallFunction("chr_stop_move", [INT(40601), INT(0)])
    CallFunction("chr_stop_move", [INT(40602), INT(0)])
    CallFunction("chr_stop_move", [INT(40603), INT(0)])
    CallFunction("chr_stop_move", [INT(40604), INT(0)])
    CallFunction("chr_stop_move", [INT(40605), INT(0)])
    CallFunction("chr_stop_move", [INT(40606), INT(0)])
    CallFunction("chr_stop_move", [INT(40607), INT(0)])
    CallFunction("chr_stop_move", [INT(40608), INT(0)])
    CallFunction("chr_stop_move", [INT(40609), INT(0)])
    CallFunction("chr_stop_move", [INT(40610), INT(0)])
    CallFunction("chr_stop_move", [INT(40611), INT(0)])
    CallFunction("chr_stop_move", [INT(40612), INT(0)])
    CallFunction("chr_stop_move", [INT(40613), INT(0)])
    CallFunction("chr_stop_move", [INT(40614), INT(0)])
    CallFunction("chr_stop_move", [INT(40615), INT(0)])
    CallFunction("chr_stop_move", [INT(40616), INT(0)])
    CallFunction("chr_stop_move", [INT(40617), INT(0)])
    CallFunction("chr_stop_move", [INT(40618), INT(0)])
    CallFunction("chr_stop_move", [INT(40619), INT(0)])
    CallFunction("chr_stop_move", [INT(40620), INT(0)])
    CallFunction("chr_stop_move", [INT(40621), INT(0)])
    CallFunction("EV_04_13_14_ALL_ENEMY_STOP_EFF", [])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("CHR_ERASE", [INT(40556)])
    CallFunction("CHR_ERASE", [INT(40558)])
    CallFunction("CHR_ERASE", [INT(40562)])
    CallFunction("CHR_ERASE", [INT(40563)])
    CallFunction("CHR_ERASE", [INT(40564)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(-55.96199035644531), subtract(FLOAT(125.87298583984375), INT(100)), subtract(FLOAT(-42.05198669433594), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(-51.5419921875), subtract(FLOAT(135.636962890625), INT(100)), subtract(FLOAT(105.81198120117188), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40557), FLOAT(-238.73095703125), subtract(FLOAT(122.11798095703125), INT(100)), subtract(FLOAT(-124.91000366210938), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40559), FLOAT(-427.9649658203125), subtract(FLOAT(98.62799072265625), INT(100)), subtract(FLOAT(-33.795989990234375), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40560), FLOAT(-140.44195556640625), subtract(FLOAT(122.66497802734375), INT(100)), subtract(FLOAT(13.528999328613281), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-345.39794921875), subtract(FLOAT(113.52999877929688), INT(100)), subtract(FLOAT(-324.5718994140625), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(-511.7698974609375), subtract(FLOAT(136.32696533203125), INT(100)), subtract(FLOAT(-163.93695068359375), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(27.894996643066406), subtract(FLOAT(159.10400390625), INT(100)), subtract(FLOAT(105.31399536132812), INT(800)), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40554), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40555), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40557), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40559), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40560), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40561), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40565), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40566), INT(-8), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40554), FLOAT(1000.0), FLOAT(160.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40555), FLOAT(1000.0), FLOAT(166.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40557), FLOAT(1000.0), FLOAT(170.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40559), FLOAT(1000.0), FLOAT(157.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40560), FLOAT(1000.0), FLOAT(172.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40561), FLOAT(1000.0), FLOAT(163.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40565), FLOAT(1000.0), FLOAT(162.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40566), FLOAT(1000.0), FLOAT(165.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40555), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40557), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40559), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40560), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(503), INT(40554), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(504), INT(40555), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(506), INT(40557), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(508), INT(40559), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(509), INT(40560), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(510), INT(40561), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(514), INT(40565), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(515), INT(40566), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("sound_play_se", [INT(42120), FLOAT(-6.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42188), FLOAT(4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(526), INT(40560), FLOAT(1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(520), INT(40555), FLOAT(-1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(521), INT(40559), FLOAT(-1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(0.057999998331069946), FLOAT(3.5769996643066406), FLOAT(12.916999816894531), FLOAT(3.0), INT(1), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.246997833251953), FLOAT(-117.65798950195312), FLOAT(-0.0), INT(3), INT(1), INT(-1)])
    CallFunction("camera_distance", [FLOAT(15.924999237060547), INT(3), INT(1), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(522), INT(40554), FLOAT(1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(523), INT(40566), FLOAT(-1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(525), INT(40565), FLOAT(1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(524), INT(40557), FLOAT(1.2170000076293945), FLOAT(1.9449996948242188), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42120), FLOAT(0.19999998807907104)])
    CallFunction("camera_follow_chr", [INT(40503), FLOAT(-5.282999038696289), FLOAT(7.232999801635742), FLOAT(3.8929996490478516), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.0329999923706055), FLOAT(-68.77798461914062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.30699920654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(0.09199997782707214), FLOAT(4.730998992919922), FLOAT(2.482999801635742), FLOAT(2.799999237060547), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.71299934387207), FLOAT(-71.53799438476562), FLOAT(-0.0), FLOAT(2.799999237060547), INT(1), INT(-1)])
    CallFunction("camera_distance", [FLOAT(21.55500030517578), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(300.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("terminate", [INT(40555), INT(0)])
    CallFunction("terminate", [INT(40554), INT(0)])
    CallFunction("terminate", [INT(40565), INT(0)])
    CallFunction("terminate", [INT(40566), INT(0)])
    CallFunction("terminate", [INT(40559), INT(0)])
    CallFunction("terminate", [INT(40560), INT(0)])
    CallFunction("terminate", [INT(40557), INT(0)])
    CallFunction("terminate", [INT(40561), INT(0)])
    CallFunction("CHR_ERASE", [INT(40555)])
    CallFunction("CHR_ERASE", [INT(40554)])
    CallFunction("CHR_ERASE", [INT(40565)])
    CallFunction("CHR_ERASE", [INT(40566)])
    CallFunction("CHR_ERASE", [INT(40559)])
    CallFunction("CHR_ERASE", [INT(40560)])
    CallFunction("CHR_ERASE", [INT(40557)])
    CallFunction("CHR_ERASE", [INT(40561)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(514), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(526), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_joint_rot", [INT(40501), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40503), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40504), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40505), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40506), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40507), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40508), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40510), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40511), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40515), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40518), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40521), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40601), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40614), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40616), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(40501), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40503), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40504), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40505), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40506), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40507), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40508), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40510), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40511), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40515), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40518), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40521), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40601), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40614), INT(2), 'InitEffPlay'])
    Command("SetAnimation", [INT(40616), INT(2), 'InitEffPlay'])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(22.190994262695312), FLOAT(-17.044998168945312), FLOAT(660.19287109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(77.62997436523438), FLOAT(-35.13299560546875), FLOAT(632.2587890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-71.15798950195312), FLOAT(-29.672996520996094), FLOAT(672.307861328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(54.79798889160156), FLOAT(-10.847000122070312), FLOAT(634.255859375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(6.94999885559082), FLOAT(-38.891998291015625), FLOAT(717.620849609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-32.92498779296875), FLOAT(-57.39299011230469), FLOAT(695.2919921875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(-33.19200134277344), FLOAT(-22.166000366210938), FLOAT(715.5029296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(78.37298583984375), FLOAT(-55.9949951171875), FLOAT(690.870849609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40511), FLOAT(63.019989013671875), FLOAT(-21.001998901367188), FLOAT(750.65380859375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40515), FLOAT(-45.21699523925781), FLOAT(-45.85099792480469), FLOAT(651.825927734375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40518), FLOAT(-81.11697387695312), FLOAT(0.25799989700317383), FLOAT(733.3369140625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40521), FLOAT(-35.727996826171875), FLOAT(-26.83599853515625), FLOAT(626.57080078125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(22.308998107910156), FLOAT(-39.68299865722656), FLOAT(600.996826171875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40614), FLOAT(36.35099792480469), FLOAT(3.714999198913574), FLOAT(760.5029296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40616), FLOAT(-30.71599578857422), FLOAT(-0.19199997186660767), FLOAT(770.243896484375), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40501), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40503), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40504), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40505), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40506), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40507), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40508), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40510), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40511), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40515), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40518), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40521), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40601), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40614), INT(10), INT(180), INT(0)])
    CallFunction("chr_set_rot", [INT(40616), INT(10), INT(180), INT(0)])
    CallFunction("chr_move_forward", [INT(40501), FLOAT(1000.0), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40503), FLOAT(1000.0), FLOAT(152.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40504), FLOAT(1000.0), FLOAT(143.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40505), FLOAT(1000.0), FLOAT(158.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40506), FLOAT(1000.0), FLOAT(145.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40507), FLOAT(1000.0), FLOAT(153.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40508), FLOAT(1000.0), FLOAT(160.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40510), FLOAT(1000.0), FLOAT(150.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40511), FLOAT(1000.0), FLOAT(142.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40515), FLOAT(1000.0), FLOAT(146.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40518), FLOAT(1000.0), FLOAT(151.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40521), FLOAT(1000.0), FLOAT(157.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40601), FLOAT(1000.0), FLOAT(152.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40614), FLOAT(1000.0), FLOAT(146.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40616), FLOAT(1000.0), FLOAT(149.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40503), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40504), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40505), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40506), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40507), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40508), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40510), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40511), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40515), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40518), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40521), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40614), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40616), INT(0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40503), 'world', INT(20), INT(2), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40503), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), INT(2)])
    CallFunction("chr_set_joint_pos", [INT(40521), 'world', INT(-14), INT(15), INT(0), INT(0), FLOAT(1.1999998092651367), INT(2)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(520), INT(40503), FLOAT(0.0), FLOAT(5.5), FLOAT(100.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(521), INT(40508), FLOAT(0.0), FLOAT(5.5), FLOAT(150.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_joint_pos", [INT(40506), 'world', INT(20), INT(-10), INT(0), INT(0), FLOAT(2.0), INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(522), INT(40506), FLOAT(0.0), FLOAT(5.5), FLOAT(350.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40521), FLOAT(0.0), FLOAT(5.5), FLOAT(3.0), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.6999998092651367), 'world', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40508), INT(0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), INT(0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(-2), INT(40508), INT(0), FLOAT(5.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40515), 'world', INT(-10), INT(5), INT(0), INT(0), FLOAT(2.0), INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(523), INT(40515), FLOAT(0.0), FLOAT(5.5), FLOAT(150.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.21999996900558472)])
    CallFunction("chr_set_joint_pos", [INT(40508), 'world', INT(0), INT(0), INT(-300), INT(0), FLOAT(3.0), INT(1)])
    CallFunction("chr_set_joint_pos", [INT(40501), 'world', INT(5), INT(-15), INT(0), INT(0), FLOAT(2.0), INT(3)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(524), INT(40501), FLOAT(0.0), FLOAT(5.5), FLOAT(350.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(523), INT(0), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(-2), INT(40304), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'world', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(525), INT(40515), INT(-1), FLOAT(5.5), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_joint_pos", [INT(40304), 'world', INT(0), INT(0), INT(-300), INT(0), FLOAT(3.0), INT(1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40503), FLOAT(0.0), FLOAT(5.5), FLOAT(3.0), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.6999998092651367), 'world', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(0.3399999141693115)])
    CallFunction("chr_set_joint_pos", [INT(40503), 'world', INT(0), INT(0), INT(1), INT(0), FLOAT(2.0), INT(1)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40507), FLOAT(0.0), FLOAT(5.5), FLOAT(3.0), FLOAT(0.0), FLOAT(180.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.6999998092651367), 'world', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(-2), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_play_se", [INT(42188), FLOAT(4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_follow_chr", [INT(40554), FLOAT(0.06499999761581421), FLOAT(3.8559999465942383), FLOAT(16.402000427246094), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.072999954223633), FLOAT(-68.0579833984375), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.053997039794922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(-1.497999668121338), FLOAT(2.932999610900879), FLOAT(12.381999969482422), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.312999725341797), FLOAT(-78.697998046875), FLOAT(-4.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.371994018554688), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_ERASE", [INT(40503)])
    CallFunction("CHR_ERASE", [INT(40504)])
    CallFunction("CHR_ERASE", [INT(40505)])
    CallFunction("CHR_ERASE", [INT(40506)])
    CallFunction("CHR_ERASE", [INT(40507)])
    CallFunction("CHR_ERASE", [INT(40508)])
    CallFunction("CHR_ERASE", [INT(40510)])
    CallFunction("CHR_ERASE", [INT(40511)])
    CallFunction("CHR_ERASE", [INT(40515)])
    CallFunction("CHR_ERASE", [INT(40518)])
    CallFunction("CHR_ERASE", [INT(40521)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("CHR_ERASE", [INT(40614)])
    CallFunction("CHR_ERASE", [INT(40616)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40501)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40503)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40504)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40505)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40506)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40507)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40508)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40510)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40511)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40515)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40518)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40521)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40601)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40614)])
    CallFunction("EV_04_13_14_ENEMY_STOP_EFF", [INT(40616)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(40555)])
    CallFunction("CHR_SHOW", [INT(40554)])
    CallFunction("CHR_SHOW", [INT(40565)])
    CallFunction("CHR_SHOW", [INT(40566)])
    CallFunction("CHR_SHOW", [INT(40559)])
    CallFunction("CHR_SHOW", [INT(40560)])
    CallFunction("CHR_SHOW", [INT(40557)])
    CallFunction("CHR_SHOW", [INT(40561)])
    CallFunction("chr_set_pos", [INT(40554), FLOAT(207.5069580078125), FLOAT(65.55697631835938), FLOAT(-702.462890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40555), FLOAT(155.69097900390625), FLOAT(57.31999206542969), FLOAT(-655.533935546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40557), FLOAT(24.737998962402344), FLOAT(102.40798950195312), FLOAT(-669.85791015625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40559), FLOAT(-164.4959716796875), FLOAT(32.76100158691406), FLOAT(-651.033935546875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40560), FLOAT(123.0269775390625), FLOAT(82.37100219726562), FLOAT(-640.471923828125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40561), FLOAT(-81.92898559570312), FLOAT(43.00299072265625), FLOAT(-770.532958984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40565), FLOAT(-248.30096435546875), FLOAT(90.74697875976562), FLOAT(-719.495849609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40566), FLOAT(142.9169921875), FLOAT(47.64698791503906), FLOAT(-731.261962890625), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40554), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40555), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40557), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40559), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40560), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40561), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40565), INT(-8), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40566), INT(-8), INT(0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(503), INT(40554), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(504), INT(40555), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(506), INT(40557), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(508), INT(40559), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(509), INT(40560), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(510), INT(40561), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(514), INT(40565), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(515), INT(40566), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'world', or1(INT(3), INT(1024))])
    Command("Cmd_system_03", [INT(40555), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40554), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0), INT(1)])
    Command("Cmd_system_03", [INT(40565), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40566), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40559), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40560), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40557), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    Command("Cmd_system_03", [INT(40561), INT(0), 'EV_04_13_14_GUNSHIP_GUN', INT(0)])
    CallFunction("chr_move_forward", [INT(40554), FLOAT(1000.0), FLOAT(160.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40555), FLOAT(1000.0), FLOAT(166.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40557), FLOAT(1000.0), FLOAT(170.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40559), FLOAT(1000.0), FLOAT(157.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40560), FLOAT(1000.0), FLOAT(172.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40561), FLOAT(1000.0), FLOAT(163.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40565), FLOAT(1000.0), FLOAT(162.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40566), FLOAT(1000.0), FLOAT(165.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40555), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40557), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40559), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40560), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40561), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40565), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40566), INT(0), INT(0)])
    CallFunction("chr_set_joint_pos", [INT(40554), 'world', INT(-15), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(40554), 'world', INT(0), INT(0), INT(-10), INT(0), FLOAT(3.0), INT(3)])
    CallFunction("chr_set_joint_rot", [INT(40555), 'world', INT(0), INT(0), INT(-8), INT(0), FLOAT(0.0), INT(1)])
    CallFunction("chr_set_joint_rot", [INT(40555), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(1.6999998092651367), INT(2)])
    CallFunction("chr_set_joint_pos", [INT(40555), 'world', INT(12), INT(0), INT(0), INT(0), FLOAT(1.6999998092651367), INT(2)])
    CallFunction("sound_play_se", [INT(42106), FLOAT(-10.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40560), FLOAT(6.222999572753906), FLOAT(4.354999542236328), FLOAT(90.0), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(1.5), FLOAT(0.6999998092651367), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(522), INT(40566), FLOAT(1.2170000076293945), FLOAT(1.6449999809265137), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_set_joint_pos", [INT(40554), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("terminate", [INT(40560), INT(0)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(-2), INT(40301), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0), FLOAT(0.25), FLOAT(0.25), FLOAT(0.25), FLOAT(0.0), 'world', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(520), INT(40560), FLOAT(6.222999572753906), FLOAT(4.354999542236328), FLOAT(1.309999942779541), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_joint_pos", [INT(40301), 'world', INT(0), INT(0), INT(-300), INT(0), FLOAT(3.0), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_joint_pos", [INT(40560), 'world', INT(-8), INT(-50), INT(-230), INT(0), FLOAT(5.0), INT(1)])
    CallFunction("chr_set_joint_rot", [INT(40560), 'world', INT(5), INT(5), INT(-30), INT(0), FLOAT(5.0), INT(3)])
    CallFunction("sound_play_voice", [INT(65535), INT(40133), FLOAT(-2.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40554), subtract(FLOAT(-6.222999572753906), INT(16)), FLOAT(4.354999542236328), FLOAT(100.0), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(1.5), FLOAT(0.6999998092651367), '', INT(3)])
    CallFunction("chr_set_joint_rot", [INT(40554), 'world', INT(0), INT(0), INT(0), INT(0), FLOAT(3.5), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_voice", [INT(65535), INT(40134), FLOAT(-2.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(523), INT(40559), FLOAT(-1.2170000076293945), FLOAT(1.6449999809265137), FLOAT(9.113998413085938), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(41415), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(40555), FLOAT(-6.222999572753906), FLOAT(4.354999542236328), FLOAT(100.0), INT(0), INT(0), INT(0), INT(1), INT(1), FLOAT(1.5), FLOAT(0.6999998092651367), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41198), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(-2), INT(40302), FLOAT(-0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0), FLOAT(0.25), FLOAT(0.25), FLOAT(0.25), FLOAT(0.0), 'world', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(521), INT(40555), FLOAT(-6.222999572753906), FLOAT(4.354999542236328), FLOAT(1.309999942779541), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2), FLOAT(0.0), 'world', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_joint_pos", [INT(40302), 'world', INT(0), INT(0), INT(-300), INT(0), FLOAT(3.0), INT(1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_joint_pos", [INT(40555), 'world', INT(10), INT(-50), INT(-200), INT(0), FLOAT(6.0), INT(3)])
    CallFunction("chr_set_joint_rot", [INT(40555), 'world', INT(5), INT(-15), INT(30), INT(0), FLOAT(6.0), INT(3)])
    CallFunction("terminate", [INT(40555), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42106), FLOAT(0.19999998807907104)])
    CallFunction("camera_follow_chr", [INT(40551), FLOAT(4.543998718261719), FLOAT(8.625), FLOAT(14.181999206542969), '', INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-4.672998428344727), FLOAT(228.6619873046875), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(42.87199401855469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_follow_chr_offset", [FLOAT(3.562999725341797), FLOAT(5.2779998779296875), FLOAT(20.59099578857422), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(40551), FLOAT(-5.552999496459961), FLOAT(231.1820068359375), FLOAT(-4.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(54.769989013671875), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1000.0), FLOAT(100.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ERASE", [INT(40555)])
    CallFunction("CHR_ERASE", [INT(40554)])
    CallFunction("CHR_ERASE", [INT(40565)])
    CallFunction("CHR_ERASE", [INT(40566)])
    CallFunction("CHR_ERASE", [INT(40559)])
    CallFunction("CHR_ERASE", [INT(40560)])
    CallFunction("CHR_ERASE", [INT(40557)])
    CallFunction("CHR_ERASE", [INT(40561)])
    CallFunction("terminate", [INT(40554), INT(0)])
    CallFunction("terminate", [INT(40557), INT(0)])
    CallFunction("terminate", [INT(40559), INT(0)])
    CallFunction("terminate", [INT(40561), INT(0)])
    CallFunction("terminate", [INT(40565), INT(0)])
    CallFunction("terminate", [INT(40566), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(514), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(515), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(516), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(517), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(518), INT(40551), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(519), INT(40552), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(520), INT(40552), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(521), INT(40552), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(522), INT(40552), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(523), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(524), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_l01', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(525), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r00', or1(INT(3), INT(1024))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(526), INT(40553), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(180), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'vernier_r01', or1(INT(3), INT(1024))])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-100.0), FLOAT(78.57199096679688), FLOAT(-241.54296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40552), FLOAT(146.88897705078125), FLOAT(78.20599365234375), FLOAT(-295.81689453125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40553), FLOAT(-371.3099365234375), FLOAT(78.38897705078125), FLOAT(-357.407958984375), FLOAT(0.0)])
    CallFunction("chr_move_forward", [INT(40551), FLOAT(1000.0), FLOAT(25.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40552), FLOAT(1000.0), FLOAT(24.0), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40553), FLOAT(1000.0), FLOAT(27.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40552), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40553), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(42120), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41631), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40551), INT(0), 'EV_04_13_14_ALBA_LASER'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40553), INT(0), 'EV_04_13_14_ALBA_LASER'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41630), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40551), INT(1), 'EV_04_13_14_ALBA_MISSILE'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(42120), FLOAT(0.19999998807907104)])
    CallFunction("sound_stop_se", [INT(41631), FLOAT(0.19999998807907104)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.225997924804688), FLOAT(-117.90899658203125), FLOAT(1038.46484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.740997314453125), FLOAT(-174.64697265625), FLOAT(-12.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(65.65298461914062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(32.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.5149993896484375), FLOAT(-111.41799926757812), FLOAT(1042.255859375), INT(4), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.14099884033203), FLOAT(-169.44696044921875), FLOAT(-7.0), INT(4), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(151.41400146484375), INT(4), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1000.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("chr_stop_move", [INT(40551), INT(0)])
    CallFunction("chr_stop_move", [INT(40552), INT(0)])
    CallFunction("chr_stop_move", [INT(40553), INT(0)])
    CallFunction("terminate", [INT(40551), INT(0)])
    CallFunction("terminate", [INT(40553), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(507), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(512), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(513), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(515), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(516), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(517), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(518), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(519), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(525), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(526), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(527), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(528), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(529), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(530), INT(0), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40551), INT(0), 'EV_04_13_14_FAR_BTL', FLOAT(-96.75698852539062), FLOAT(274.06689453125), FLOAT(-112.9229736328125)])
    Command("Cmd_system_03", [INT(40552), INT(0), 'EV_04_13_14_FAR_BTL', FLOAT(146.88897705078125), FLOAT(250.8399658203125), FLOAT(-23.756996154785156)])
    Command("Cmd_system_03", [INT(40553), INT(0), 'EV_04_13_14_FAR_BTL', FLOAT(-370.325927734375), FLOAT(262.5599365234375), FLOAT(-127.21600341796875)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3003), INT(-2), FLOAT(-96.75698852539062), FLOAT(274.06689453125), FLOAT(112.9229736328125), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0)])
    Command("SetAnimation", [INT(40502), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40509), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40512), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40513), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40514), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40516), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40517), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40519), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40520), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40602), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40603), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40604), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40605), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40606), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40607), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40608), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40609), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40610), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40611), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40612), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40613), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40615), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40617), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40618), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40619), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40620), INT(3), 'InitEffPlay'])
    Command("SetAnimation", [INT(40621), INT(3), 'InitEffPlay'])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(58.38999938964844), add(FLOAT(281.032958984375), INT(70)), FLOAT(1004.73681640625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(-110.302978515625), add(FLOAT(313.1400146484375), INT(70)), FLOAT(929.10498046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40512), FLOAT(-50.852996826171875), add(FLOAT(256.0399169921875), INT(100)), FLOAT(1029.73388671875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40513), FLOAT(31.264999389648438), add(FLOAT(111.48699951171875), INT(100)), FLOAT(1051.1748046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40514), FLOAT(33.18699645996094), add(FLOAT(130.26397705078125), INT(100)), FLOAT(944.947998046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40516), FLOAT(-20.56999969482422), add(FLOAT(183.35498046875), INT(100)), FLOAT(992.135986328125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40517), FLOAT(-3.758999824523926), add(FLOAT(333.1209716796875), INT(20)), FLOAT(925.73779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40519), FLOAT(-100.38998413085938), add(FLOAT(210.3289794921875), INT(100)), FLOAT(1032.375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40520), FLOAT(-16.672996520996094), add(FLOAT(350.0050048828125), INT(20)), FLOAT(1018.099853515625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40602), FLOAT(2.621999740600586), add(FLOAT(221.6839599609375), INT(100)), FLOAT(848.2998046875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40603), FLOAT(1.6409997940063477), add(FLOAT(249.032958984375), INT(100)), FLOAT(1123.16796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40604), FLOAT(162.10296630859375), add(FLOAT(151.22998046875), INT(100)), FLOAT(1032.23583984375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40605), FLOAT(-191.6219482421875), add(FLOAT(371.81396484375), INT(100)), FLOAT(945.761962890625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40606), FLOAT(93.63299560546875), add(FLOAT(83.38699340820312), INT(100)), FLOAT(923.867919921875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40607), FLOAT(-98.60498046875), add(FLOAT(179.60797119140625), INT(100)), FLOAT(880.68994140625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40608), FLOAT(162.595947265625), add(FLOAT(349.8900146484375), INT(100)), FLOAT(934.784912109375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40609), FLOAT(-114.0159912109375), add(FLOAT(344.9840087890625), INT(100)), FLOAT(1076.98681640625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40610), FLOAT(95.77398681640625), add(FLOAT(496.73193359375), INT(100)), FLOAT(837.3359375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40611), FLOAT(126.75997924804688), add(FLOAT(271.1729736328125), INT(100)), FLOAT(1061.3779296875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40612), FLOAT(-127.59597778320312), add(FLOAT(114.73898315429688), INT(100)), FLOAT(935.94091796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40613), FLOAT(81.93399047851562), add(FLOAT(400.697998046875), INT(100)), FLOAT(921.473876953125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40615), FLOAT(-92.87197875976562), add(FLOAT(444.22900390625), INT(100)), FLOAT(985.010009765625), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40617), FLOAT(-61.04399108886719), add(FLOAT(401.3609619140625), INT(100)), FLOAT(963.02294921875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40618), FLOAT(-17.808998107910156), add(FLOAT(464.44189453125), INT(100)), FLOAT(1041.1689453125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40619), FLOAT(24.995994567871094), add(FLOAT(490.18896484375), INT(100)), FLOAT(935.81591796875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40620), FLOAT(-18.751998901367188), add(FLOAT(552.64794921875), INT(100)), FLOAT(949.02001953125), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40621), FLOAT(-78.68399047851562), add(FLOAT(481.739013671875), INT(100)), FLOAT(884.35400390625), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40502), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40509), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40512), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40513), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40514), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40516), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40517), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40519), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40520), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40602), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40603), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40604), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40605), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40606), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40607), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40608), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40609), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40610), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40611), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40612), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40613), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40615), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40617), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40618), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40619), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40620), INT(80), INT(0), INT(0)])
    CallFunction("chr_set_rot", [INT(40621), INT(80), INT(0), INT(0)])
    CallFunction("chr_move_forward", [INT(40502), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40509), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40512), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40513), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40514), FLOAT(1000.0), add(FLOAT(100.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40516), FLOAT(1000.0), add(FLOAT(100.5999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40517), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40519), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40520), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40602), FLOAT(1000.0), add(FLOAT(98.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40603), FLOAT(1000.0), add(FLOAT(101.69998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40604), FLOAT(1000.0), add(FLOAT(101.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40605), FLOAT(1000.0), add(FLOAT(98.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40606), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40607), FLOAT(1000.0), add(FLOAT(97.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40608), FLOAT(1000.0), add(FLOAT(101.29998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40609), FLOAT(1000.0), add(FLOAT(98.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40610), FLOAT(1000.0), add(FLOAT(99.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40611), FLOAT(1000.0), add(FLOAT(102.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40612), FLOAT(1000.0), add(FLOAT(103.79998779296875), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40613), FLOAT(1000.0), add(FLOAT(99.39999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40615), FLOAT(1000.0), add(FLOAT(99.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40617), FLOAT(1000.0), add(FLOAT(99.0999755859375), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40618), FLOAT(1000.0), add(FLOAT(101.5), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40619), FLOAT(1000.0), add(FLOAT(102.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40620), FLOAT(1000.0), add(FLOAT(97.19998168945312), INT(30)), INT(0), INT(64)])
    CallFunction("chr_move_forward", [INT(40621), FLOAT(1000.0), add(FLOAT(101.89999389648438), INT(30)), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(40502), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40509), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40512), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40513), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40514), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40516), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40517), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40519), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40520), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40602), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40603), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40604), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40605), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40606), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40607), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40608), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40609), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40610), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40611), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40612), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40613), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40615), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40617), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40618), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40619), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40620), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40621), INT(0), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.25), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41258), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42188), INT(1)])
    CallFunction("sound_stop_se", [INT(40124), INT(1)])
    CallFunction("sound_stop_se", [INT(41258), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x49f40
    set_current_function("EV_04_13_14_END")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_13_14_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()