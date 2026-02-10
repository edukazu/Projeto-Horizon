from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m7100",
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
	name= "CHR_MOVE_TURN_WALK",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(170.0), FLOAT(1.0)],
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
	name= "EMO_AOZAME",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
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
	name= "QSV321_11_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_00_GRANT_GUN",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_00_MONS_APPEAR",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_01_MONS_DEAD",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV321_11_02_END",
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
	name= "chr_delete_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_jump_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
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
	name= "chr_set_joint_rot",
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
	name= "chr_set_rim_power",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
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
	name= "chr_set_specular",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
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
	name= "game_open_party_select_menu",
	input_args  = [],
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
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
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
	name= "party_insert",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_chr_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(300), INT(540), FLOAT(1.0)],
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
	name= "wait_f",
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
#original file addr: 0x14164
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
#original file addr: 0x14176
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
#original file addr: 0x14191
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
#original file addr: 0x141a7
    set_current_function("wait_f")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_f

    Command("Cmd_system_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x141bd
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
#original file addr: 0x141e7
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
#original file addr: 0x1420c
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
#original file addr: 0x14227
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
#original file addr: 0x14242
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
#original file addr: 0x14267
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
#original file addr: 0x14287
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
#original file addr: 0x142b1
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
#original file addr: 0x142cc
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
#original file addr: 0x14300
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
#original file addr: 0x14316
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
#original file addr: 0x14331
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
#original file addr: 0x14351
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
#original file addr: 0x1437b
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
#original file addr: 0x14391
    set_current_function("chr_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_color

    Command("Cmd_characters_14", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x143c5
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
#original file addr: 0x143ea
    set_current_function("chr_set_specular")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_specular

    Command("Cmd_characters_16", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14423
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
#original file addr: 0x14443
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
#original file addr: 0x14463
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
#original file addr: 0x14492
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
#original file addr: 0x144c1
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
#original file addr: 0x144f0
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
#original file addr: 0x14515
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
#original file addr: 0x1453a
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
#original file addr: 0x14555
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
#original file addr: 0x1457a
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
#original file addr: 0x1459f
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
#original file addr: 0x145b5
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
#original file addr: 0x145d0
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
#original file addr: 0x145dd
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
#original file addr: 0x14616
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
#original file addr: 0x14631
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
#original file addr: 0x14647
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
#original file addr: 0x14654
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
#original file addr: 0x1466b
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
#original file addr: 0x14681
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
#original file addr: 0x1469c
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
#original file addr: 0x146c1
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
#original file addr: 0x146e1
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
#original file addr: 0x14701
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
#original file addr: 0x1471c
    set_current_function("chr_set_rim_power")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rim_power

    Command("Cmd_characters_6A", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1474b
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
#original file addr: 0x14770
    set_current_function("chr_jump_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(113), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_jump_to

    Command("Cmd_characters_71", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x147a9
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
#original file addr: 0x147c4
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
#original file addr: 0x147df
    set_current_function("chr_delete_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(130), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_delete_joint_controller

    Command("Cmd_characters_82", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14804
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
#original file addr: 0x1483d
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
#original file addr: 0x14871
    set_current_function("EMO_PA")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148b0
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148ef
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1492e
    set_current_function("EMO_WBIKKURI")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WBIKKURI

    CallFunction("chr_show_emotion", [INT(30), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1496d
    set_current_function("EMO_AOZAME")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_AOZAME

    CallFunction("chr_show_emotion", [INT(28), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149ac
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
#original file addr: 0x149d6
    set_current_function("party_insert")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_insert

    Command("Cmd_party_0D", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149fb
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
#original file addr: 0x14a16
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
#original file addr: 0x14a54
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
#original file addr: 0x14a74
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
#original file addr: 0x14a93
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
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
#original file addr: 0x14af4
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
#original file addr: 0x14b0c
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
#original file addr: 0x14b30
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
#original file addr: 0x14b3d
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
#original file addr: 0x14b4a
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
#original file addr: 0x14b6a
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
#original file addr: 0x14b85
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
#original file addr: 0x14b92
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
#original file addr: 0x14ba8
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
#original file addr: 0x14bc8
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
#original file addr: 0x14bd5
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
#original file addr: 0x14bfa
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
#original file addr: 0x14c29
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
#original file addr: 0x14c71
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
#original file addr: 0x14cc8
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
#original file addr: 0x14d1f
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
#original file addr: 0x14d49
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
#original file addr: 0x14d64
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
#original file addr: 0x14d89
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
#original file addr: 0x14dc9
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
#original file addr: 0x14dfd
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
#original file addr: 0x14e13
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
#original file addr: 0x14e29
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
#original file addr: 0x14e4e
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
#original file addr: 0x14e78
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
#original file addr: 0x14ea2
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
#original file addr: 0x14eb8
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
#original file addr: 0x14ed8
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
#original file addr: 0x14efd
    set_current_function("ui_chr_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_chr_name_visual

    Command("Cmd_ui_00", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14f27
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
#original file addr: 0x14f3d
    set_current_function("game_open_party_select_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

#Instructions game_open_party_select_menu

    Command("Cmd_achievements_12", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14f4a
    set_current_function("CROSS_FADE")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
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
#original file addr: 0x14f8a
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
#original file addr: 0x15038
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
#original file addr: 0x1506e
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
#original file addr: 0x150a4
    set_current_function("CHR_MOVE_TURN_WALK")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_MOVE_TURN_WALK

    CallFunction("chr_move_to", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_0"), INT(1), INT(4194304)])
    CallFunction("chr_set_move_end_turn", [LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(3), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1510d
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
#original file addr: 0x16096
    set_current_function("CHR_SHOW")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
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
#original file addr: 0x160d5
    set_current_function("CHR_ERASE")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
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
#original file addr: 0x16114
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16156
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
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
#original file addr: 0x16241
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16271
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_45", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_45")

    JumpWhenFalse("Loc_47", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_46')

    Label("Loc_48")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_46")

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
#original file addr: 0x164cb
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 80,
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
#original file addr: 0x16562
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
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
#original file addr: 0x165f1
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 84,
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
#original file addr: 0x16671
    set_current_function("Init")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m7100', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_m7100'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1668f
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x166c5
    set_current_function("LPST_setting")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_49", LoadResult(0))

    Label("Loc_49")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x166ea
    set_current_function("OBJECT_setting")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_50", LoadResult(0))

    Label("Loc_50")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1670f
    set_current_function("QSV321_11_00_MONS_APPEAR")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions QSV321_11_00_MONS_APPEAR

    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_set_stealth", [INT(65534), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_alpha", [INT(65534), INT(1), INT(2), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x167ea
    set_current_function("QSV321_11_00_GRANT_GUN")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30051', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41303), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(-90.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0)],
    )

#Instructions QSV321_11_00_GRANT_GUN


    Label("Loc_52")

    JumpWhenFalse("Loc_51", INT(1))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEv30051', INT(-1), INT(1), INT(1)])
    CallFunction("wait_f", [INT(10)])
    CallFunction("sound_play_se", [INT(41303), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(-2), INT(65534), INT(0), FLOAT(-0.19999998807907104), FLOAT(0.1199999749660492), FLOAT(-90.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.44999992847442627), FLOAT(0.44999992847442627), FLOAT(0.44999992847442627), FLOAT(0.0), 'RightArm_Point', INT(3)])
    CallFunction("wait_f", [INT(40)])
    JUMP('Loc_52')

    Label("Loc_51")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16905
    set_current_function("QSV321_11_00")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7632), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.37199997901916504), UNDEF(0x0), FLOAT(1.5969996452331543), UNDEF(0x0), FLOAT(-6.632999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.271999359130859), UNDEF(0x0), FLOAT(0.28600001335144043), UNDEF(0x0), FLOAT(-0.5260000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_7_30', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3etc_07b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3etc_07c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3chapter02c__10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'battle_sys/cond_white_light', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'battle/npca0000_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/evcetc_000', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'battle/ev3etc_07a', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/ev3chapter01__40', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'battle/atk_mon0009_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0315', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0315', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv02000', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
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
	array2 = [INT(40509), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.020999997854232788), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.052999496459961), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.6599998474121094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.730998992919922), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.3449997901916504), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.4790000915527344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5409998893737793), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(5.437999725341797), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.7049999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.782999038696289), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.719999313354492), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.078998565673828), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.375999927520752), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.018999099731445), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.678999900817871), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.852999687194824), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.804999828338623), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.422998428344727), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(1.7699999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.552999496459961), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(-0.7869999408721924), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.016998291015625), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(-0.19499999284744263), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.454998016357422), UNDEF(0x0), FLOAT(201.78900146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-1.3350000381469727), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.317998886108398), UNDEF(0x0), FLOAT(173.720947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(0.3059999942779541), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(-14.187999725341797), UNDEF(0x0), FLOAT(46.85899353027344), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-1.441999912261963), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.182998657226562), UNDEF(0x0), FLOAT(329.8009033203125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-2.796999931335449), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.717998504638672), UNDEF(0x0), FLOAT(6.017000198364258), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(2.810999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.618999481201172), UNDEF(0x0), FLOAT(351.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-4.278999328613281), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.765998840332031), UNDEF(0x0), FLOAT(9.428997039794922), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(4.21099853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.505998611450195), UNDEF(0x0), FLOAT(352.4669189453125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(6.592998504638672), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.2479991912841797), UNDEF(0x0), FLOAT(339.35400390625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-6.513999938964844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.925999641418457), UNDEF(0x0), FLOAT(16.49199676513672), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(7.500999450683594), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(0.878000020980835), UNDEF(0x0), FLOAT(318.180908203125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-7.901998519897461), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(-0.6589999198913574), UNDEF(0x0), FLOAT(45.51899719238281), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-7.230998992919922), UNDEF(0x0), FLOAT(0.06199999153614044), UNDEF(0x0), FLOAT(3.192999839782715), UNDEF(0x0), FLOAT(51.64898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(7.865999221801758), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(5.025999069213867), UNDEF(0x0), FLOAT(290.781982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(2.9639997482299805), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.5689997673034668), UNDEF(0x0), FLOAT(333.6669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(-3.2719993591308594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.9169998168945312), UNDEF(0x0), FLOAT(15.084999084472656), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.065999984741211), UNDEF(0x0), FLOAT(0.4859999418258667), UNDEF(0x0), FLOAT(-7.907999038696289), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(47100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5224), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1100), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'Anchorville Sewer System', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7879998683929443), UNDEF(0x0), FLOAT(0.40599989891052246), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.893997192382812), UNDEF(0x0), FLOAT(-168.66998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8249998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7099997997283936), UNDEF(0x0), FLOAT(0.4089999198913574), UNDEF(0x0), FLOAT(-12.141998291015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), "W-Wait, Grant! Just let me explain! I'm sure you'll", UNDEF(0x0), INT(10), UNDEF(0x0), 'understand if you just let me—', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAkire', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#E[9]#M_A#B_0><KR>', UNDEF(0x0), "You're sure, are you?", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07400000095367432), UNDEF(0x0), FLOAT(1.2430000305175781), UNDEF(0x0), FLOAT(-10.60799789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.58599853515625), UNDEF(0x0), FLOAT(32.56999206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.594999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.490999221801758), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'How many times did I beg you to stop this, only for', UNDEF(0x0), INT(10), UNDEF(0x0), 'you to refuse before even hearing me out?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), 'And then you forced me to cover up that entire damn', UNDEF(0x0), INT(10), UNDEF(0x0), 'facility!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(8197), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAkireEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1>', UNDEF(0x0), "If you didn't play with fire, I never would have had to", UNDEF(0x0), INT(10), UNDEF(0x0), 'do any of those things!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1><K>', UNDEF(0x0), "D-Don't make excuses! You're the one who decided", UNDEF(0x0), INT(10), UNDEF(0x0), 'to work with those masked people!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20699995756149292), UNDEF(0x0), FLOAT(1.5260000228881836), UNDEF(0x0), FLOAT(-10.487998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9459998607635498), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(-11.312000274658203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1329999566078186), UNDEF(0x0), FLOAT(1.494999885559082), UNDEF(0x0), FLOAT(-10.562000274658203), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41052), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv31000', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41052), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9570000171661377), UNDEF(0x0), FLOAT(0.41399991512298584), UNDEF(0x0), FLOAT(-12.164997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.13398742675781), UNDEF(0x0), FLOAT(-147.22998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4200000762939453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), 'Eek! Wh-Where did you get that?!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41943), UNDEF(0x0), 'Uh, ever hear of a little thing called connections?', UNDEF(0x0), INT(10), UNDEF(0x0), 'This is just another 4SPG on my docket.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3420000076293945), UNDEF(0x0), FLOAT(1.5460000038146973), UNDEF(0x0), FLOAT(-7.373998641967773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6539998054504395), UNDEF(0x0), FLOAT(-63.75), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4939999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3459997177124023), UNDEF(0x0), FLOAT(-71.02999877929688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03535Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(-0.44499993324279785), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.166000366210938), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L_7#G[6]#M_2#B_0#S_1><KR>', UNDEF(0x0), 'B-Bastard! I already agreed to pay you a fortune to', UNDEF(0x0), INT(10), UNDEF(0x0), 'get me off the hook!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41944), UNDEF(0x0), 'Hah. Sure you did. But talk is cheap. You want', UNDEF(0x0), INT(10), UNDEF(0x0), 'results, you pay my full fee.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41945), UNDEF(0x0), '5,000 mira an hour—pony that up, and any request', UNDEF(0x0), INT(10), UNDEF(0x0), 'you got is fair game next time around.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_N#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41946), UNDEF(0x0), "Though...it doesn't seem like that'll be happening.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.33899998664855957), UNDEF(0x0), FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(-10.692996978759766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-28.90599822998047), UNDEF(0x0), FLOAT(11.289997100830078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.099998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(8198), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#L_7#G[6]#M_2#B_0>', UNDEF(0x0), 'Haah... Haah...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L[3]#G[4]#M_6#B_0><KR>', UNDEF(0x0), 'EEEEEEEK! AIDIOS!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0749998092651367), UNDEF(0x0), FLOAT(1.2369999885559082), UNDEF(0x0), FLOAT(-8.792999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.213996887207031), UNDEF(0x0), FLOAT(176.69000244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0909996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.36299991607666), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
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
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Van's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), "Don't go uppin' the prices and chargin' more than the", UNDEF(0x0), INT(10), UNDEF(0x0), 'real thing.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E_E#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41947), UNDEF(0x0), 'Well, well...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.020999997854232788), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.23799997568130493), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.6599998474121094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.3569998741149902), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.3449997901916504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5230000019073486), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5409998893737793), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.875999927520752), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.7049999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.186999797821045), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.719999313354492), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.179999828338623), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.375999927520752), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.6649999618530273), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.678999900817871), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.29399991035461426), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.7699999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0769996643066406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0339999198913574), UNDEF(0x0), FLOAT(0.11800000071525574), UNDEF(0x0), FLOAT(-0.38499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.185999870300293), UNDEF(0x0), FLOAT(0.33799993991851807), UNDEF(0x0), FLOAT(-8.431999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1369999647140503), UNDEF(0x0), FLOAT(0.9900000095367432), UNDEF(0x0), FLOAT(-0.08100000023841858), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(-0.19499999284744263), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.454998016357422), UNDEF(0x0), FLOAT(285.262939453125), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(9.972000122070312), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(34636), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(1.4489998817443848), UNDEF(0x0), FLOAT(-5.583000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4479999542236328), UNDEF(0x0), FLOAT(1.6579999923706055), UNDEF(0x0), FLOAT(-4.8339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.057999998331069946), UNDEF(0x0), FLOAT(1.553999900817871), UNDEF(0x0), FLOAT(-5.668998718261719), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-0.013000000268220901), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.689998626708984), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I bet even you didn't expect I'd show up with such", UNDEF(0x0), INT(10), UNDEF(0x0), 'impeccable timing.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "You know I hold the cards here, right? Whether it's", UNDEF(0x0), INT(10), UNDEF(0x0), 'letting this geezer go, or helping the doc get his', UNDEF(0x0), INT(10), UNDEF(0x0), 'revenge...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_K#M_0#B_0>', UNDEF(0x0), "It's all up to me.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0><K>', UNDEF(0x0), 'Oh, I know. Not bad.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0><K>', UNDEF(0x0), "You've gotta be what, twenty? You're certainly more", UNDEF(0x0), INT(10), UNDEF(0x0), 'proficient than I was at that age.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_2#B_0><K>', UNDEF(0x0), 'Tch...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(1.5839996337890625), UNDEF(0x0), FLOAT(-0.33899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.137996673583984), UNDEF(0x0), FLOAT(-0.6549999713897705), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7839999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "If only you hadn't been influenced by one particular", UNDEF(0x0), INT(10), UNDEF(0x0), 'scumbag.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(1.560999870300293), UNDEF(0x0), FLOAT(-0.29399991035461426), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.618000030517578), UNDEF(0x0), FLOAT(19.06499481201172), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0099997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "This is the first time we're meeting, ain't it, imposter?", UNDEF(0x0), INT(10), UNDEF(0x0), "Though I guess I can't call you that, since it's not like", UNDEF(0x0), INT(10), UNDEF(0x0), 'spriggan is copyrighted or anything.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Seems like you tried to stir up some shit back at the', UNDEF(0x0), INT(10), UNDEF(0x0), "capital. I think it's about time you introduced", UNDEF(0x0), INT(10), UNDEF(0x0), 'yourself.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '???', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41948), UNDEF(0x0), 'Heh. Fine by me.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.36899995803833), UNDEF(0x0), FLOAT(0.17399996519088745), UNDEF(0x0), FLOAT(-7.135000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3049999475479126), UNDEF(0x0), FLOAT(168.13897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.418999671936035), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3429999351501465), UNDEF(0x0), FLOAT(1.4819998741149902), UNDEF(0x0), FLOAT(-7.255998611450195), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.86199951171875), UNDEF(0x0), FLOAT(-143.614990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6239995956420898), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3429999351501465), UNDEF(0x0), FLOAT(1.5709996223449707), UNDEF(0x0), FLOAT(-7.254999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.661998748779297), UNDEF(0x0), FLOAT(-158.4549560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7579998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8869998455047607), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c0446', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41941), UNDEF(0x0), "Name's Fabio Rosso. Drifted over from the city of", UNDEF(0x0), INT(10), UNDEF(0x0), 'Dijon not too long ago.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41942), UNDEF(0x0), "I'm pretty well known back in my neck of the woods,", UNDEF(0x0), INT(10), UNDEF(0x0), "but I'm guessin' you're outta that loop.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07499998807907104), UNDEF(0x0), FLOAT(1.5379996299743652), UNDEF(0x0), FLOAT(-0.25799989700317383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.177999496459961), UNDEF(0x0), FLOAT(-5.334999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.303999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'Nah, I remember hearing from Dingo about a guy', UNDEF(0x0), INT(10), UNDEF(0x0), 'who took things a little too far.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Back when Almata was still thriving, you used any', UNDEF(0x0), INT(10), UNDEF(0x0), "means necessary to attack anyone affiliated with 'em...", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Taking their mira, their goods, and then makin' it", UNDEF(0x0), INT(10), UNDEF(0x0), 'look like the work of Heiyue or Ouroboros.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'H-How is that even possible?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_0#B_0><K>', UNDEF(0x0), 'Heh. Not bad at all.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "What? There's no way he could do that, right?!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Like a naughty child...but even that doesn't begin to", UNDEF(0x0), INT(10), UNDEF(0x0), 'describe him.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.048999786376953), UNDEF(0x0), FLOAT(1.3539996147155762), UNDEF(0x0), FLOAT(0.7849998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.497997283935547), UNDEF(0x0), FLOAT(-30.654998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.555999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'I heard from their branch that such a person existed...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'But why would he go through all the trouble of', UNDEF(0x0), INT(10), UNDEF(0x0), 'leading Van here?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Y-Yeah! Especially using people who aren't involved!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(1.5779995918273926), UNDEF(0x0), FLOAT(-5.63599967956543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4479999542236328), UNDEF(0x0), FLOAT(1.6579999923706055), UNDEF(0x0), FLOAT(-4.8339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.057999998331069946), UNDEF(0x0), FLOAT(1.553999900817871), UNDEF(0x0), FLOAT(-5.668998718261719), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-0.013000000268220901), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.689998626708984), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Yeah. To put it plainly, I admire you, Van.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), "I admire the work you do as a spriggan, hoverin'", UNDEF(0x0), INT(10), UNDEF(0x0), "between light and shadow, determinin' your own", UNDEF(0x0), INT(10), UNDEF(0x0), 'definition of right and wrong.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You can think of me as a...self-servin' follower, if", UNDEF(0x0), INT(10), UNDEF(0x0), 'you like.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0><K>', UNDEF(0x0), 'I see...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(1.4459996223449707), UNDEF(0x0), FLOAT(-5.656000137329102), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.981998443603516), UNDEF(0x0), FLOAT(154.90496826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.30199432373047), UNDEF(0x0), FLOAT(164.344970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKangei', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), "But now that I've seen how you work up close and", UNDEF(0x0), INT(10), UNDEF(0x0), "personal, it's obvious you're nothin' more than a", UNDEF(0x0), INT(10), UNDEF(0x0), "bleedin' heart!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S[0]>', UNDEF(0x0), 'The spriggan I heard about would have wrapped', UNDEF(0x0), INT(10), UNDEF(0x0), 'everything up alone using his cool head!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_0#G[3]#M_6#B_0>', UNDEF(0x0), 'Using his cunning, merciless judgment, and his alone!', UNDEF(0x0), INT(10), UNDEF(0x0), "Didn't you even work behind the scenes during", UNDEF(0x0), INT(10), UNDEF(0x0), 'the war?!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3370000123977661), UNDEF(0x0), FLOAT(1.4459996223449707), UNDEF(0x0), FLOAT(0.1679999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.217998504638672), UNDEF(0x0), FLOAT(16.665000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5109996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.40199995040893555), UNDEF(0x0), FLOAT(1.4459996223449707), UNDEF(0x0), FLOAT(0.15199995040893555), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKangeiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[3]#M_6#B_0><K>', UNDEF(0x0), 'And now look at you! Surrounded by brats and broads', UNDEF(0x0), INT(10), UNDEF(0x0), "renderin' half-assed resolutions to valuable 4SPGs!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5339999198913574), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(0.4419999122619629), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.217998504638672), UNDEF(0x0), FLOAT(-57.97499084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2119998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5729999542236328), UNDEF(0x0), FLOAT(1.3350000381469727), UNDEF(0x0), FLOAT(0.38099992275238037), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_6#M_6#B_0><KR>', UNDEF(0x0), "And to top it all off, you'll cozy up and climb into bed", UNDEF(0x0), INT(10), UNDEF(0x0), "with the guild, the cops—swarmin' around like", UNDEF(0x0), INT(10), UNDEF(0x0), "law-abidin' roaches!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.057999998331069946), UNDEF(0x0), FLOAT(1.5520000457763672), UNDEF(0x0), FLOAT(-5.636999130249023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.02199935913086), UNDEF(0x0), FLOAT(176.14495849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9409999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.056999683380127), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYubisasiMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'Tell me, Van Arkride! Is that acceptable spriggan', UNDEF(0x0), INT(10), UNDEF(0x0), 'behavior?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00010', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.020999997854232788), UNDEF(0x0), FLOAT(1.5789999961853027), UNDEF(0x0), FLOAT(-0.33199989795684814), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.741996765136719), UNDEF(0x0), FLOAT(55.30499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0419998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M[2+4#100w2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), "...Well, it's true we look like we're playin' house.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'If I met up with the me of last year, he might say', UNDEF(0x0), INT(10), UNDEF(0x0), "somethin' similar.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M[2]#B[7]><KR>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(1.5839996337890625), UNDEF(0x0), FLOAT(-0.33899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.137996673583984), UNDEF(0x0), FLOAT(-0.6549999713897705), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7839999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Or he would, if you hadn't been influenced by a", UNDEF(0x0), INT(10), UNDEF(0x0), 'particular scumbag.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYubisasiMaeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.22299998998641968), UNDEF(0x0), FLOAT(1.0679998397827148), UNDEF(0x0), FLOAT(-0.4819999933242798), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.737998962402344), UNDEF(0x0), FLOAT(4.385000228881836), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.892999649047852), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.10099983215332), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0><K>', UNDEF(0x0), 'What do you mean, Van?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'The informant Giacomo Conte, who was presumed', UNDEF(0x0), INT(10), UNDEF(0x0), 'dead, appeared last night.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2839999198913574), UNDEF(0x0), FLOAT(1.303999900817871), UNDEF(0x0), FLOAT(1.4539999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.897998809814453), UNDEF(0x0), FLOAT(3.984999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5819997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "Wait, you're mixed up with that scumbag?!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(34636), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "S-So that's why you were looking into all those old", UNDEF(0x0), INT(10), UNDEF(0x0), '4SPGs in the capital...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "And you even used Inspector Daswani's name.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'All with the help of a very talented informant.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "You can't see the Vestiges. You're just being used", UNDEF(0x0), INT(10), UNDEF(0x0), 'by them.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.130000114440918), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.8849997520446777), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.817996978759766), UNDEF(0x0), FLOAT(-25.094993591308594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.182999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[33333332[autoE2]]#M_2#B_0>', UNDEF(0x0), "Exactly. He's not even as close to them as Ixs is.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'That definitely changes the tenor of the conversation.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'This young man, and the two over there, are but', UNDEF(0x0), INT(10), UNDEF(0x0), 'pieces to the Vestiges, easily discarded after use.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'You got that right.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.29499995708465576), UNDEF(0x0), FLOAT(1.0079998970031738), UNDEF(0x0), FLOAT(-10.208999633789062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.657999038696289), UNDEF(0x0), FLOAT(-178.81500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.520999908447266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Wh-What are you talking about?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "A-Are you saying that I'm just an innocent bystander,", UNDEF(0x0), INT(10), UNDEF(0x0), "caught up in someone else's mess?!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_A#M_2#B_0><KR>', UNDEF(0x0), 'Like hell. You did plenty of horrible shit on', UNDEF(0x0), INT(10), UNDEF(0x0), 'your own.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(1.5529999732971191), UNDEF(0x0), FLOAT(-5.640998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.582000732421875), UNDEF(0x0), FLOAT(133.5849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0409998893737793), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.902000427246094), UNDEF(0x0), FLOAT(144.42498779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Heh... Fine, I admit it.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "I'm here in Anchorville on old Giacomo's invitation,", UNDEF(0x0), INT(10), UNDEF(0x0), 'as of the night before last.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "And I did play a li'l part in yesterday's chaos.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09299999475479126), UNDEF(0x0), FLOAT(1.1440000534057617), UNDEF(0x0), FLOAT(-1.4629998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.417999267578125), UNDEF(0x0), FLOAT(5.144998550415039), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.830999374389648), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-0.16599994897842407), UNDEF(0x0), FLOAT(1.7489995956420898), UNDEF(0x0), FLOAT(-5.511999130249023), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(34636), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), "He's got a needlegun!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><K>', UNDEF(0x0), "T-That's—", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0><KR>', UNDEF(0x0), "That's the same weapon that Almata woman used in", UNDEF(0x0), INT(10), UNDEF(0x0), 'Oración.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06499999761581421), UNDEF(0x0), FLOAT(1.566999912261963), UNDEF(0x0), FLOAT(-5.629999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.061996459960938), UNDEF(0x0), FLOAT(-146.77496337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9559998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), "But callin' me nothin' but a piece to be discarded is a", UNDEF(0x0), INT(10), UNDEF(0x0), "bit much, don't you think?!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(70), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), 'RightArm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunCraft01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41247), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(506), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), 'RightArm', UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07999998331069946), UNDEF(0x0), FLOAT(1.5409998893737793), UNDEF(0x0), FLOAT(-5.942998886108398), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.25799560546875), UNDEF(0x0), FLOAT(-155.17498779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1029999852180481), UNDEF(0x0), FLOAT(1.5639996528625488), UNDEF(0x0), FLOAT(-5.880998611450195), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(43.217987060546875), UNDEF(0x0), FLOAT(-151.53497314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.043999671936035), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(0.052000001072883606), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-13.555000305175781), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.30199992656707764), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.843997955322266), UNDEF(0x0), FLOAT(330.4609375), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41203), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0>', UNDEF(0x0), 'Ahahaha!', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41203), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(0.1199999749660492), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightArm_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41203), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(0.935999870300293), UNDEF(0x0), FLOAT(0.4679999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.360999584197998), UNDEF(0x0), FLOAT(0.12599998712539673), UNDEF(0x0), FLOAT(-4.271999359130859), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5669999122619629), UNDEF(0x0), FLOAT(0.4679999351501465), UNDEF(0x0), FLOAT(0.6899998188018799), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), 'RightArm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41202), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.011999998241662979), UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), FLOAT(-0.3819999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.203998565673828), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41112), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.7179999351501465), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.897998809814453), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5360000133514404), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.356998443603516), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.303999900817871), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.920999526977539), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.6399993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.760000228881836), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.833000183105469), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.7699999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.552999496459961), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.663999557495117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.7779998779296875), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBackStep', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.441999912261963), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.250999450683594), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(19.79999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41293), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(1.5190000534057617), UNDEF(0x0), FLOAT(-5.689998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8259992599487305), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0909996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02799999713897705), UNDEF(0x0), FLOAT(1.1380000114440918), UNDEF(0x0), FLOAT(-5.670000076293945), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.345998764038086), UNDEF(0x0), FLOAT(-179.719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.319999694824219), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.69999694824219), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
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
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(40502), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.539999008178711), UNDEF(0x0), FLOAT(1.4709997177124023), UNDEF(0x0), FLOAT(-0.1369999647140503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5209999084472656), UNDEF(0x0), FLOAT(1.1389999389648438), UNDEF(0x0), FLOAT(7.668998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.769998550415039), UNDEF(0x0), FLOAT(2.0209999084472656), UNDEF(0x0), FLOAT(0.2869999408721924), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40504), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40507), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40507), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40510), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40510), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40506), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40507), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40510), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.011999130249023), UNDEF(0x0), FLOAT(1.2249999046325684), UNDEF(0x0), FLOAT(-0.1369999647140503), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.069999694824219), UNDEF(0x0), FLOAT(0.9849998950958252), UNDEF(0x0), FLOAT(9.083000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.202999114990234), UNDEF(0x0), FLOAT(1.8029999732971191), UNDEF(0x0), FLOAT(0.19499999284744263), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40503), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40509), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40505), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40505), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40505), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40505), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40505), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40508), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40509), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_MONS_APPEAR', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9689998626708984), UNDEF(0x0), FLOAT(1.1959996223449707), UNDEF(0x0), FLOAT(6.886999130249023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7059998512268066), UNDEF(0x0), FLOAT(-6.239999771118164), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(3), UNDEF(0x0), 'PlayDefaultEffect', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30050', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(-0.7089998722076416), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.088996887207031), UNDEF(0x0), FLOAT(334.7799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.35199999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.0469970703125), UNDEF(0x0), FLOAT(48.63800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.663999557495117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.7779998779296875), UNDEF(0x0), FLOAT(232.8280029296875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40506), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'Eight octopus demons and four bat demons,', UNDEF(0x0), INT(10), UNDEF(0x0), 'engaging!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "It's the ones from the underground lab, plus some", UNDEF(0x0), INT(10), UNDEF(0x0), 'from the Garten?!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'E-Factor contamination confirmed—including in', UNDEF(0x0), INT(10), UNDEF(0x0), 'Fabio Rosso himself!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.17899996042251587), UNDEF(0x0), FLOAT(0.994999885559082), UNDEF(0x0), FLOAT(-15.479999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.13398742675781), UNDEF(0x0), FLOAT(-167.27996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.625999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_00_GRANT_GUN', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0>', UNDEF(0x0), "D-Don't come any closer!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#L[3]#G[4]#M_6#B_0>', UNDEF(0x0), 'EEK! Why is this happening to me?!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><K>', UNDEF(0x0), 'XEROS, FIO!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5699999332427979), UNDEF(0x0), FLOAT(1.000999927520752), UNDEF(0x0), FLOAT(-14.354000091552734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.385997772216797), UNDEF(0x0), FLOAT(132.0799560546875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.503999710083008), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8059999942779541), UNDEF(0x0), FLOAT(0.6679999828338623), UNDEF(0x0), FLOAT(-14.314998626708984), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.105998992919922), UNDEF(0x0), FLOAT(134.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.615999221801758), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-7.468999862670898), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(-2.908999443054199), UNDEF(0x0), FLOAT(26.969993591308594), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(7.166999816894531), UNDEF(0x0), FLOAT(0.06199999153614044), UNDEF(0x0), FLOAT(-3.62399959564209), UNDEF(0x0), FLOAT(347.9110107421875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40503), UNDEF(0x0), FLOAT(5.07499885559082), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.8929998874664307), UNDEF(0x0), FLOAT(342.472900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40504), UNDEF(0x0), FLOAT(-4.8489990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.7129998207092285), UNDEF(0x0), FLOAT(34.9010009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40505), UNDEF(0x0), FLOAT(7.5839996337890625), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(3.0260000228881836), UNDEF(0x0), FLOAT(297.5859375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40506), UNDEF(0x0), FLOAT(-8.13699722290039), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(1.8949999809265137), UNDEF(0x0), FLOAT(69.58798217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40507), UNDEF(0x0), FLOAT(-7.58599853515625), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(5.762998580932617), UNDEF(0x0), FLOAT(51.64898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40508), UNDEF(0x0), FLOAT(6.229000091552734), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.680999755859375), UNDEF(0x0), FLOAT(264.1109619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40509), UNDEF(0x0), FLOAT(3.988999366760254), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.988999843597412), UNDEF(0x0), FLOAT(315.2379150390625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40510), UNDEF(0x0), FLOAT(-4.123998641967773), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.5809993743896484), UNDEF(0x0), FLOAT(39.735992431640625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.380998611450195), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(-2.920999526977539), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.841999053955078), UNDEF(0x0), FLOAT(23.149993896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(3.2789993286132812), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.600997924804688), UNDEF(0x0), FLOAT(333.5579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.1919994354248047), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.2599992752075195), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.072999954223633), UNDEF(0x0), FLOAT(211.46697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.6879997253417969), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.8859996795654297), UNDEF(0x0), FLOAT(145.85797119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.4579997062683105), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.119998931884766), UNDEF(0x0), FLOAT(137.2039794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(3.3319997787475586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.354000091552734), UNDEF(0x0), FLOAT(121.68899536132812), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-3.8969993591308594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.572999954223633), UNDEF(0x0), FLOAT(231.41595458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-3.798999786376953), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.453998565673828), UNDEF(0x0), FLOAT(248.03997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.6619997024536133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.97499942779541), UNDEF(0x0), FLOAT(232.79498291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(2.785999298095703), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.439998626708984), UNDEF(0x0), FLOAT(114.76797485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(2.785999298095703), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.439998626708984), UNDEF(0x0), FLOAT(114.30697631835938), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv30050', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1067), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(9996), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(-0.2979999780654907), UNDEF(0x0), FLOAT(0.8609998226165771), UNDEF(0x0), FLOAT(-14.801998138427734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0), FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(44900), UNDEF(0x0), 'WOOF!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(64), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(44906), UNDEF(0x0), 'We will ensure their safety!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.2100000381469727), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.1919994354248047), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8969998359680176), UNDEF(0x0), FLOAT(0.6639997959136963), UNDEF(0x0), FLOAT(-2.231999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6970000267028809), UNDEF(0x0), FLOAT(1.2230000495910645), UNDEF(0x0), FLOAT(-9.160999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.16699999570846558), UNDEF(0x0), FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(-2.101999282836914), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(42009), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), "You two back 'em up. Everyone else, prepare", UNDEF(0x0), INT(10), UNDEF(0x0), 'to attack!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'Got it!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "I'll give you a hand!", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0><K>', UNDEF(0x0), 'Heh. Time for us OGs to put an end to this!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.015999995172023773), UNDEF(0x0), FLOAT(1.549999713897705), UNDEF(0x0), FLOAT(-7.314998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.02599334716797), UNDEF(0x0), FLOAT(150.0799560546875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0249996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.011999998241662979), UNDEF(0x0), FLOAT(1.559999942779541), UNDEF(0x0), FLOAT(-7.295000076293945), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.545997619628906), UNDEF(0x0), FLOAT(146.32000732421875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8139998912811279), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-13.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41949), UNDEF(0x0), "<C2>Heh heh heh... All righty, then. Let's settle which", UNDEF(0x0), INT(10), UNDEF(0x0), 'one of us is the real deal.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0029999995604157448), UNDEF(0x0), FLOAT(1.5679998397827148), UNDEF(0x0), FLOAT(-7.326999664306641), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.854000091552734), UNDEF(0x0), FLOAT(-179.75994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6389999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(1.5629997253417969), UNDEF(0x0), FLOAT(-7.326000213623047), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6539998054504395), UNDEF(0x0), FLOAT(-179.63995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.00600004196167), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41113), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Left_eye', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Right_eye', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41950), UNDEF(0x0), "<C2><S4>We'll both lay the right to call ourselves spriggans on", UNDEF(0x0), INT(10), UNDEF(0x0), 'the line, VAN ARKRIDE!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03700000047683716), UNDEF(0x0), FLOAT(1.13100004196167), UNDEF(0x0), FLOAT(-7.292999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.934000015258789), UNDEF(0x0), FLOAT(175.91998291015625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.769998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.220998764038086), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.699996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), "Works for me! I'll teach you just what it means to be", UNDEF(0x0), INT(10), UNDEF(0x0), 'a spriggan, kid!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(42009), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_11_00

    CallFunction("EVENT_BEGIN", [INT(7632)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.37199997901916504), FLOAT(1.5969996452331543), FLOAT(-6.632999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-6.271999359130859), FLOAT(0.28600001335144043), FLOAT(-0.5260000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_7_30'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3etc_07b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3etc_07c', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3chapter02c__10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'battle_sys/cond_white_light', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'battle/npca0000_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/evcetc_000', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'battle/ev3etc_07a', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/ev3chapter01__40', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'battle/atk_mon0009_10', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(65), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(162), '', '', INT(0)])
    CallFunction("chr_create", [INT(8198), '', '', INT(0)])
    CallFunction("chr_create", [INT(8197), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0315', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0315', INT(0)])
    CallFunction("chr_create", [INT(40503), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40504), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40505), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40506), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40507), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40508), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40509), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40510), '', 'mon0315_c10', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(162), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8198), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8197), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8199), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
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
    Command("SetAnimation", [INT(8197), INT(2), 'AniEv02000', INT(0)])
    CallFunction("chr_face", [INT(8197), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(8198), '#E_6#M_2#B_0'])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(8199), INT(3), INT(0)])
    CallFunction("CHR_ERASE", [INT(64)])
    CallFunction("CHR_ERASE", [INT(65)])
    CallFunction("chr_set_flag", [INT(64), INT(8)])
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(159)])
    CallFunction("CHR_ERASE", [INT(162)])
    CallFunction("CHR_ERASE", [INT(62991)])
    CallFunction("CHR_ERASE", [INT(62992)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_ERASE", [INT(40502)])
    CallFunction("CHR_ERASE", [INT(40503)])
    CallFunction("CHR_ERASE", [INT(40504)])
    CallFunction("CHR_ERASE", [INT(40505)])
    CallFunction("CHR_ERASE", [INT(40506)])
    CallFunction("CHR_ERASE", [INT(40507)])
    CallFunction("CHR_ERASE", [INT(40508)])
    CallFunction("CHR_ERASE", [INT(40509)])
    CallFunction("CHR_ERASE", [INT(40510)])
    CallFunction("chr_set_stealth", [INT(62991), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(62991), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40501), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40502), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40503), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40504), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40505), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40506), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40507), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40508), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40509), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40510), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62991), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(62992), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40501), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40502), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40503), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40504), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40505), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40506), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40507), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40508), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40509), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40510), INT(0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(64)])
    CallFunction("CHR_ERASE", [INT(65)])
    CallFunction("chr_set_stealth", [INT(64), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(65), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.020999997854232788), FLOAT(0.0), FLOAT(2.052999496459961), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-0.6599998474121094), FLOAT(-0.0), FLOAT(4.730998992919922), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.3449997901916504), FLOAT(-0.0), FLOAT(3.4790000915527344), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.5409998893737793), FLOAT(-0.0), FLOAT(5.437999725341797), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(2.7049999237060547), FLOAT(0.0), FLOAT(4.782999038696289), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.719999313354492), FLOAT(0.0), FLOAT(4.078998565673828), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.375999927520752), FLOAT(0.0), FLOAT(6.018999099731445), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.678999900817871), FLOAT(0.0), FLOAT(2.852999687194824), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(1.804999828338623), FLOAT(-0.0), FLOAT(6.422998428344727), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(1.7699999809265137), FLOAT(0.0), FLOAT(6.552999496459961), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(-0.7869999408721924), FLOAT(0.0), FLOAT(-12.016998291015625), FLOAT(21.919998168945312)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(-0.19499999284744263), FLOAT(0.0), FLOAT(-10.454998016357422), FLOAT(201.78900146484375)])
    CallFunction("chr_set_pos", [INT(8199), FLOAT(-1.3350000381469727), FLOAT(0.0), FLOAT(-7.317998886108398), FLOAT(173.720947265625)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(0.3059999942779541), FLOAT(1.119999885559082), FLOAT(-14.187999725341797), FLOAT(46.85899353027344)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-1.441999912261963), FLOAT(0.0), FLOAT(-14.182998657226562), FLOAT(329.8009033203125)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-2.796999931335449), FLOAT(0.0), FLOAT(-9.717998504638672), FLOAT(6.017000198364258)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(2.810999870300293), FLOAT(0.0), FLOAT(-9.618999481201172), FLOAT(351.8709716796875)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-4.278999328613281), FLOAT(0.0), FLOAT(-6.765998840332031), FLOAT(9.428997039794922)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(4.21099853515625), FLOAT(0.0), FLOAT(-6.505998611450195), FLOAT(352.4669189453125)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(6.592998504638672), FLOAT(0.0), FLOAT(-3.2479991912841797), FLOAT(339.35400390625)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-6.513999938964844), FLOAT(0.0), FLOAT(-3.925999641418457), FLOAT(16.49199676513672)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(7.500999450683594), FLOAT(0.013999998569488525), FLOAT(0.878000020980835), FLOAT(318.180908203125)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(-7.901998519897461), FLOAT(0.013999998569488525), FLOAT(-0.6589999198913574), FLOAT(45.51899719238281)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-7.230998992919922), FLOAT(0.06199999153614044), FLOAT(3.192999839782715), FLOAT(51.64898681640625)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(7.865999221801758), FLOAT(0.013999998569488525), FLOAT(5.025999069213867), FLOAT(290.781982421875)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(2.9639997482299805), FLOAT(0.0), FLOAT(-1.5689997673034668), FLOAT(333.6669921875)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(-3.2719993591308594), FLOAT(0.0), FLOAT(-1.9169998168945312), FLOAT(15.084999084472656)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(8198), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(8197), INT(8198), INT(0)])
    CallFunction("chr_look_chr", [INT(8199), INT(8197), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-2.065999984741211), FLOAT(0.4859999418258667), FLOAT(-7.907999038696289), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(47100)])
    CallFunction("SOUND_PLAY_BGM", [INT(5224), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1100), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), 'Sistema de Esgoto de Anchorville'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7879998683929443), FLOAT(0.40599989891052246), FLOAT(-12.125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(31.893997192382812), FLOAT(-168.66998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8249998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7099997997283936), FLOAT(0.4089999198913574), FLOAT(-12.141998291015625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8197), '<#L_7#G[4]#M_6#B_0#S_1>', 'E-Espere, Grant! Deixe eu explicar! Tenho certeza', INT(10), 'que entenderá se apenas me deixar—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(8198), FLOAT(0.5)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvAkire'])
    Command("Cmd_text_06", [INT(8198), '<#E[9]#M_A#B_0><KR>', 'Tem certeza, é?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.07400000095367432), FLOAT(1.2430000305175781), FLOAT(-10.60799789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.58599853515625), FLOAT(32.56999206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.594999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.490999221801758), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(8198), '<#E[3]#M_2#B_0>', 'Quantas vezes eu implorei para você parar com isso,', INT(10), 'só pra você recusar antes mesmo de me ouvir?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8198), '<#E[7]#M_2#B_0>', 'E então você me forçou a encobrir toda aquela', INT(10), 'maldita instalação!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8198), INT(8197), FLOAT(0.5)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvAkireEnd'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8198), '<#L_7#G[3]#M_6#B_0#S_1>', 'Se você não brincasse com fogo, eu nunca teria que', INT(10), 'fazer nenhuma dessas coisas!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8197), '<#L_7#G[3]#M_6#B_0#S_1><K>', 'N-Não invente desculpas! Foi você quem decidiu', INT(10), 'trabalhar com aquele povo mascarado!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.20699995756149292), FLOAT(1.5260000228881836), FLOAT(-10.487998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.9459998607635498), FLOAT(1.119999885559082), FLOAT(-11.312000274658203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1329999566078186), FLOAT(1.494999885559082), FLOAT(-10.562000274658203), INT(2), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(8198), INT(16)])
    CallFunction("chr_set_flag", [INT(8199), INT(16)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvGunArmed'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(8198), INT(3), 'AniAttachEqu0211'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41052), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEv31000'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41052), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.1499996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.9570000171661377), FLOAT(0.41399991512298584), FLOAT(-12.164997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(35.13398742675781), FLOAT(-147.22998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4200000762939453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(8197), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("EMO_BIKHATE", [INT(8197), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(8197), '<#L_7#G[4]#M_2#B_0>', 'Iih! O-Onde você arranjou isso?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), '???'])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', INT(11), INT(41943), 'Ah, já ouviu falar de uma coisinha chamada conexões?', INT(10), 'Isso é só mais um 4SPG na minha lista.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), ''])
    CallFunction("camera_lookat", [FLOAT(-1.3420000076293945), FLOAT(1.5460000038146973), FLOAT(-7.373998641967773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6539998054504395), FLOAT(-63.75), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4939999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.3459997177124023), FLOAT(-71.02999877929688), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8197), INT(2), 'AniEv03535Loop', INT(0)])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(-0.44499993324279785), FLOAT(0.0), FLOAT(-11.166000366210938), FLOAT(21.919998168945312)])
    CallFunction("chr_look_chr", [INT(8197), INT(8199), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8197), '<#L_7#G[6]#M_2#B_0#S_1><KR>', 'D-Desgraçado! Eu já concordei em te pagar uma', INT(10), 'fortuna pra me livrar dessa!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(8199), '???'])
    Command("Cmd_text_06", [INT(8199), '<#E_8#M_0#B_0>', INT(11), INT(41944), 'Hah. Claro que concordou. Mas falar é fácil. Quer', INT(10), 'resultados, pague minha taxa integral.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', INT(11), INT(41945), '5.000 miras por hora—passa a grana, e qualquer', INT(10), 'pedido que tiver tá valendo na próxima.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_N#M_0#B_0>', INT(11), INT(41946), 'Embora... não pareça que isso vá acontecer.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), ''])
    CallFunction("camera_lookat", [FLOAT(-0.33899998664855957), FLOAT(1.4059996604919434), FLOAT(-10.692996978759766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-28.90599822998047), FLOAT(11.289997100830078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.099998474121094), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(8197), INT(8198), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8198), '<#L_7#G[6]#M_2#B_0>', 'Haah... Haah...'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(8197), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(8197), '<#L[3]#G[4]#M_6#B_0><KR>', 'AAAAAAH! AIDIOS!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.0749998092651367), FLOAT(1.2369999885559082), FLOAT(-8.792999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.213996887207031), FLOAT(176.69000244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0909996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.36299991607666), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(159)])
    CallFunction("chr_look_chr", [INT(0), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(8199), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(0), 'Voz do Van'])
    Command("Cmd_text_06", [INT(0), '<#E_K#M_2#B_0>', 'Não vá subindo os preços e cobrando mais do que', INT(10), 'o original.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(0), ''])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_face", [INT(8198), '#E_E#M_2#B[3]'])
    CallFunction("chr_face", [INT(8197), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(8199), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(8198), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(8198), INT(0), INT(90), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8197), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(8199), INT(0), INT(-90), FLOAT(0.5)])
    CallFunction("EMO_BIKHATE", [INT(8198), INT(0), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(8197), INT(0), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("EMO_PA", [INT(8199), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_set_display_name", [INT(8199), '???'])
    Command("Cmd_text_06", [INT(8199), '<#E_2#M_4#B_0>', INT(11), INT(41947), 'Ora, ora...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.020999997854232788), FLOAT(-0.0), FLOAT(-0.23799997568130493), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-0.6599998474121094), FLOAT(-0.0), FLOAT(1.3569998741149902), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(1.3449997901916504), FLOAT(0.0), FLOAT(0.5230000019073486), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.5409998893737793), FLOAT(-0.0), FLOAT(1.875999927520752), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(2.7049999237060547), FLOAT(0.0), FLOAT(1.186999797821045), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-2.719999313354492), FLOAT(-0.0), FLOAT(1.179999828338623), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-1.375999927520752), FLOAT(0.0), FLOAT(2.6649999618530273), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-1.678999900817871), FLOAT(-0.0), FLOAT(0.29399991035461426), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(159), FLOAT(1.7699999809265137), FLOAT(0.0), FLOAT(2.0769996643066406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(159), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_58"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_58")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_59"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_59")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_60"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_60")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_61")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_63")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(159), LoadResult(0)])

    Label("Loc_66")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0339999198913574), FLOAT(0.11800000071525574), FLOAT(-0.38499999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-2.185999870300293), FLOAT(0.33799993991851807), FLOAT(-8.431999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.1369999647140503), FLOAT(0.9900000095367432), FLOAT(-0.08100000023841858), INT(4), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(8198), '#E_E#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(8198), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8198), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvGunBtlWait', INT(0)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(-0.19499999284744263), FLOAT(0.0), FLOAT(-10.454998016357422), FLOAT(285.262939453125)])
    CallFunction("chr_look_reset", [INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(8199), FLOAT(9.972000122070312), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("flag", [INT(34636)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1809999942779541), FLOAT(1.4489998817443848), FLOAT(-5.583000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.4479999542236328), FLOAT(1.6579999923706055), FLOAT(-4.8339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.057999998331069946), FLOAT(1.553999900817871), FLOAT(-5.668998718261719), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_MOVE_TURN_WALK", [INT(8199), FLOAT(-0.013000000268220901), FLOAT(0.0), FLOAT(-5.689998626708984), FLOAT(0.0), FLOAT(170.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(8199)])
    Command("Cmd_text_06", [INT(8199), '<#E_0#M_0#B_0>', 'Aposto que nem você esperava que eu aparecesse', INT(10), 'com um timing tão impecável.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', 'Sabe que eu dou as cartas aqui, né? Seja deixar', INT(10), 'esse velho ir, ou ajudar o doutor a ter sua', INT(10), 'vingança...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_K#M_0#B_0>', 'Tudo depende de mim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0><K>', 'Ah, eu sei. Nada mal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0><K>', 'Você deve ter o quê, vinte anos? Com certeza é mais', INT(10), 'proficiente do que eu era nessa idade.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_2#B_0><K>', 'Tsc...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_move", [INT(8199)])
    CallFunction("chr_wait_turn", [INT(8199)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.04599998891353607), FLOAT(1.5839996337890625), FLOAT(-0.33899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.137996673583984), FLOAT(-0.6549999713897705), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7839999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Se ao menos não tivesse sido influenciado por um', INT(10), 'certo canalha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    JUMP('Loc_54')

    Label("Loc_53")

    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.003999998793005943), FLOAT(1.560999870300293), FLOAT(-0.29399991035461426), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.618000030517578), FLOAT(19.06499481201172), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0099997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'É a primeira vez que nos encontramos, né, impostor?', INT(10), 'Se bem que acho que não posso te chamar assim, já que', INT(10), 'spriggan não tem direitos autorais nem nada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Parece que você tentou causar confusão lá na', INT(10), 'capital. Acho que já passou da hora de se', INT(10), 'apresentar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), '???'])
    Command("Cmd_text_06", [INT(8199), '<#E_0#M_0#B_0>', INT(11), INT(41948), 'Heh. Por mim, tudo bem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(8199), ''])
    CallFunction("camera_lookat", [FLOAT(-1.36899995803833), FLOAT(0.17399996519088745), FLOAT(-7.135000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.3049999475479126), FLOAT(168.13897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.418999671936035), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.3429999351501465), FLOAT(1.4819998741149902), FLOAT(-7.255998611450195), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.86199951171875), FLOAT(-143.614990234375), FLOAT(-0.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6239995956420898), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-1.3429999351501465), FLOAT(1.5709996223449707), FLOAT(-7.254999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.661998748779297), FLOAT(-158.4549560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7579998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8869998455047607), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c0446', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', INT(11), INT(41941), 'Meu nome é Fabio Rosso. Cheguei da cidade de', INT(10), 'Dijon não faz muito tempo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_8#M_0#B_0>', INT(11), INT(41942), 'Sou bem conhecido nas minhas bandas,', INT(10), 'mas imagino que você esteja por fora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.07499998807907104), FLOAT(1.5379996299743652), FLOAT(-0.25799989700317383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.177999496459961), FLOAT(-5.334999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.303999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(5.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Nah, lembro de ouvir do Dingo sobre um cara', INT(10), 'que levava as coisas longe demais.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Quando a Almata ainda estava no auge, você usava qualquer', INT(10), 'meio necessário para atacar qualquer um ligado a eles...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Pegando o mira deles, as mercadorias, e fazendo', INT(10), 'parecer obra da Heiyue ou da Ouroboros.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("EMO_AOZAME", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_AOZAME", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_AOZAME", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'C-Como isso é possível?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_0#B_0><K>', 'Heh. Nada mal mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(10), INT(8199), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', 'O quê? Não tem como ele fazer isso, né?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0><K>', 'Como uma criança travessa... mas nem isso começa a', INT(10), 'descrevê-lo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.048999786376953), FLOAT(1.3539996147155762), FLOAT(0.7849998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.497997283935547), FLOAT(-30.654998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.555999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Ouvi da filial deles que tal pessoa existia...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Mas por que ele teria todo esse trabalho de', INT(10), 'trazer o Van até aqui?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(8199), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0><K>', 'É-É! Especialmente usando pessoas que não estão envolvidas!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.10899999737739563), FLOAT(1.5779995918273926), FLOAT(-5.63599967956543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.4479999542236328), FLOAT(1.6579999923706055), FLOAT(-4.8339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.057999998331069946), FLOAT(1.553999900817871), FLOAT(-5.668998718261719), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(3.0)])
    CallFunction("CHR_MOVE_TURN_WALK", [INT(8199), FLOAT(-0.013000000268220901), FLOAT(0.0), FLOAT(-5.689998626708984), FLOAT(0.0), FLOAT(170.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', 'É. Para ser direto, eu admiro você, Van.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E[3]#M_0#B_0>', 'Admiro o trabalho que você faz como spriggan, pairando', INT(10), 'entre luz e sombra, definindo o que é', INT(10), 'certo e errado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_0#M_0#B_0>', 'Pode pensar em mim como um... seguidor interesseiro, se', INT(10), 'quiser.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSianEnd'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0><K>', 'Entendo...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_move", [INT(8199)])
    CallFunction("chr_wait_turn", [INT(8199)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(1.4459996223449707), FLOAT(-5.656000137329102), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.981998443603516), FLOAT(154.90496826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.30199432373047), FLOAT(164.344970703125), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvKangei', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[6]#M_6#B_0#S_1>', 'Mas agora que vi como você trabalha de perto,', INT(10), 'tá na cara que você não passa de um', INT(10), 'coração mole!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[3]#M_6#B_0#S[0]>', 'O spriggan de quem ouvi falar teria resolvido', INT(10), 'tudo sozinho usando sua frieza!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#L_0#G[3]#M_6#B_0>', 'Usando sua astúcia, julgamento impiedoso, e só o dele!', INT(10), 'Você não trabalhou nos bastidores durante', INT(10), 'a guerra?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.3370000123977661), FLOAT(1.4459996223449707), FLOAT(0.1679999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.217998504638672), FLOAT(16.665000915527344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5109996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.40199995040893555), FLOAT(1.4459996223449707), FLOAT(0.15199995040893555), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(4.0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvKangeiEnd'])
    Command("Cmd_text_06", [INT(8199), '<#E[3]#M_6#B_0><K>', 'E agora olha pra você! Cercado de pirralhos e garotas,', INT(10), 'dando resoluções meia-boca para 4SPGs valiosos!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.5339999198913574), FLOAT(1.3329997062683105), FLOAT(0.4419999122619629), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.217998504638672), FLOAT(-57.97499084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2119998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.5729999542236328), FLOAT(1.3350000381469727), FLOAT(0.38099992275238037), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(8199), '<#E_6#M_6#B_0><KR>', 'E pra completar, você se aconchega e vai pra cama', INT(10), 'com a guilda, os tiras — infestando tudo como', INT(10), 'baratas cumpridoras da lei!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.057999998331069946), FLOAT(1.5520000457763672), FLOAT(-5.636999130249023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.02199935913086), FLOAT(176.14495849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9409999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.056999683380127), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvYubisasiMae'])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[3]#M_2#B_0>', 'Me diga, Van Arkride! Esse é um comportamento aceitável', INT(10), 'para um spriggan?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv00010'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.020999997854232788), FLOAT(1.5789999961853027), FLOAT(-0.33199989795684814), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.741996765136719), FLOAT(55.30499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0419998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E[3]#M[2+4#100w2]#B_0'])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', '...Bem, é verdade que parece que estamos brincando de casinha.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Se eu encontrasse o eu do ano passado, ele poderia dizer', INT(10), 'algo parecido.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0><KR>', 'Ah...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_8#M[2]#B[7]><KR>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.04599998891353607), FLOAT(1.5839996337890625), FLOAT(-0.33899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.137996673583984), FLOAT(-0.6549999713897705), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7839999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Ou ele seria, se você não tivesse sido influenciado por um', INT(10), 'certo canalha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_look_chr", [INT(2), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(8199), FLOAT(0.5)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvYubisasiMaeEnd'])

    Label("Loc_54")

    CallFunction("camera_lookat", [FLOAT(0.22299998998641968), FLOAT(1.0679998397827148), FLOAT(-0.4819999933242798), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.737998962402344), FLOAT(4.385000228881836), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.892999649047852), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.10099983215332), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(5.0)])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(8199), '#E_2#M_2#B_0'])
    CallFunction("EMO_WBIKKURI", [INT(8199), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0><K>', 'O que você quer dizer, Van?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0><KR>', 'O informante Giacomo Conte, presumido', INT(10), 'morto, apareceu ontem à noite.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-1.2839999198913574), FLOAT(1.303999900817871), FLOAT(1.4539999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.897998809814453), FLOAT(3.984999656677246), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5819997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(4.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', 'Peraí, você tá envolvido com aquele canalha?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvWait2', FLOAT(0.3999999761581421)])
    CallFunction("flag", [INT(34636)])
    JumpWhenFalse("Loc_55", LoadResult(0))
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', 'E-Então é por isso que você estava investigando todos', INT(10), 'aqueles 4SPGs antigos na capital...'])
    CallFunction("wait_prompt", [])

    Label("Loc_55")

    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'E você até usou o nome do Inspetor Daswani.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', 'Tudo com a ajuda de um informante muito talentoso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', 'Você não consegue ver os Vestígios. Só está sendo usado', INT(10), 'por eles.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.130000114440918), FLOAT(1.3999996185302734), FLOAT(1.8849997520446777), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.817996978759766), FLOAT(-25.094993591308594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.182999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("CHR_HEAD_YES", [INT(159), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(159), '<#E[33333332[autoE2]]#M_2#B_0>', 'Exatamente. Ele não é nem tão próximo deles quanto o Ixs.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E[3]#M_2#B_0>', 'Isso definitivamente muda o tom da conversa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', 'Este jovem, e os dois ali, não passam de', INT(10), 'peças para os Vestígios, descartadas após o uso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><KR>', 'Pode crer.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.29499995708465576), FLOAT(1.0079998970031738), FLOAT(-10.208999633789062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.657999038696289), FLOAT(-178.81500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.520999908447266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8198), '<#E_8#M_2#B_0>', 'D-Do que você está falando?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8197), '<#L_7#G[4]#M_2#B_0>', 'E-Está dizendo que sou apenas um inocente,', INT(10), 'envolvido na bagunça de outra pessoa?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_A#M_2#B_0><KR>', 'Uma ova. Você fez muita merda horrível por', INT(10), 'conta própria.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(1.5529999732971191), FLOAT(-5.640998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.582000732421875), FLOAT(133.5849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0409998893737793), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.902000427246094), FLOAT(144.42498779296875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(8199), INT(-13), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_0#B_0>', 'Heh... Tá bom, eu admito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E[1]#M_2#B_0>', 'Estou aqui em Anchorville a convite do velho Giacomo,', INT(10), 'desde a noite retrasada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(8199), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8199), '<#E_2#M_0#B_0>', 'E eu tive uma pequena participação no caos de ontem.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvArmed'])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(0.09299999475479126), FLOAT(1.1440000534057617), FLOAT(-1.4629998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.417999267578125), FLOAT(5.144998550415039), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.830999374389648), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiEnd'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvWait2End'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(159), FLOAT(-0.16599994897842407), FLOAT(1.7489995956420898), FLOAT(-5.511999130249023), FLOAT(0.5)])
    CallFunction("flag", [INT(34636)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><KR>', 'Ele tem uma arma de agulhas!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_57')

    Label("Loc_56")

    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#L_7#G[1]#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0><K>', 'I-Isso é—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#L_7#G[1]#M_2#B_0><KR>', 'É a mesma arma que aquela mulher da Almata usou em', INT(10), 'Oración.'])
    CallFunction("wait_prompt", [])

    Label("Loc_57")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.06499999761581421), FLOAT(1.566999912261963), FLOAT(-5.629999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.061996459960938), FLOAT(-146.77496337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9559998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(8199), '<#E_6#M_4#B_0>', 'Mas me chamar apenas de uma peça descartável é um', INT(10), 'pouco demais, não acha?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(8199), INT(70), INT(0), FLOAT(0.5)])
    CallFunction("chr_create_joint_controller", [INT(8199), 'RightArm'])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvGunCraft01', INT(-1), FLOAT(1.3999996185302734)])
    CallFunction("sound_play_se", [INT(41247), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(506), INT(8199), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(1.0), 'RightHand_Point', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(8199), INT(15), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(8199), 'RightArm', INT(60), INT(0), INT(0), INT(0), FLOAT(0.5), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [INT(8199), INT(34), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.07999998331069946), FLOAT(1.5409998893737793), FLOAT(-5.942998886108398), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(42.25799560546875), FLOAT(-155.17498779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1999998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1029999852180481), FLOAT(1.5639996528625488), FLOAT(-5.880998611450195), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(43.217987060546875), FLOAT(-151.53497314453125), FLOAT(-0.0), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.043999671936035), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(8198), '#E_8#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(0.052000001072883606), FLOAT(0.0), FLOAT(-13.555000305175781), FLOAT(21.919998168945312)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(0.30199992656707764), FLOAT(0.0), FLOAT(-12.843997955322266), FLOAT(330.4609375)])
    CallFunction("chr_look_chr", [INT(0), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(8199), FLOAT(0.5)])
    CallFunction("chr_set_animeclip_speed", [INT(8199), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("sound_play_se", [INT(41203), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41586), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(8199), FLOAT(0.0), FLOAT(-0.3999999761581421), FLOAT(0.1199999749660492), FLOAT(180.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), FLOAT(0.0), 'RightArm_Point', INT(3)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[3]#M_4#B_0>', 'Ahahaha!'])
    CallFunction("chr_wait_animeclip_frame", [INT(8199), add(INT(37), INT(15)), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(8199), FLOAT(0.0), FLOAT(-0.3999999761581421), FLOAT(0.1199999749660492), FLOAT(180.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), FLOAT(0.0), 'RightArm_Point', INT(3)])
    CallFunction("sound_play_se", [INT(41203), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41586), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(8199), add(INT(37), INT(29)), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(8199), FLOAT(0.0), FLOAT(-0.3999999761581421), FLOAT(0.1199999749660492), FLOAT(180.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), FLOAT(0.0), 'RightArm_Point', INT(3)])
    CallFunction("sound_play_se", [INT(41203), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41586), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.29600000381469727), FLOAT(0.935999870300293), FLOAT(0.4679999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.360999584197998), FLOAT(0.12599998712539673), FLOAT(-4.271999359130859), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.5669999122619629), FLOAT(0.4679999351501465), FLOAT(0.6899998188018799), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(8199), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.5)])
    CallFunction("chr_delete_joint_controller", [INT(8199), 'RightArm', FLOAT(0.0), INT(0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvGunBtlWait'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41202), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(0.011999998241662979), FLOAT(0.01499999687075615), FLOAT(-0.3819999694824219), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(0), FLOAT(-0.03299999237060547), FLOAT(0.0), FLOAT(4.203998565673828), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("sound_play_se", [INT(41112), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(2), FLOAT(-0.7179999351501465), FLOAT(0.0), FLOAT(5.897998809814453), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.009999997913837433)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(4), FLOAT(0.5360000133514404), FLOAT(0.0), FLOAT(6.356998443603516), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(3), FLOAT(1.303999900817871), FLOAT(0.0), FLOAT(4.920999526977539), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(5), FLOAT(2.6399993896484375), FLOAT(0.0), FLOAT(5.760000228881836), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(11), FLOAT(-1.625), FLOAT(0.0), FLOAT(4.833000183105469), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(159), FLOAT(1.7699999809265137), FLOAT(0.0), FLOAT(6.552999496459961), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.0299999937415123)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(6), FLOAT(-2.663999557495117), FLOAT(0.0), FLOAT(5.7779998779296875), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("wait", [FLOAT(0.009999997913837433)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBackStep'])
    CallFunction("chr_jump_to", [INT(10), FLOAT(-1.441999912261963), FLOAT(0.0), FLOAT(7.250999450683594), FLOAT(0.2999999523162842), FLOAT(19.79999542236328), INT(0), INT(64)])
    CallFunction("sound_play_se", [INT(41293), FLOAT(-6.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(1.5190000534057617), FLOAT(-5.689998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.8259992599487305), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0909996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.02799999713897705), FLOAT(1.1380000114440918), FLOAT(-5.670000076293945), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.345998764038086), FLOAT(-179.719970703125), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.319999694824219), INT(4), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(37.69999694824219), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(62991)])
    CallFunction("CHR_SHOW", [INT(62992)])
    CallFunction("CHR_SHOW", [INT(40501)])
    CallFunction("CHR_SHOW", [INT(40502)])
    CallFunction("CHR_SHOW", [INT(40503)])
    CallFunction("CHR_SHOW", [INT(40504)])
    CallFunction("CHR_SHOW", [INT(40505)])
    CallFunction("CHR_SHOW", [INT(40506)])
    CallFunction("CHR_SHOW", [INT(40507)])
    CallFunction("CHR_SHOW", [INT(40508)])
    CallFunction("CHR_SHOW", [INT(40509)])
    CallFunction("CHR_SHOW", [INT(40510)])
    CallFunction("sound_play_se", [INT(41281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3004), INT(503), INT(8199), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40503), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40504), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40505), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40506), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40507), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40508), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40509), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    Command("SetAnimation", [INT(40510), INT(2), 'AniEFactor', INT(-1), INT(1), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(42037), FLOAT(2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(62991), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(62992), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(8197), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(8198), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(8197), INT(40501), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8198), INT(40502), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40502), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_stop_se", [INT(42037), INT(1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.539999008178711), FLOAT(1.4709997177124023), FLOAT(-0.1369999647140503), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.5209999084472656), FLOAT(1.1389999389648438), FLOAT(7.668998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.769998550415039), FLOAT(2.0209999084472656), FLOAT(0.2869999408721924), INT(6), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42037), FLOAT(2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40504), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(10), INT(40507), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(40507), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(40510), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(40510), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40506), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40507), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40510), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_stop_se", [INT(42037), INT(1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.09999942779541)])
    CallFunction("camera_lookat", [FLOAT(6.011999130249023), FLOAT(1.2249999046325684), FLOAT(-0.1369999647140503), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.069999694824219), FLOAT(0.9849998950958252), FLOAT(9.083000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.202999114990234), FLOAT(1.8029999732971191), FLOAT(0.19499999284744263), INT(6), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42037), FLOAT(2.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40503), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(40509), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(40505), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(40505), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(40505), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(40505), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40505), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40508), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40509), INT(0), 'QSV321_11_00_MONS_APPEAR'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("sound_stop_se", [INT(42037), INT(1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.09999942779541)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.9689998626708984), FLOAT(1.1959996223449707), FLOAT(6.886999130249023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.7059998512268066), FLOAT(-6.239999771118164), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(162)])
    Command("SetAnimation", [INT(162), INT(3), 'PlayDefaultEffect'])
    CallFunction("chr_look_reset", [INT(8197), INT(0)])
    CallFunction("chr_look_reset", [INT(8198), INT(0)])
    CallFunction("chr_face", [INT(8197), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(8198), '#L_7#G[4]#M_2#B_0#S_1'])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEv30050', INT(0)])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(-0.7089998722076416), FLOAT(0.0), FLOAT(-15.088996887207031), FLOAT(334.7799072265625)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(0.35199999809265137), FLOAT(0.0), FLOAT(-15.0469970703125), FLOAT(48.63800048828125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.663999557495117), FLOAT(0.0), FLOAT(5.7779998779296875), FLOAT(232.8280029296875)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvArmed'])
    CallFunction("chr_look_chr", [INT(2), INT(40506), FLOAT(0.5)])
    CallFunction("EMO_BIKHATE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[3]#M_2#B_0>', 'Oito demônios polvo e quatro demônios morcego,', INT(10), 'atacando!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(10), INT(40501), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', 'São aqueles do laboratório subterrâneo, mais alguns', INT(10), 'do Garten?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0><KR>', 'Contaminação do Fator-E confirmada—incluindo no', INT(10), 'próprio Fabio Rosso!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.17899996042251587), FLOAT(0.994999885559082), FLOAT(-15.479999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(36.13398742675781), FLOAT(-167.27996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.625999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(8198), INT(0), 'QSV321_11_00_GRANT_GUN'])
    Command("Cmd_text_06", [INT(8198), '<#L_7#G[4]#M_6#B_0>', 'N-Não chegue perto!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8197), '<#L[3]#G[4]#M_6#B_0>', 'IIH! Por que isso está acontecendo comigo?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[3]#M_2#B_0><K>', 'XEROS, FIO!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.5699999332427979), FLOAT(1.000999927520752), FLOAT(-14.354000091552734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.385997772216797), FLOAT(132.0799560546875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.503999710083008), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8059999942779541), FLOAT(0.6679999828338623), FLOAT(-14.314998626708984), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.105998992919922), FLOAT(134.3599853515625), FLOAT(-0.0), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.615999221801758), FLOAT(1.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(5.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-7.468999862670898), FLOAT(0.013999998569488525), FLOAT(-2.908999443054199), FLOAT(26.969993591308594)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(7.166999816894531), FLOAT(0.06199999153614044), FLOAT(-3.62399959564209), FLOAT(347.9110107421875)])
    CallFunction("chr_set_pos", [INT(40503), FLOAT(5.07499885559082), FLOAT(0.0), FLOAT(-0.8929998874664307), FLOAT(342.472900390625)])
    CallFunction("chr_set_pos", [INT(40504), FLOAT(-4.8489990234375), FLOAT(-0.0), FLOAT(-0.7129998207092285), FLOAT(34.9010009765625)])
    CallFunction("chr_set_pos", [INT(40505), FLOAT(7.5839996337890625), FLOAT(0.013999998569488525), FLOAT(3.0260000228881836), FLOAT(297.5859375)])
    CallFunction("chr_set_pos", [INT(40506), FLOAT(-8.13699722290039), FLOAT(0.013999998569488525), FLOAT(1.8949999809265137), FLOAT(69.58798217773438)])
    CallFunction("chr_set_pos", [INT(40507), FLOAT(-7.58599853515625), FLOAT(0.013999998569488525), FLOAT(5.762998580932617), FLOAT(51.64898681640625)])
    CallFunction("chr_set_pos", [INT(40508), FLOAT(6.229000091552734), FLOAT(0.0), FLOAT(6.680999755859375), FLOAT(264.1109619140625)])
    CallFunction("chr_set_pos", [INT(40509), FLOAT(3.988999366760254), FLOAT(0.0), FLOAT(1.988999843597412), FLOAT(315.2379150390625)])
    CallFunction("chr_set_pos", [INT(40510), FLOAT(-4.123998641967773), FLOAT(0.0), FLOAT(2.5809993743896484), FLOAT(39.735992431640625)])
    CallFunction("chr_set_pos", [INT(8199), FLOAT(-0.013999998569488525), FLOAT(0.0), FLOAT(-7.380998611450195), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(-2.920999526977539), FLOAT(0.0), FLOAT(-8.841999053955078), FLOAT(23.149993896484375)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(3.2789993286132812), FLOAT(0.0), FLOAT(-8.600997924804688), FLOAT(333.5579833984375)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.03299999237060547), FLOAT(-0.0), FLOAT(-2.1919994354248047), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.2599992752075195), FLOAT(0.0), FLOAT(6.072999954223633), FLOAT(211.46697998046875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.6879997253417969), FLOAT(0.0), FLOAT(3.8859996795654297), FLOAT(145.85797119140625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(1.4579997062683105), FLOAT(-0.0), FLOAT(6.119998931884766), FLOAT(137.2039794921875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(3.3319997787475586), FLOAT(0.0), FLOAT(5.354000091552734), FLOAT(121.68899536132812)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-3.8969993591308594), FLOAT(0.0), FLOAT(5.572999954223633), FLOAT(231.41595458984375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-3.798999786376953), FLOAT(0.0), FLOAT(7.453998565673828), FLOAT(248.03997802734375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.6619997024536133), FLOAT(0.0), FLOAT(3.97499942779541), FLOAT(232.79498291015625)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(2.785999298095703), FLOAT(0.0), FLOAT(7.439998626708984), FLOAT(114.76797485351562)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(2.785999298095703), FLOAT(0.0), FLOAT(7.439998626708984), FLOAT(114.30697631835938)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(159), FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(64)])
    CallFunction("CHR_SHOW", [INT(65)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_stealth", [INT(64), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(65), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("terminate", [INT(8198), INT(0)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEv30050'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(65), INT(2), 'AniEvBtlWait', FLOAT(0.7999999523162842)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(65), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(1067), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(9996), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3006), INT(505), FLOAT(-0.2979999780654907), FLOAT(0.8609998226165771), FLOAT(-14.801998138427734), INT(0), INT(0), INT(0), FLOAT(2.09999942779541), FLOAT(2.09999942779541), FLOAT(2.09999942779541), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(65), '<#E_0#M_0#B_0>', INT(11), INT(44900), 'AU!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(64), '<#E_0#M_0#B_0>', INT(11), INT(44906), 'Garantiremos a segurança deles!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.03299999237060547), FLOAT(0.0), FLOAT(1.2100000381469727), FLOAT(180.0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.03299999237060547), FLOAT(-0.0), FLOAT(-2.1919994354248047), multiply(FLOAT(4.0), FLOAT(1.0999999046325684)), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.8969998359680176), FLOAT(0.6639997959136963), FLOAT(-2.231999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.6970000267028809), FLOAT(1.2230000495910645), FLOAT(-9.160999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.16699999570846558), FLOAT(1.1529998779296875), FLOAT(-2.101999282836914), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(42009), FLOAT(-6.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_move", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#L_0#G[3]#M_2#B_0>', 'Vocês dois, deem cobertura. Os outros, preparar', INT(10), 'para atacar!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0><KR>', 'Entendido!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_2#M_2#B_0><K>', 'Eu vou dar uma mãozinha!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_0#G[3]#M_0#B_0><K>', 'Heh. Hora de nós, os veteranos, acabarmos com isso!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.015999995172023773), FLOAT(1.549999713897705), FLOAT(-7.314998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.02599334716797), FLOAT(150.0799560546875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0249996185302734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.011999998241662979), FLOAT(1.559999942779541), FLOAT(-7.295000076293945), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.545997619628906), FLOAT(146.32000732421875), FLOAT(3.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8139998912811279), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-13.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3008), INT(-2), INT(8199), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(2.0), INT(0)])
    CallFunction("chr_look_dir", [INT(8199), INT(-10), INT(0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8199), '<#E[3]#M_0#B_0>', INT(11), INT(41949), '<C2>Heh heh heh... Muito bem, então. Vamos decidir', INT(10), 'qual de nós é o verdadeiro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(8199), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.0029999995604157448), FLOAT(1.5679998397827148), FLOAT(-7.326999664306641), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.854000091552734), FLOAT(-179.75994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6389999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(1.5629997253417969), FLOAT(-7.326000213623047), INT(5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6539998054504395), FLOAT(-179.63995361328125), FLOAT(-0.0), INT(5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.00600004196167), INT(5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(5), INT(2), INT(-1)])
    CallFunction("sound_play_se", [INT(41113), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(-2), INT(8199), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Left_eye', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(-2), INT(8199), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), 'Right_eye', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[3]#M_4#B_0#S_1>', INT(11), INT(41950), '<C2><S4>Vamos colocar o direito de nos chamarmos de spriggans', INT(10), 'em jogo, VAN ARKRIDE!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.03700000047683716), FLOAT(1.13100004196167), FLOAT(-7.292999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.934000015258789), FLOAT(175.91998291015625), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.769998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.220998764038086), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.699996948242188), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(5.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWaitAction'])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0><KR>', 'Por mim fechou! Vou te ensinar o que significa ser', INT(10), 'um spriggan, garoto!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(42009), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x206c5
    set_current_function("QSV321_11_00_END")
    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetMainParty', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSV321_11_00', UNDEF(0x0), 'btl_QSV321_11_00', UNDEF(0x0)],
    )

#Instructions QSV321_11_00_END

    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "SetMainParty", [])
    CallFunction("party_insert", [INT(0), INT(0), INT(0), INT(0)])
    CallFunction("game_open_party_select_menu", [])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSV321_11_00', 'btl_QSV321_11_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20761
    set_current_function("QSV321_11_01_MONS_DEAD")
    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(7), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41225), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(12), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions QSV321_11_01_MONS_DEAD

    CallFunction("chr_set_rim_power", [INT(65534), INT(2), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(65534), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(65534), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.3999999761581421), INT(0), INT(0)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("chr_set_specular", [INT(65534), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(10)])
    CallFunction("chr_set_animeclip_speed", [INT(65534), FLOAT(0.5), INT(0)])
    CallFunction("wait_f", [INT(1)])
    CallFunction("chr_set_rim_power", [INT(65534), INT(7), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(65534), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(65534), FLOAT(0.0), FLOAT(0.5), INT(3)])
    CallFunction("sound_play_se", [INT(41225), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(12), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(INT(3), INT(256))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20a23
    set_current_function("QSV321_11_01")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7633), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.490999221801758), UNDEF(0x0), FLOAT(1.5879998207092285), UNDEF(0x0), FLOAT(0.13999998569488525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.882999420166016), UNDEF(0x0), FLOAT(107.06399536132812), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_7_31', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), '', UNDEF(0x0), 'mon0315_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0234', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv03535Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(3), UNDEF(0x0), 'PlayDefaultEffect', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E[7]#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-5.466999053955078), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.2170000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.611000061035156), UNDEF(0x0), FLOAT(211.46697998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7339999675750732), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.805999755859375), UNDEF(0x0), FLOAT(145.85797119140625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.5909996032714844), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.849998474121094), UNDEF(0x0), FLOAT(137.2039794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.9759998321533203), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.8489999771118164), UNDEF(0x0), FLOAT(121.68899536132812), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-3.6059999465942383), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.220998764038086), UNDEF(0x0), FLOAT(231.41595458984375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-4.703998565673828), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5019989013671875), UNDEF(0x0), FLOAT(248.03997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.184999942779541), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.7849998474121094), UNDEF(0x0), FLOAT(232.79498291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(3.788999557495117), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.18699836730957), UNDEF(0x0), FLOAT(114.76797485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(3.788999557495117), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.18699836730957), UNDEF(0x0), FLOAT(114.30697631835938), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(0.3059999942779541), UNDEF(0x0), FLOAT(0.7799999713897705), UNDEF(0x0), FLOAT(-14.187999725341797), UNDEF(0x0), FLOAT(46.85899353027344), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-1.441999912261963), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.182998657226562), UNDEF(0x0), FLOAT(329.8009033203125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(-0.7089998722076416), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.088996887207031), UNDEF(0x0), FLOAT(334.7799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(0.35199999809265137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-15.0469970703125), UNDEF(0x0), FLOAT(48.63800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-0.013999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.380998611450195), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(7.425998687744141), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(1.74399995803833), UNDEF(0x0), FLOAT(307.656005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40502), UNDEF(0x0), FLOAT(6.9329986572265625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.428999900817871), UNDEF(0x0), FLOAT(315.3428955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-4.295000076293945), UNDEF(0x0), FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(-7.406000137329102), UNDEF(0x0), FLOAT(212.3389892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(-146.95599365234375), UNDEF(0x0), FLOAT(-11.182998657226562), UNDEF(0x0), FLOAT(82.80999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.861000061035156), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(47100), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_01_MONS_DEAD', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40502), UNDEF(0x0), INT(0), UNDEF(0x0), 'QSV321_11_01_MONS_DEAD', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.7049999237060547), UNDEF(0x0), FLOAT(-15.111000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.396995544433594), UNDEF(0x0), FLOAT(-169.69598388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2279996871948242), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8198), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<W500>Urgh...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<W500>Am...Am I still alive?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41051), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(10507), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41385), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.971999168395996), UNDEF(0x0), FLOAT(0.03099999576807022), UNDEF(0x0), FLOAT(-7.425998687744141), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.552000045776367), UNDEF(0x0), FLOAT(0.1419999599456787), UNDEF(0x0), FLOAT(-6.953998565673828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.9039993286132812), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(-7.045000076293945), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-3.6549997329711914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.913000106811523), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(40330), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5219), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.034999996423721313), UNDEF(0x0), FLOAT(1.1419997215270996), UNDEF(0x0), FLOAT(-7.0579986572265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.44300079345703), UNDEF(0x0), FLOAT(123.06399536132812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9509999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.240999221801758), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.18699997663497925), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7099997997283936), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-1.6180000305175781), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.566999912261963), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.4249999523162842), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.9519996643066406), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.5749998092651367), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-3.630000114440918), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.20399999618530273), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-4.727998733520508), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.0779995918273926), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.2089996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.6389999389648438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(3.7649993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.7619996070861816), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(3.7649993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.7619996070861816), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[I]#M_2#B_0>', UNDEF(0x0), 'Damn it! Damn it all!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_C#M_2#B_0>', UNDEF(0x0), "Guess I can't compete with the real thing after all...", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), "*sigh* Can you stop with this whole 'real thing' talk?", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.20099997520446777), UNDEF(0x0), FLOAT(1.3249998092651367), UNDEF(0x0), FLOAT(-5.590000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.279998779296875), UNDEF(0x0), FLOAT(17.216995239257812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5149993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11599999666213989), UNDEF(0x0), FLOAT(1.3279995918273926), UNDEF(0x0), FLOAT(-5.563999176025391), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "You should know, I didn't start this whole spriggan", UNDEF(0x0), INT(10), UNDEF(0x0), 'business with some grand vision in mind.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.022999994456768036), UNDEF(0x0), FLOAT(1.5639996528625488), UNDEF(0x0), FLOAT(-5.543998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.863998413085938), UNDEF(0x0), FLOAT(45.28599548339844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8980000019073486), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.983997344970703), UNDEF(0x0), FLOAT(36.485992431640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'It was simply a way for me to find my place as', UNDEF(0x0), INT(10), UNDEF(0x0), "someone who didn't belong to decent society or the", UNDEF(0x0), INT(10), UNDEF(0x0), 'underworld.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Whether it was as a detective, a bounty hunter, a', UNDEF(0x0), INT(10), UNDEF(0x0), 'negotiator, whatever—', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'I worked my ass off where nobody could see just to', UNDEF(0x0), INT(10), UNDEF(0x0), 'prove to myself that my existence had worth.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Honestly, you could say this whole thing came from a', UNDEF(0x0), INT(10), UNDEF(0x0), 'real dark place.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_E#M_2#B_0><K>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.24299997091293335), UNDEF(0x0), FLOAT(1.3869996070861816), UNDEF(0x0), FLOAT(-1.0279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(-51.46299743652344), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.226999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "Heh. So that's how it is.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[1]#M_A#B_0><K>', UNDEF(0x0), 'Still, your way of doing things has touched so many', UNDEF(0x0), INT(10), UNDEF(0x0), 'people, Van.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8189992904663086), UNDEF(0x0), FLOAT(1.3829998970031738), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.279998779296875), UNDEF(0x0), FLOAT(-27.26300048828125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5079998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Yes. Many of us were saved by your inviting warmth.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), "If anything, you could say he's nothing more than", UNDEF(0x0), INT(10), UNDEF(0x0), 'a flirt.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(1.1659998893737793), UNDEF(0x0), FLOAT(-7.138999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.31999969482422), UNDEF(0x0), FLOAT(156.2969970703125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1770000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), "Psh. You're just tryin' to demean yourself to get me to", UNDEF(0x0), INT(10), UNDEF(0x0), 'quit, is that it?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0><KR>', UNDEF(0x0), "What? No. I'm sayin' I'm me and you're you.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0><KR>', UNDEF(0x0), "And honestly, it's flatterin' havin' people followin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'after me.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(1.566999912261963), UNDEF(0x0), FLOAT(-5.51099967956543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.319999694824219), UNDEF(0x0), FLOAT(27.777000427246094), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8819999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0319995880126953), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Not you in particular, but knowin' there's someone", UNDEF(0x0), INT(10), UNDEF(0x0), 'who saw the way I live and was able to use that to', UNDEF(0x0), INT(10), UNDEF(0x0), 'find a path is pretty special.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B[7]><KR>', UNDEF(0x0), "Even if my influence probably ain't worth more than", UNDEF(0x0), INT(10), UNDEF(0x0), '1% of their growth.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_0#B_0><KR>', UNDEF(0x0), "I'm glad I started this business.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0><KR>', UNDEF(0x0), "Even if there've been some tough times, seein' my", UNDEF(0x0), INT(10), UNDEF(0x0), "way of doin' things pan out for the better is real", UNDEF(0x0), INT(10), UNDEF(0x0), "satisfyin'.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.08899998664855957), UNDEF(0x0), FLOAT(1.060999870300293), UNDEF(0x0), FLOAT(-7.170999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.959999084472656), UNDEF(0x0), FLOAT(170.0169677734375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.427999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0429999977350235), UNDEF(0x0), FLOAT(1.060999870300293), UNDEF(0x0), FLOAT(-7.178998947143555), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.9519996643066406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.5749998092651367), UNDEF(0x0), FLOAT(202.86798095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(3.7649993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.7619996070861816), UNDEF(0x0), FLOAT(204.02398681640625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0><KR>', UNDEF(0x0), "What can I say? I'm easily pleased.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#L_0#G[2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), 'You...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2950000762939453), UNDEF(0x0), FLOAT(1.4219999313354492), UNDEF(0x0), FLOAT(0.372999906539917), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.039997100830078), UNDEF(0x0), FLOAT(28.2969970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.298999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '...Heh.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), 'Is he talking about that girl, Agnès? The one we just', UNDEF(0x0), INT(10), UNDEF(0x0), 'missed?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2139997482299805), UNDEF(0x0), FLOAT(1.4589996337890625), UNDEF(0x0), FLOAT(-1.6609997749328613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.319999694824219), UNDEF(0x0), FLOAT(-45.30299377441406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9759998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), 'It certainly sounds like it.', UNDEF(0x0), INT(10), UNDEF(0x0), "(I don't know if I can compete with that...)", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.057999998331069946), UNDEF(0x0), FLOAT(1.1380000114440918), UNDEF(0x0), FLOAT(-7.101999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.55999755859375), UNDEF(0x0), FLOAT(-146.14300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2170000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), "Tch. Now that I've been duped by ol' Giacomo, I", UNDEF(0x0), INT(10), UNDEF(0x0), 'guess this is the end of the line for me.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.13999998569488525), UNDEF(0x0), FLOAT(1.0980000495910645), UNDEF(0x0), FLOAT(-7.1959991455078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.319999694824219), UNDEF(0x0), FLOAT(-170.02294921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5229997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Sorry, but you probably already know I've got no clue", UNDEF(0x0), INT(10), UNDEF(0x0), 'where those guys were headed.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), 'All contact was only one way. Still, they probably', UNDEF(0x0), INT(10), UNDEF(0x0), "haven't left yet.", UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0><K>', UNDEF(0x0), "Oh, don't worry about any of that. This was my", UNDEF(0x0), INT(10), UNDEF(0x0), '4SPG in the first place, after all.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0><K>', UNDEF(0x0), "And I ain't gonna stop you from callin' yourself a", UNDEF(0x0), INT(10), UNDEF(0x0), 'spriggan, so do what you want.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), 'Huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.028999999165534973), UNDEF(0x0), FLOAT(1.565999984741211), UNDEF(0x0), FLOAT(-5.553998947143555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.920000076293945), UNDEF(0x0), FLOAT(-76.1829833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8059999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Just keep a hold of yourself, and try not to cause any', UNDEF(0x0), INT(10), UNDEF(0x0), 'trouble for us.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "That's my only condition for letting you use the", UNDEF(0x0), INT(10), UNDEF(0x0), 'spriggan name.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0><KR>', UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06099998950958252), UNDEF(0x0), FLOAT(1.4600000381469727), UNDEF(0x0), FLOAT(-5.534999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.319999694824219), UNDEF(0x0), FLOAT(-8.382999420166016), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3779993057250977), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1919994354248047), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_4#G[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), 'That said, we still got a score to settle for this case.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Smile!', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.5679998397827148), UNDEF(0x0), FLOAT(-5.543998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.439998626708984), UNDEF(0x0), FLOAT(0.7369999885559082), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2909998893737793), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.699996948242188), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8199), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0#S_1><KR>', UNDEF(0x0), 'W-Wait!', UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41546), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_11_01

    CallFunction("EVENT_BEGIN", [INT(7633)])
    CallFunction("camera_lookat", [FLOAT(6.490999221801758), FLOAT(1.5879998207092285), FLOAT(0.13999998569488525), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.882999420166016), FLOAT(107.06399536132812), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_7_31'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(162), '', '', INT(0)])
    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(65), '', '', INT(0)])
    CallFunction("chr_create", [INT(8198), '', '', INT(0)])
    CallFunction("chr_create", [INT(8197), '', '', INT(0)])
    CallFunction("chr_create", [INT(8199), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40502), '', 'mon0315_c10', INT(0)])
    CallFunction("chr_create", [INT(40801), 'equ0234', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(65), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(162), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8198), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8197), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8199), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40502), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("chr_face", [INT(8198), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(8197), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvSquatLoop'])
    Command("SetAnimation", [INT(8197), INT(2), 'AniEv03535Loop', INT(0)])
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(2), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(3), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(6), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(4), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(10), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(5), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(11), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(162), INT(3), 'PlayDefaultEffect', INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8199), '#E[7]#M[F]#B_0'])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(40502), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40502), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_flag", [INT(64), INT(8)])
    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvGunBtlWeak', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.03299999237060547), FLOAT(0.0), FLOAT(-5.466999053955078), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.2170000076293945), FLOAT(0.0), FLOAT(4.611000061035156), FLOAT(211.46697998046875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.7339999675750732), FLOAT(0.0), FLOAT(2.805999755859375), FLOAT(145.85797119140625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(1.5909996032714844), FLOAT(0.0), FLOAT(4.849998474121094), FLOAT(137.2039794921875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(2.9759998321533203), FLOAT(0.0), FLOAT(3.8489999771118164), FLOAT(121.68899536132812)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-3.6059999465942383), FLOAT(0.0), FLOAT(4.220998764038086), FLOAT(231.41595458984375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-4.703998565673828), FLOAT(0.0), FLOAT(5.5019989013671875), FLOAT(248.03997802734375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.184999942779541), FLOAT(0.0), FLOAT(2.7849998474121094), FLOAT(232.79498291015625)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(3.788999557495117), FLOAT(0.0), FLOAT(6.18699836730957), FLOAT(114.76797485351562)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(3.788999557495117), FLOAT(-0.0), FLOAT(6.18699836730957), FLOAT(114.30697631835938)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(0.3059999942779541), FLOAT(0.7799999713897705), FLOAT(-14.187999725341797), FLOAT(46.85899353027344)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-1.441999912261963), FLOAT(0.0), FLOAT(-14.182998657226562), FLOAT(329.8009033203125)])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(-0.7089998722076416), FLOAT(0.0), FLOAT(-15.088996887207031), FLOAT(334.7799072265625)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(0.35199999809265137), FLOAT(0.0), FLOAT(-15.0469970703125), FLOAT(48.63800048828125)])
    CallFunction("chr_set_pos", [INT(8199), FLOAT(-0.013999998569488525), FLOAT(0.0), FLOAT(-7.380998611450195), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(7.425998687744141), FLOAT(0.013999998569488525), FLOAT(1.74399995803833), FLOAT(307.656005859375)])
    CallFunction("chr_set_pos", [INT(40502), FLOAT(6.9329986572265625), FLOAT(0.0), FLOAT(-2.428999900817871), FLOAT(315.3428955078125)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(-4.295000076293945), FLOAT(0.023999996483325958), FLOAT(-7.406000137329102), FLOAT(212.3389892578125)])
    CallFunction("chr_set_rot", [INT(40801), FLOAT(-146.95599365234375), FLOAT(-11.182998657226562), FLOAT(82.80999755859375)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(8199), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(7.861000061035156), INT(5), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(47100)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'QSV321_11_01_MONS_DEAD'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40502), INT(0), 'QSV321_11_01_MONS_DEAD'])
    CallFunction("wait", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.19999998807907104), FLOAT(0.7049999237060547), FLOAT(-15.111000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.396995544433594), FLOAT(-169.69598388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2279996871948242), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(8198), INT(15), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(8198), '<#E_8#M_2#B_0>', '<W500>Urgh...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8197), '<#E_8#M_2#B_0>', '<W500>Ainda... Ainda estou vivo?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8499999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(41051), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(10507), FLOAT(8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41385), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.971999168395996), FLOAT(0.03099999576807022), FLOAT(-7.425998687744141), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-5.552000045776367), FLOAT(0.1419999599456787), FLOAT(-6.953998565673828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.9039993286132812), FLOAT(0.2999999523162842), FLOAT(-7.045000076293945), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(8198), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8197), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(65), INT(8199), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(65), FLOAT(-3.6549997329711914), FLOAT(0.0), FLOAT(-7.913000106811523), multiply(FLOAT(4.0), FLOAT(1.299999713897705)), INT(2), INT(0)])
    CallFunction("chr_set_move_easing", [INT(65), INT(0), INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(65), FLOAT(0.34999990463256836), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40330), FLOAT(6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("SOUND_PLAY_BGM", [INT(5219), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.034999996423721313), FLOAT(1.1419997215270996), FLOAT(-7.0579986572265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.44300079345703), FLOAT(123.06399536132812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9509999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.240999221801758), FLOAT(-0.0), FLOAT(0.18699997663497925), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.7099997997283936), FLOAT(-0.0), FLOAT(-1.6180000305175781), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(1.566999912261963), FLOAT(0.0), FLOAT(0.4249999523162842), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(2.9519996643066406), FLOAT(0.0), FLOAT(-0.5749998092651367), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-3.630000114440918), FLOAT(-0.0), FLOAT(-0.20399999618530273), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-4.727998733520508), FLOAT(-0.0), FLOAT(1.0779995918273926), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.2089996337890625), FLOAT(0.0), FLOAT(-1.6389999389648438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(3.7649993896484375), FLOAT(-0.0), FLOAT(1.7619996070861816), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(3.7649993896484375), FLOAT(0.0), FLOAT(1.7619996070861816), FLOAT(180.0)])
    CallFunction("chr_look_chr", [INT(2), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(8199), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(8199), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8199), '<#E[I]#M_2#B_0>', 'Droga! Que droga!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_C#M_2#B_0>', 'Acho que não consigo competir com o original, afinal...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0><KR>', "*suspiro* Pode parar com esse papo de 'original'?"])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(8199), '#E_E#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(0.20099997520446777), FLOAT(1.3249998092651367), FLOAT(-5.590000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.279998779296875), FLOAT(17.216995239257812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5149993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.11599999666213989), FLOAT(1.3279995918273926), FLOAT(-5.563999176025391), INT(12), INT(2), INT(-1)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(162), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Você deve saber, eu não comecei esse negócio de', INT(10), 'spriggan com nenhuma grande visão em mente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.022999994456768036), FLOAT(1.5639996528625488), FLOAT(-5.543998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.863998413085938), FLOAT(45.28599548339844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8980000019073486), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.983997344970703), FLOAT(36.485992431640625), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'Foi só um jeito de encontrar meu lugar, já que eu', INT(10), 'não pertencia à sociedade decente nem ao', INT(10), 'submundo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Seja como detetive, caçador de recompensas,', INT(10), 'negociador, o que for—'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Eu ralei pra caramba onde ninguém via, só pra', INT(10), 'provar pra mim mesmo que minha existência valia algo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', 'Sinceramente, dá pra dizer que isso tudo veio de um', INT(10), 'lugar bem sombrio.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(8199), '<#E_E#M_2#B_0><K>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.24299997091293335), FLOAT(1.3869996070861816), FLOAT(-1.0279998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.0), FLOAT(-51.46299743652344), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.226999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_0#B_0>', 'Van...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(3), '<#E[1]#M_0#B_0>', 'Heh. Então é assim.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E[1]#M_A#B_0><K>', 'Ainda assim, seu jeito de fazer as coisas tocou', INT(10), 'muitas pessoas, Van.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.8189992904663086), FLOAT(1.3829998970031738), FLOAT(-0.03899998962879181), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.279998779296875), FLOAT(-27.26300048828125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5079998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvRyoteMae'])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', 'Sim. Muitos de nós fomos salvos pelo seu calor acolhedor.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_A#B_0>', 'No mínimo, daria pra dizer que ele não passa de', INT(10), 'um conquistador.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(1.1659998893737793), FLOAT(-7.138999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.31999969482422), FLOAT(156.2969970703125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1770000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_A#B_0'])
    CallFunction("chr_look_reset", [INT(8199), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(8199), '<#E[9]#M_A#B_0>', 'Pff. Você só tá tentando se rebaixar pra fazer eu', INT(10), 'desistir, é isso?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0><KR>', 'O quê? Não. Tô dizendo que eu sou eu e você é você.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0><KR>', 'E, na real, fico lisonjeado de ter gente seguindo', INT(10), 'meus passos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(8199), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.5)])
    CallFunction("EMO_BIKHATE", [INT(8199), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.0029999995604157448), FLOAT(1.566999912261963), FLOAT(-5.51099967956543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.319999694824219), FLOAT(27.777000427246094), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8819999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0319995880126953), INT(15), INT(2), INT(-1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Não você em particular, mas saber que tem alguém', INT(10), 'que viu como eu vivo e conseguiu usar isso pra', INT(10), 'encontrar um caminho é bem especial.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0999999046325684), INT(30)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B[7]><KR>', 'Mesmo que minha influência provavelmente não valha', INT(10), 'mais que 1% do crescimento deles.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_0#B_0><KR>', 'Fico feliz de ter começado esse negócio.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0><KR>', 'Mesmo com uns tempos difíceis, ver meu jeito', INT(10), 'de fazer as coisas dar certo é bem', INT(10), 'satisfatório.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.08899998664855957), FLOAT(1.060999870300293), FLOAT(-7.170999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.959999084472656), FLOAT(170.0169677734375), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.427999496459961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0429999977350235), FLOAT(1.060999870300293), FLOAT(-7.178998947143555), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(2.9519996643066406), FLOAT(-0.0), FLOAT(-0.5749998092651367), FLOAT(202.86798095703125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(3.7649993896484375), FLOAT(0.0), FLOAT(1.7619996070861816), FLOAT(204.02398681640625)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0><KR>', 'O que posso dizer? Sou fácil de agradar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(159), '#L_0#G[2]#M_0#B_0'])
    Command("Cmd_text_06", [INT(8199), '<#L_0#G[2]#M_2#B_0>', 'Você...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.2950000762939453), FLOAT(1.4219999313354492), FLOAT(0.372999906539917), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.039997100830078), FLOAT(28.2969970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.298999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_0#B_0>', '...Heh.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#L_0#G[2]#M_0#B_0>', 'Ele está falando daquela garota, a Agnès? A que acabamos', INT(10), 'de perder?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.2139997482299805), FLOAT(1.4589996337890625), FLOAT(-1.6609997749328613), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.319999694824219), FLOAT(-45.30299377441406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9759998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_A#B_0>', 'Com certeza parece.', INT(10), '(Não sei se consigo competir com isso...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.057999998331069946), FLOAT(1.1380000114440918), FLOAT(-7.101999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.55999755859375), FLOAT(-146.14300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2170000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(8199), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(8199), '<#E[9]#M_A#B_0>', 'Tsc. Agora que fui enganado pelo velho Giacomo,', INT(10), 'acho que é o fim da linha pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8199), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.13999998569488525), FLOAT(1.0980000495910645), FLOAT(-7.1959991455078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.319999694824219), FLOAT(-170.02294921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5229997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(8199), '<#E_8#M_2#B_0>', 'Foi mal, mas você provavelmente já sabe que não faço', INT(10), 'ideia de pra onde aqueles caras foram.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#E_0#M_2#B_0>', 'Todo contato era de mão única. Ainda assim, eles provavelmente', INT(10), 'ainda não partiram.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiEnd'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0><K>', 'Ah, não esquenta com nada disso. Esse era meu', INT(10), '4SPG desde o começo, afinal de contas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0><K>', 'E não vou te impedir de se chamar de', INT(10), 'spriggan, então faz o que você quiser.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(8199), '<#L_0#G[2]#M_2#B_0>', 'Hã?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.028999999165534973), FLOAT(1.565999984741211), FLOAT(-5.553998947143555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.920000076293945), FLOAT(-76.1829833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8059999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', 'Só se controla e tenta não causar nenhum', INT(10), 'problema pra gente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', 'Essa é minha única condição pra te deixar usar o', INT(10), 'nome spriggan.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[2]#M_2#B_0><KR>', 'Ah...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.06099998950958252), FLOAT(1.4600000381469727), FLOAT(-5.534999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.319999694824219), FLOAT(-8.382999420166016), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3779993057250977), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1919994354248047), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(0), '#L_4#G[1]#M_0#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvYaruki'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(0), '<#E[5]#M_4#B_0>', 'Dito isso, ainda temos contas a acertar nesse caso.', INT(10), 'Sorria!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.023999996483325958), FLOAT(1.5679998397827148), FLOAT(-5.543998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.439998626708984), FLOAT(0.7369999885559082), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2909998893737793), INT(5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(13.699996948242188), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(8199), '<#L_7#G[4]#M_2#B_0#S_1><KR>', 'E-Ei, espera!'])
    CallFunction("wait", [INT(2)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41546), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(4)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23de1
    set_current_function("QSV321_11_01_END")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_11_01_END

    CallFunction("SHOW_EYECATCH", [INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23e47
    set_current_function("QSV321_11_02")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(7634), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6039998531341553), UNDEF(0x0), FLOAT(0.8320000171661377), UNDEF(0x0), FLOAT(-7.618000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6469998359680176), UNDEF(0x0), FLOAT(-28.719993591308594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.629999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0660', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0661', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0660_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0710', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0710_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_2#M[#70sX232X22X23222X232X232222#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), '#E_2#M[#70sX22232X2X232X2322X23222#0x]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-3.99899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.679999351501465), UNDEF(0x0), FLOAT(150.81597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-7.493000030517578), UNDEF(0x0), FLOAT(0.013999998569488525), UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), FLOAT(148.66900634765625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-3.130000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.14499998092651367), UNDEF(0x0), FLOAT(155.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-4.89900016784668), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.42799997329711914), UNDEF(0x0), FLOAT(148.9239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-4.285999298095703), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.9059998989105225), UNDEF(0x0), FLOAT(147.2099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-6.083000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-1.4989995956420898), UNDEF(0x0), FLOAT(143.428955078125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-6.179998397827148), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.24699997901916504), UNDEF(0x0), FLOAT(139.75396728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-3.045999526977539), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.3249998092651367), UNDEF(0x0), FLOAT(149.947998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-9.784000396728516), UNDEF(0x0), FLOAT(0.06299999356269836), UNDEF(0x0), FLOAT(1.750999927520752), UNDEF(0x0), FLOAT(90.06399536132812), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), FLOAT(-2.5939998626708984), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.083999633789062), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8198), UNDEF(0x0), FLOAT(1.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.803997039794922), UNDEF(0x0), FLOAT(339.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(8199), UNDEF(0x0), FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.859996795654297), UNDEF(0x0), FLOAT(359.3809814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), FLOAT(-1.815000057220459), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.592998504638672), UNDEF(0x0), FLOAT(228.66400146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-0.7229998111724854), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.76199722290039), UNDEF(0x0), FLOAT(62.83099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(2.001999855041504), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.618999481201172), UNDEF(0x0), FLOAT(200.29296875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(1.174999713897705), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.361000061035156), UNDEF(0x0), FLOAT(136.4949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(-0.8980000019073486), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.240997314453125), UNDEF(0x0), FLOAT(121.7139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(-2.4539995193481445), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.071998596191406), UNDEF(0x0), FLOAT(201.73095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEvKaiwaSimple', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSquatLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGakkariLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(119), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKabemotareLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(119), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8197), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(8199), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(8198), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(8197), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3370000123977661), UNDEF(0x0), FLOAT(0.8259999752044678), UNDEF(0x0), FLOAT(-7.470998764038086), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(47100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4419), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After exacting his revenge, Van and co. delivered the', UNDEF(0x0), INT(10), UNDEF(0x0), 'unconscious Fabio and Dr. Grant to the local police.', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_11_02

    CallFunction("EVENT_BEGIN", [INT(7634)])
    CallFunction("camera_lookat", [FLOAT(-0.6039998531341553), FLOAT(0.8320000171661377), FLOAT(-7.618000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.6469998359680176), FLOAT(-28.719993591308594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.629999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(8198), '', '', INT(0)])
    CallFunction("chr_create", [INT(8197), '', '', INT(0)])
    CallFunction("chr_create", [INT(8199), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0660', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0661', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0660_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0710', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0710_c01', '', INT(0)])
    CallFunction("chr_create", [INT(119), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8198), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8197), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8199), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(119), INT(0), INT(0)])
    CallFunction("chr_face", [INT(8198), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(8197), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8199), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(119), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40301), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40303), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40304), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_2#M[#70sX232X22X23222X232X232222#0x]#B_0'])
    CallFunction("chr_face", [INT(40305), '#E_2#M[#70sX22232X2X232X2322X23222#0x]#B_0'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_0#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-3.99899959564209), FLOAT(0.0), FLOAT(-2.679999351501465), FLOAT(150.81597900390625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-7.493000030517578), FLOAT(0.013999998569488525), FLOAT(0.01499999687075615), FLOAT(148.66900634765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-3.130000114440918), FLOAT(0.0), FLOAT(0.14499998092651367), FLOAT(155.4849853515625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-4.89900016784668), FLOAT(-0.0), FLOAT(-0.42799997329711914), FLOAT(148.9239501953125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-4.285999298095703), FLOAT(0.0), FLOAT(0.9059998989105225), FLOAT(147.2099609375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-6.083000183105469), FLOAT(0.0), FLOAT(-1.4989995956420898), FLOAT(143.428955078125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-6.179998397827148), FLOAT(0.0), FLOAT(-0.24699997901916504), FLOAT(139.75396728515625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-3.045999526977539), FLOAT(0.0), FLOAT(-2.3249998092651367), FLOAT(149.947998046875)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-9.784000396728516), FLOAT(0.06299999356269836), FLOAT(1.750999927520752), FLOAT(90.06399536132812)])
    CallFunction("chr_set_pos", [INT(8197), FLOAT(-2.5939998626708984), FLOAT(0.0), FLOAT(-9.083999633789062), FLOAT(21.919998168945312)])
    CallFunction("chr_set_pos", [INT(8198), FLOAT(1.75), FLOAT(0.0), FLOAT(-8.803997039794922), FLOAT(339.8709716796875)])
    CallFunction("chr_set_pos", [INT(8199), FLOAT(-0.03299999237060547), FLOAT(0.0), FLOAT(-8.859996795654297), FLOAT(359.3809814453125)])
    CallFunction("chr_set_pos", [INT(119), FLOAT(-1.815000057220459), FLOAT(0.0), FLOAT(-8.592998504638672), FLOAT(228.66400146484375)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(-0.7229998111724854), FLOAT(0.0), FLOAT(-9.76199722290039), FLOAT(62.83099365234375)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(2.001999855041504), FLOAT(0.0), FLOAT(-6.618999481201172), FLOAT(200.29296875)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(1.174999713897705), FLOAT(0.0), FLOAT(-8.361000061035156), FLOAT(136.4949951171875)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(-0.8980000019073486), FLOAT(0.0), FLOAT(-8.240997314453125), FLOAT(121.7139892578125)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(-2.4539995193481445), FLOAT(0.0), FLOAT(-8.071998596191406), FLOAT(201.73095703125)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(8199), INT(2), 'AniEvTaore1', INT(0)])
    Command("SetAnimation", [INT(40305), INT(3), 'AniEvKaiwaSimple', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvSquatLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvSquatLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvPhoneTalkLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8197), INT(2), 'AniEvKintyoLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8198), INT(2), 'AniEvGakkariLoop', INT(0)])
    Command("SetAnimation", [INT(119), INT(2), 'AniEvUdegumiLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvKabemotareLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvTemuneLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyoteLoop', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvUdegumiFLoop', INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(40301), INT(8199), INT(0)])
    CallFunction("chr_look_chr", [INT(40304), INT(8199), INT(0)])
    CallFunction("chr_look_chr", [INT(40303), INT(8198), INT(0)])
    CallFunction("chr_look_chr", [INT(119), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(40305), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(8197), INT(40305), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(8199), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(8199), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(8198), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(8198), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(8198), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(8197), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(8197), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.3370000123977661), FLOAT(0.8259999752044678), FLOAT(-7.470998764038086), INT(20), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(47100)])
    CallFunction("SOUND_PLAY_BGM", [INT(4419), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Após completar sua vingança, Van e cia. entregaram Fabio', INT(10), 'e o Dr. Grant, inconscientes, para a polícia local.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x24ed3
    set_current_function("QSV321_11_02_END")
    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV321_11_02_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()