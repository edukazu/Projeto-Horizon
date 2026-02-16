from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5290",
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
	name= "CHR_PLAY_BTL_WAIT_ADD",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.19999998807907104), FLOAT(0.04999999701976776), INT(2)],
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
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "EMO_HIYAASE",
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
	name= "FD_BOSS_IN_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BOSS_IN_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_01_END",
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
	name= "PARTY_ANI_ARMED",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.04999999701976776)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_FACE",
	input_args  = [UNDEF(0xa)],
	output_args = ['#E_0#M_0#B_0'],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_LOOK_CHR",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_LOOK_POS",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_SETARM",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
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
	name= "SB_02G_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02G_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02G_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02G_01_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_02G_01_01_MONS_DEAD",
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
	name= "WHITE_FADE_LOAD",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "WHITE_FADE_OUT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(2.0), FLOAT(2.0)],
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
	name= "chr_set_animeclip_blend_type",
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
	name= "chr_set_animeclip_weight",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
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
	name= "chr_set_joint_scl",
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
	name= "chr_stop_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "effect_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_hsv",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_end_free_dungeon",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_open_free_dungeon_floor_reward",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "game_update_free_dungeon_clear_state",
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
	name= "map_set_heal_obj",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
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
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "screen_blur_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
	name= "ui_boss_name_visual",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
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
#original file addr: 0x11958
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
#original file addr: 0x1196a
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
#original file addr: 0x11980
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
#original file addr: 0x1199b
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
#original file addr: 0x119b1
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
#original file addr: 0x119c7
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
#original file addr: 0x119f1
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
#original file addr: 0x11a0c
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
#original file addr: 0x11a27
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
#original file addr: 0x11a4c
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
#original file addr: 0x11a6c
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
#original file addr: 0x11a96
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
#original file addr: 0x11ab1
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
#original file addr: 0x11ae5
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
#original file addr: 0x11b00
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
#original file addr: 0x11b2a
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
#original file addr: 0x11b40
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
#original file addr: 0x11b74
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
#original file addr: 0x11b99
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
#original file addr: 0x11bd2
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
#original file addr: 0x11bfc
    set_current_function("chr_stop_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_animeclip

    Command("Cmd_characters_18", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c1c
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
#original file addr: 0x11c3c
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
#original file addr: 0x11c5c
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
#original file addr: 0x11c8b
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
#original file addr: 0x11cba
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
#original file addr: 0x11ce9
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
#original file addr: 0x11d0e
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
#original file addr: 0x11d33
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
#original file addr: 0x11d4e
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
#original file addr: 0x11d73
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
#original file addr: 0x11d98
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
#original file addr: 0x11dae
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
#original file addr: 0x11dc9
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
#original file addr: 0x11dd6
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
#original file addr: 0x11df6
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
#original file addr: 0x11e2f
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
#original file addr: 0x11e4a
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
#original file addr: 0x11e6a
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
#original file addr: 0x11e80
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
#original file addr: 0x11e8d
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
#original file addr: 0x11ea4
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
#original file addr: 0x11eba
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
#original file addr: 0x11edf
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
#original file addr: 0x11efa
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
#original file addr: 0x11f1f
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
#original file addr: 0x11f3f
    set_current_function("chr_set_animeclip_blend_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(45), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_blend_type

    Command("Cmd_characters_2D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11f5f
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
#original file addr: 0x11f7f
    set_current_function("chr_set_animeclip_weight")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(105), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_weight

    Command("Cmd_characters_69", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11fa4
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
#original file addr: 0x11fc4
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
#original file addr: 0x11fdf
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
#original file addr: 0x1200e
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
#original file addr: 0x12033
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
#original file addr: 0x1204e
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
#original file addr: 0x12069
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
#original file addr: 0x120a2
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
#original file addr: 0x120d6
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12115
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12154
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12193
    set_current_function("EMO_AOZAME")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_AOZAME

    CallFunction("chr_show_emotion", [INT(28), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121d2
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
#original file addr: 0x121e4
    set_current_function("party_is_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_join

    Command("Cmd_party_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121fb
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
#original file addr: 0x12216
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
#original file addr: 0x12254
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
#original file addr: 0x12274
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
#original file addr: 0x12293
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
#original file addr: 0x122ba
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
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
#original file addr: 0x1231b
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
#original file addr: 0x12333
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
#original file addr: 0x12357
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
#original file addr: 0x12364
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
#original file addr: 0x12371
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
#original file addr: 0x12391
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
#original file addr: 0x123ac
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
#original file addr: 0x123c2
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
#original file addr: 0x123d8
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
#original file addr: 0x123fd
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
#original file addr: 0x1242c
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
#original file addr: 0x12451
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
#original file addr: 0x124a8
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
#original file addr: 0x124ff
    set_current_function("effect_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_color

    Command("Cmd_unknown_5_13", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12533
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
#original file addr: 0x1255d
    set_current_function("effect_set_hsv")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_hsv

    Command("Cmd_unknown_5_16", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12591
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
#original file addr: 0x125ac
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
#original file addr: 0x125d1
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
#original file addr: 0x12611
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
#original file addr: 0x12645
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
#original file addr: 0x1265b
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
#original file addr: 0x12680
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
#original file addr: 0x126aa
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
#original file addr: 0x126d4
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
#original file addr: 0x12730
    set_current_function("screen_blur_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_attach_chr

    Command("Cmd_unknown_8_03", [LoadVar("PARAM_14"), LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_15", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1278c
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
#original file addr: 0x127a2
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
#original file addr: 0x127c2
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
#original file addr: 0x127e7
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
#original file addr: 0x127fd
    set_current_function("ui_boss_name_visual")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_boss_name_visual

    Command("Cmd_ui_09", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12822
    set_current_function("game_end_free_dungeon")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions game_end_free_dungeon

    Command("Cmd_achievements_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1282f
    set_current_function("game_open_free_dungeon_floor_reward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_open_free_dungeon_floor_reward

    Command("Cmd_achievements_1A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12845
    set_current_function("game_update_free_dungeon_clear_state")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(47), UNDEF(0x0)],
    )

#Instructions game_update_free_dungeon_clear_state

    Command("Cmd_Auto_Fix_28_47", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12852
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
#original file addr: 0x12900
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
#original file addr: 0x12936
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
#original file addr: 0x1296c
    set_current_function("PARTY_LOOK_CHR")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_LOOK_CHR

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_2", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(0))))
    CallFunction("chr_look_chr", [INT(0), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_3", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(15))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(15), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_4", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(1))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_5", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(2))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(2), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_6", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(3))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(3), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_7", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(6))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(6), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_8", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(4))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(4), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_9", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(10))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(10), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_10", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(5))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(5), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_11", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(11))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(11), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_12", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(9))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(9), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_13", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(8))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(8), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_14", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(63))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(63), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_15", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(62))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(62), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_16", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(107))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(107), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_17", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(12))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(12), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_18", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(13))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(13), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_19", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(7))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(7), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_20", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(14))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(14), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_21", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(112))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(112), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_22", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(159))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(159), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_23", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(17))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(17), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_24", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(18))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(18), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_25", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(19))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(19), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_26", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(149))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(149), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_27", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(20))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(20), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_28", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(22))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(22), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_29", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(21))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(21), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_30", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(169))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(169), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_31", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(151))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(151), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_32", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(152))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(152), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_33", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(23))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(23), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_34", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(24))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(24), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_35", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(173))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(173), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_36", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(183))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(183), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_3", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_37", or2(or2(TopVar("VAR_3"), LoadResult(0)), nonequal(LoadVar("PARAM_2"), INT(121))))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_chr", [INT(121), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_37")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13a8b
    set_current_function("PARTY_LOOK_POS")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_LOOK_POS

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_38", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("chr_look_pos", [INT(0), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_38")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_39", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("chr_look_pos", [INT(15), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_39")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_40", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(1), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_40")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_41", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(2), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_41")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_42", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(3), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_42")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_43", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(6), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_43")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_44", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(4), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_44")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_45", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(10), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_45")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_46", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(5), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_46")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_47", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(11), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_47")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_48", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(9), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_48")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_49", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(8), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_49")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_50", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(63), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_50")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_51", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(62), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_51")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_52", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(107), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_52")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_53", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(12), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_53")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_54", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(13), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_54")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_55", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(7), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_55")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_56", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(14), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_56")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_57", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(112), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_57")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_58", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(159), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_58")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_59", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(17), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_59")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_60", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(18), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_60")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_61", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(19), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_61")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_62", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(149), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_62")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_63", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(20), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_63")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_64", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_64")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_65", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(21), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_65")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_66", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(169), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_66")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_67", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(151), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_67")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_68", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(152), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_68")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_69", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_69")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_70", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_70")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_71", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(173), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_71")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_72", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(183), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_72")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_5", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_73", or2(TopVar("VAR_5"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("chr_look_pos", [INT(121), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])

    Label("Loc_73")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14b2a
    set_current_function("PARTY_SETARM")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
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
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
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

#Instructions PARTY_SETARM

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_74", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_74")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_75", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_75")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_76", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_76")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_77", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_77")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_78", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_78")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_79", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_79")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_80", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_80")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_81", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_81")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_82", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_82")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_83", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_83")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_84", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_84")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_85", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_85")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_86", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_86")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_87", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_87")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_88", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_88")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_89", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_89")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_90", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_90")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_91", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_91")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_92", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_92")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_93", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_93")

    CallFunction("party_is_join", [INT(108), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(108)])
    JumpWhenFalse("Loc_94", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(108), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(108), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_94")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_95", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_95")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_96", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_96")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_97", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_97")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_98", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_98")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_99", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_99")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_100", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_100")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_101", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_101")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_102", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_102")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_103")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_104", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_104")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_105", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_105")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_106", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_106")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15bb5
    set_current_function("PARTY_ANI_ARMED")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(13), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions PARTY_ANI_ARMED

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_107", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_107")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_108", or2(TopVar("VAR_1"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_108")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_109", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_109")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_110", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_110")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_111", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_111")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_112", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_112")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_113", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_113")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_114", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_114")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_115", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_115")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_116", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_116")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_117", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(9), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_117")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_118", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_118")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_119", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_119")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_120", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_120")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_121", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(107), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_121")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_122", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_122")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_123", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(13), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_123")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_124", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(7), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_124")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_125", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(14), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_125")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_126", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(112), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_126")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_127", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_127")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_128", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_128")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_129", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_129")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_130", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_130")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_131", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_131")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_132", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_132")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_133", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_133")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_134", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_134")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_135", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_135")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_136", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_136")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_137", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_137")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_138", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("wait", [LoadVar("PARAM_0")])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_138")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16a98
    set_current_function("PARTY_FACE")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_139", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_139")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_140", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_140")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_141", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_141")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_142", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_142")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_143", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_143")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_144", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_144")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_145", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_145")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_146", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_146")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_147", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_147")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_148", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_148")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_149", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_149")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_150", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_150")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_151", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_151")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_152", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_152")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_153", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_153")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_154", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_154")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_155", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_155")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_156", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_156")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_157", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_157")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_158", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_158")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_159", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_159")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_160", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_160")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_161", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_161")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_162", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_162")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_163", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_163")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_164", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_164")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_165", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_165")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_166", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_166")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_167", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_167")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_168", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_168")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_169", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_169")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_170", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_170")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_171", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_171")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_172", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_172")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_173", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_173")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_174", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_174")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17673
    set_current_function("CHR_SHOW")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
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
#original file addr: 0x176b2
    set_current_function("CHR_ERASE")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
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
#original file addr: 0x176f1
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17733
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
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
#original file addr: 0x1781e
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1784e
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17890
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_OUT

    CallFunction("portrait_set_pos", [INT(31), INT(0), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(31)])
    CallFunction("portrait_set_alpha", [INT(31), INT(0), INT(0), INT(0)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(1.0), LoadVar("PARAM_1"), INT(0)])
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_set_alpha", [INT(31), FLOAT(0.0), FLOAT(0.0), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x179a1
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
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
#original file addr: 0x17a30
    set_current_function("CHR_PLAY_BTL_WAIT_ADD")
    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'btl_wait_add', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_PLAY_BTL_WAIT_ADD

    CallFunction("chr_play_animeclip", [LoadVar("PARAM_3"), 'btl_wait_add', LoadVar("PARAM_2"), INT(1), LoadVar("PARAM_0")])
    CallFunction("chr_set_animeclip_weight", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_2"), LoadVar("PARAM_0")])
    CallFunction("chr_set_animeclip_blend_type", [LoadVar("PARAM_3"), INT(14), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17aa7
    set_current_function("Init")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5290_0', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_175", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5290_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)

    Label("Loc_175")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17af0
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(101), UNDEF(0x0), INT(2881), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_176", LoadResult(0))
    CallFunction("map_set_heal_obj", ['HealObj00', INT(101), INT(2881), INT(0)])

    Label("Loc_176")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17b4b
    set_current_function("SB_02G_01_00")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2009), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4929999113082886), UNDEF(0x0), FLOAT(72.08798217773438), UNDEF(0x0), FLOAT(-21.64299774169922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.7139997482299805), UNDEF(0x0), FLOAT(73.70999145507812), UNDEF(0x0), FLOAT(-5.76099967956543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__001', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3grim__020', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3grim__021', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon1007', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'world', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7789998054504395), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(171.6209716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-3.51200008392334), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.2749996185302734), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-2.8909997940063477), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(175.125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.01200008392334), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(185.0589599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.434000015258789), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(176.8699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.6079998016357422), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.1479997634887695), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(195.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(-0.5219998359680176), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-0.5219998359680176), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9719998836517334), UNDEF(0x0), FLOAT(74.343994140625), UNDEF(0x0), FLOAT(-21.979995727539062), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(80.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7789998054504395), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.266998291015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.762996673583984), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-3.51200008392334), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.183998107910156), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.2749996185302734), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.057998657226562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-2.8909997940063477), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.17300033569336), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.01200008392334), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.398998260498047), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.434000015258789), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.5469970703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.6079998016357422), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.187000274658203), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.1479997634887695), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.122997283935547), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35290), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0029999995604157448), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.052999988198280334), UNDEF(0x0), FLOAT(73.36099243164062), UNDEF(0x0), FLOAT(-14.791000366210938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.618999481201172), UNDEF(0x0), FLOAT(22.100997924804688), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0339999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'I-Is this the same as what you fought before?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'Yeah! Each domain has a Guardian at the very end!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7719998359680176), UNDEF(0x0), FLOAT(74.30099487304688), UNDEF(0x0), FLOAT(-31.14299774169922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0699996948242188), UNDEF(0x0), FLOAT(73.44598388671875), UNDEF(0x0), FLOAT(-23.69300079345703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4859999418258667), UNDEF(0x0), FLOAT(77.40399169921875), UNDEF(0x0), FLOAT(-31.08300018310547), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.583000183105469), UNDEF(0x0), FLOAT(72.9010009765625), UNDEF(0x0), FLOAT(-18.13599395751953), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7899999618530273), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.30099868774414), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6699998378753662), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.77499771118164), UNDEF(0x0), FLOAT(187.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.3639984130859375), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.119998931884766), UNDEF(0x0), FLOAT(176.24298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.9419994354248047), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.055999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-4.053998947143555), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.254997253417969), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(4.019998550415039), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.09000015258789), UNDEF(0x0), FLOAT(185.3089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-1.5939998626708984), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.641998291015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7259998321533203), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.865997314453125), UNDEF(0x0), FLOAT(188.55096435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.682999610900879), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.31399917602539), UNDEF(0x0), FLOAT(188.2139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(42037), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5012), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "There it is now. But, wait... Doesn't this thing look", UNDEF(0x0), INT(10), UNDEF(0x0), 'familiar?!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0><KR>', UNDEF(0x0), 'It appears to be a high-ranking hostile spirit—a', UNDEF(0x0), INT(10), UNDEF(0x0), 'subspecies of the Baleful Rider!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), 'A kinsman of the archdevil that appeared in Oración', UNDEF(0x0), INT(10), UNDEF(0x0), 'and during the Pandemonium last year, then!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.1399993896484375), UNDEF(0x0), FLOAT(73.2030029296875), UNDEF(0x0), FLOAT(-14.062999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.812999725341797), UNDEF(0x0), FLOAT(77.47097778320312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.231999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Didn't one show up in the Märchen Garten, too?! I", UNDEF(0x0), INT(10), UNDEF(0x0), 'remember it being pretty tough...', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Even so, we already have its patterns analyzed. Our', UNDEF(0x0), INT(10), UNDEF(0x0), 'combat strength should be more than a match for it!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40599), UNDEF(0x0), "<C1>Srsly? Tell me you're boring without telling me you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'boring.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1949996948242188), UNDEF(0x0), FLOAT(73.28097534179688), UNDEF(0x0), FLOAT(-14.277999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.56399917602539), UNDEF(0x0), FLOAT(-18.837997436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.424999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(20), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Wh-Who said that?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "I don't recognize the voice... But considering where", UNDEF(0x0), INT(10), UNDEF(0x0), 'we are right now...!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.53399658203125), UNDEF(0x0), FLOAT(80.73397827148438), UNDEF(0x0), FLOAT(-49.26899719238281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3139996528625488), UNDEF(0x0), FLOAT(72.94097900390625), UNDEF(0x0), FLOAT(-11.340999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.236000061035156), UNDEF(0x0), FLOAT(81.68499755859375), UNDEF(0x0), FLOAT(-50.35198974609375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40600), UNDEF(0x0), '<C1>Whoops. Soz, guys. This was just something my man', UNDEF(0x0), INT(10), UNDEF(0x0), 'Simmie-lator HMU about.', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.433998107910156), UNDEF(0x0), FLOAT(74.87899780273438), UNDEF(0x0), FLOAT(-24.15599822998047), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.316993713378906), UNDEF(0x0), FLOAT(82.88400268554688), UNDEF(0x0), FLOAT(-55.532989501953125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2329999804496765), UNDEF(0x0), FLOAT(72.78097534179688), UNDEF(0x0), FLOAT(-12.194000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.9739990234375), UNDEF(0x0), FLOAT(81.73898315429688), UNDEF(0x0), FLOAT(-53.511993408203125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40601), UNDEF(0x0), "<C1>I'm always on that grind, but a quick meet-'n'-greet", UNDEF(0x0), INT(10), UNDEF(0x0), "won't kill me. Heehee! ☆", UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.157999038696289), UNDEF(0x0), FLOAT(74.87899780273438), UNDEF(0x0), FLOAT(-21.05999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.9689998626708984), UNDEF(0x0), FLOAT(82.27297973632812), UNDEF(0x0), FLOAT(-40.77899169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5269999504089355), UNDEF(0x0), FLOAT(72.531982421875), UNDEF(0x0), FLOAT(-12.697998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.7220001220703125), UNDEF(0x0), FLOAT(82.99398803710938), UNDEF(0x0), FLOAT(-40.4429931640625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40602), UNDEF(0x0), '<C1>Hold up! How are you all so cutie-coded?!', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.655999183654785), UNDEF(0x0), FLOAT(79.281982421875), UNDEF(0x0), FLOAT(-28.685997009277344), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.870998382568359), UNDEF(0x0), FLOAT(73.21298217773438), UNDEF(0x0), FLOAT(-14.058998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.100997924804688), UNDEF(0x0), FLOAT(-59.33699035644531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.130000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.831998825073242), UNDEF(0x0), FLOAT(73.21298217773438), UNDEF(0x0), FLOAT(-13.993999481201172), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.100997924804688), UNDEF(0x0), FLOAT(-59.85699462890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40603), UNDEF(0x0), '<C1>A barely-teen tomboy and smol-bean intellectual?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Oh, we HAVE to stan!', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3269996643066406), UNDEF(0x0), FLOAT(73.3699951171875), UNDEF(0x0), FLOAT(-14.368999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.579998016357422), UNDEF(0x0), FLOAT(32.31098937988281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.290999412536621), UNDEF(0x0), FLOAT(73.35397338867188), UNDEF(0x0), FLOAT(-14.395000457763672), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.079998016357422), UNDEF(0x0), FLOAT(30.51099395751953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40604), UNDEF(0x0), '<C1>Plus a super-suave maid and an in-your-face punk?', UNDEF(0x0), INT(10), UNDEF(0x0), "It's like you're TRYING to thirst-trap me!", UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_A#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8479998111724854), UNDEF(0x0), FLOAT(73.333984375), UNDEF(0x0), FLOAT(-14.722000122070312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.26999998092651367), UNDEF(0x0), FLOAT(73.20797729492188), UNDEF(0x0), FLOAT(-15.909000396728516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9689998626708984), UNDEF(0x0), FLOAT(73.29898071289062), UNDEF(0x0), FLOAT(-14.786998748779297), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40605), UNDEF(0x0), '<C1>And I am LIV-ING for the soft, ditzy heroine and', UNDEF(0x0), INT(10), UNDEF(0x0), 'bubbly big sis girlies!', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.858999252319336), UNDEF(0x0), FLOAT(73.40597534179688), UNDEF(0x0), FLOAT(-15.104000091552734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.354000091552734), UNDEF(0x0), FLOAT(64.94497680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.915999412536621), UNDEF(0x0), FLOAT(73.44497680664062), UNDEF(0x0), FLOAT(-14.991996765136719), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.073999404907227), UNDEF(0x0), FLOAT(63.30499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40606), UNDEF(0x0), "<C1>*gasp* Beauty's Blade and an eyepatched DILF, too?!", UNDEF(0x0), INT(10), UNDEF(0x0), 'The tuffness jumped OUT!', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.44999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7899999618530273), UNDEF(0x0), FLOAT(73.54098510742188), UNDEF(0x0), FLOAT(-15.410999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.10199737548828), UNDEF(0x0), FLOAT(16.659996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8659999370574951), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.941993713378906), UNDEF(0x0), FLOAT(22.05999755859375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0130000114440918), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40607), UNDEF(0x0), "<C1>And last, the 'Spriggum,' right? You're an icon, FR", UNDEF(0x0), INT(10), UNDEF(0x0), 'FR! ❤', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.314999580383301), UNDEF(0x0), FLOAT(73.78900146484375), UNDEF(0x0), FLOAT(-15.872997283935547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.963996887207031), UNDEF(0x0), FLOAT(160.91094970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.188999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0), UNDEF(0x0), FLOAT(73.76699829101562), UNDEF(0x0), FLOAT(-15.768997192382812), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Umm... Thanks, I think?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0><KR>', UNDEF(0x0), 'Hm. Your praise humbles me.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><KR>', UNDEF(0x0), 'Gah! Could you not play along with her?!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(73.27999877929688), UNDEF(0x0), FLOAT(-14.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.035999298095703), UNDEF(0x0), FLOAT(-52.20899963378906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.11299991607666), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'She forced her way into this secluded network, all', UNDEF(0x0), INT(10), UNDEF(0x0), 'while completely concealing her point of access!', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.655999183654785), UNDEF(0x0), FLOAT(79.281982421875), UNDEF(0x0), FLOAT(-28.685997009277344), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "There's only one explanation, then... You're with the", UNDEF(0x0), INT(10), UNDEF(0x0), 'hijackers—a member of Ouroboros!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.562999963760376), UNDEF(0x0), FLOAT(73.48898315429688), UNDEF(0x0), FLOAT(-15.28499984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.555999755859375), UNDEF(0x0), FLOAT(44.95098876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Bah. 'Bout time you showed up.", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_M#M_2#B_0>', UNDEF(0x0), "And it's Spri-GGAN! With an 'N'! I'm not some", UNDEF(0x0), INT(10), UNDEF(0x0), 'sugary stick that gets chewed up and spat out!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[998[autoE8]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[998[autoE8]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8550000190734863), UNDEF(0x0), FLOAT(74.19198608398438), UNDEF(0x0), FLOAT(-16.58099365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4389996528625488), UNDEF(0x0), FLOAT(72.99600219726562), UNDEF(0x0), FLOAT(-14.045997619628906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.0899996757507324), UNDEF(0x0), FLOAT(74.35299682617188), UNDEF(0x0), FLOAT(-16.624000549316406), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40608), UNDEF(0x0), "<C1>Whaaat? Be SO for real, dude. 'Spriggum' is, like,", UNDEF(0x0), INT(10), UNDEF(0x0), 'next-level adorable.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40609), UNDEF(0x0), "<C1>Circling back, though: why y'all gotta be so toxic to", UNDEF(0x0), INT(10), UNDEF(0x0), "Balebro? I mean, yeah, he's basic, but he's tryin' with", UNDEF(0x0), INT(10), UNDEF(0x0), "what he's got.", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5469999313354492), UNDEF(0x0), FLOAT(78.79498291015625), UNDEF(0x0), FLOAT(-30.84600067138672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.323997497558594), UNDEF(0x0), FLOAT(152.19097900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.281999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.203994750976562), UNDEF(0x0), FLOAT(155.470947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40610), UNDEF(0x0), "<C1>Well, whatevs! Guess I've just gotta get this hype", UNDEF(0x0), INT(10), UNDEF(0x0), 'train started myself! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44999992847442627), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40611), UNDEF(0x0), "<C1><S4>LET'S GOOO! <C6>Bias☆Confirmed</C>!", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41247), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41577), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42152), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5469999313354492), UNDEF(0x0), FLOAT(78.29498291015625), UNDEF(0x0), FLOAT(-30.84600067138672), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.08199691772461), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5159997940063477), UNDEF(0x0), FLOAT(78.552001953125), UNDEF(0x0), FLOAT(-30.949996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.323997497558594), UNDEF(0x0), FLOAT(-178.16900634765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.3489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7379999160766602), UNDEF(0x0), FLOAT(78.12399291992188), UNDEF(0x0), FLOAT(-31.086997985839844), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.923995971679688), UNDEF(0x0), FLOAT(-168.8089599609375), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.738998413085938), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(42152), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7969999313354492), UNDEF(0x0), FLOAT(77.78298950195312), UNDEF(0x0), FLOAT(-30.83599853515625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.923995971679688), UNDEF(0x0), FLOAT(-168.8089599609375), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.937999725341797), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'bvis3_m1007_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7589998245239258), UNDEF(0x0), FLOAT(76.48797607421875), UNDEF(0x0), FLOAT(-30.27599334716797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.643997192382812), UNDEF(0x0), FLOAT(-177.40899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.89099884033203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.72699737548828), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><K>', UNDEF(0x0), 'S-Something feels different...!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'Its spiritual pressure has risen drastically!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><KR>', UNDEF(0x0), "Huh?! How'd that happen?!", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><K>', UNDEF(0x0), "The system wasn't tampered with... Was it her words", UNDEF(0x0), INT(10), UNDEF(0x0), 'alone that did it?!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0959997177124023), UNDEF(0x0), FLOAT(73.39199829101562), UNDEF(0x0), FLOAT(-14.953998565673828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.715999603271484), UNDEF(0x0), FLOAT(35.83099365234375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5119996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Our hand is forced. Be wary of her voice, everyone!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "It's likely some form of supernatural ability, rather", UNDEF(0x0), INT(10), UNDEF(0x0), 'than just a simple enhancement!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), "Right! I'll keep safe and provide support!", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.1589999198913574), UNDEF(0x0), FLOAT(73.50299072265625), UNDEF(0x0), FLOAT(-15.35799789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.355998992919922), UNDEF(0x0), FLOAT(-62.569000244140625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2639999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.2799997329711914), UNDEF(0x0), FLOAT(76.5789794921875), UNDEF(0x0), FLOAT(-21.05999755859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'Tch... Yuk it up from on high while you still', UNDEF(0x0), INT(10), UNDEF(0x0), 'can, lady!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.2799997329711914), UNDEF(0x0), FLOAT(76.5789794921875), UNDEF(0x0), FLOAT(-21.05999755859375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), "I dunno where you are in the food chain, but we're", UNDEF(0x0), INT(10), UNDEF(0x0), 'gonna make you show your true colors, mystery gal!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40612), UNDEF(0x0), '<C1>Snrk! Cope harder, Unc. ♪', UNDEF(0x0), INT(10), UNDEF(0x0), "Now let's get this bread, Bangin'☆Balebro! ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5349998474121094), UNDEF(0x0), FLOAT(78.68099975585938), UNDEF(0x0), FLOAT(-30.837997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.483993530273438), UNDEF(0x0), FLOAT(-171.60894775390625), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.326999664306641), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6899998188018799), UNDEF(0x0), FLOAT(77.0889892578125), UNDEF(0x0), FLOAT(-30.755996704101562), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.323997497558594), UNDEF(0x0), FLOAT(173.031005859375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.599998474121094), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack7', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41110), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02G_01_00

    CallFunction("EVENT_BEGIN", [INT(2009)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.4929999113082886), FLOAT(72.08798217773438), FLOAT(-21.64299774169922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-2.7139997482299805), FLOAT(73.70999145507812), FLOAT(-5.76099967956543), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__001', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3grim__020', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3grim__021', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(182), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon1007', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(182), INT(2)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_create_joint_controller", [INT(40501), 'world'])
    CallFunction("chr_set_joint_scl", [INT(40501), 'world', divide(INT(1), FLOAT(0.6999998092651367)), divide(INT(1), FLOAT(0.6999998092651367)), divide(INT(1), FLOAT(0.6999998092651367)), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("CHR_ERASE", [INT(62990)])
    CallFunction("chr_set_stealth", [INT(40501), INT(1), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40501), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7789998054504395), FLOAT(72.0), subtract(FLOAT(-11.244998931884766), INT(1)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.0029999995604157448), FLOAT(72.0), subtract(add(FLOAT(-10.740997314453125), INT(1)), INT(1)), FLOAT(171.6209716796875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-3.51200008392334), FLOAT(72.0), subtract(add(FLOAT(-10.161998748779297), INT(2)), INT(1)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-2.2749996185302734), FLOAT(72.0), subtract(add(FLOAT(-11.035999298095703), INT(1)), INT(1)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-2.8909997940063477), FLOAT(72.0), subtract(add(FLOAT(-10.150997161865234), INT(3)), INT(1)), FLOAT(175.125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(2.01200008392334), FLOAT(72.0), subtract(add(FLOAT(-10.376998901367188), INT(2)), INT(1)), FLOAT(185.0589599609375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-1.434000015258789), FLOAT(72.0), subtract(add(FLOAT(-10.52499771118164), INT(2)), INT(1)), FLOAT(176.8699951171875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.6079998016357422), FLOAT(72.0), subtract(add(FLOAT(-10.164997100830078), INT(3)), INT(1)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.1479997634887695), FLOAT(72.0), subtract(add(FLOAT(-11.100997924804688), FLOAT(0.5)), INT(1)), FLOAT(195.3189697265625)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(-0.5219998359680176), FLOAT(72.0), FLOAT(-32.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-0.5219998359680176), FLOAT(72.0), FLOAT(-32.0), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.9719998836517334), FLOAT(74.343994140625), FLOAT(-21.979995727539062), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(80.0), FLOAT(10.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.7789998054504395), FLOAT(72.0), FLOAT(-15.266998291015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(0.0029999995604157448), FLOAT(72.0), FLOAT(-14.762996673583984), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-3.51200008392334), FLOAT(72.0), FLOAT(-14.183998107910156), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-2.2749996185302734), FLOAT(72.0), FLOAT(-15.057998657226562), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-2.8909997940063477), FLOAT(72.0), FLOAT(-14.17300033569336), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(2.01200008392334), FLOAT(72.0), FLOAT(-14.398998260498047), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-1.434000015258789), FLOAT(72.0), FLOAT(-14.5469970703125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(0.6079998016357422), FLOAT(72.0), FLOAT(-14.187000274658203), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(1.1479997634887695), FLOAT(72.0), FLOAT(-15.122997283935547), FLOAT(1.0), INT(1), INT(67108864)])
    Command("SetAnimation", [INT(0), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniWalk', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniWalk', INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_179"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_179")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_180"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_180")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_181"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_181")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_182"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_182")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_183"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_183")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_184"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_184")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_185"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_185")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_186"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_186")

    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35290)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.0029999995604157448), FLOAT(0.0029999995604157448), INT(0), INT(0), INT(0), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(40501), FLOAT(-0.0), FLOAT(-2.0), FLOAT(-0.0), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(42037), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_set_se_volume", [INT(42037), FLOAT(-6.0), FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.052999988198280334), FLOAT(73.36099243164062), FLOAT(-14.791000366210938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.618999481201172), FLOAT(22.100997924804688), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0339999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'É-É o mesmo que vocês enfrentaram antes?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0><KR>', 'Sim! Cada domínio tem um Guardião bem no final!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7719998359680176), FLOAT(74.30099487304688), FLOAT(-31.14299774169922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-2.0699996948242188), FLOAT(73.44598388671875), FLOAT(-23.69300079345703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.4859999418258667), FLOAT(77.40399169921875), FLOAT(-31.08300018310547), INT(4), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-4.583000183105469), FLOAT(72.9010009765625), FLOAT(-18.13599395751953), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7899999618530273), FLOAT(72.0), FLOAT(-15.30099868774414), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.6699998378753662), FLOAT(72.0), FLOAT(-14.77499771118164), FLOAT(187.199951171875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.3639984130859375), FLOAT(72.0), FLOAT(-14.119998931884766), FLOAT(176.24298095703125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-2.9419994354248047), FLOAT(72.0), FLOAT(-15.055999755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-4.053998947143555), FLOAT(72.0), FLOAT(-14.254997253417969), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(4.019998550415039), FLOAT(72.0), FLOAT(-14.09000015258789), FLOAT(185.3089599609375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-1.5939998626708984), FLOAT(72.0), FLOAT(-13.641998291015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7259998321533203), FLOAT(72.0), FLOAT(-13.865997314453125), FLOAT(188.55096435546875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.682999610900879), FLOAT(72.0), FLOAT(-15.31399917602539), FLOAT(188.2139892578125)])
    CallFunction("sound_set_se_volume", [INT(42037), FLOAT(0.0), FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(511), INT(40501), FLOAT(-0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42037), INT(2)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5012), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("chr_set_alpha", [INT(40501), INT(1), INT(2), INT(0)])
    CallFunction("chr_set_stealth", [INT(40501), INT(0), INT(2), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), INT(2), INT(0)])
    CallFunction("PARTY_LOOK_CHR", [INT(40501), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0><K>', 'Lá está ele. Mas, espera... Essa coisa não parece', INT(10), 'familiar?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#L_0#G[3]#M_2#B_0><KR>', 'Parece ser um espírito hostil de alto nível — uma', INT(10), 'subespécie do Cavaleiro Funesto!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0><K>', 'Um parente do arquidemônio que apareceu em Oración', INT(10), 'e durante o Pandemônio no ano passado, então!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.1399993896484375), FLOAT(73.2030029296875), FLOAT(-14.062999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.812999725341797), FLOAT(77.47097778320312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.231999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("PARTY_ANI_ARMED", [FLOAT(0.04999999701976776)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0><K>', 'Um desses não apareceu no Märchen Garten também?! Eu', INT(10), 'lembro de ser bem difícil...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Mesmo assim, já temos os padrões dele analisados. Nossa', INT(10), 'força de combate deve ser mais do que páreo pra ele!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("chr_set_display_name", [INT(182), 'Voz'])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40599), '<C1>Sério? Me diz que você é chato sem dizer que é', INT(10), 'chato.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(2.1949996948242188), FLOAT(73.28097534179688), FLOAT(-14.277999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.56399917602539), FLOAT(-18.837997436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.424999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("EMO_BIKHATE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKHATE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(0), INT(10), INT(-10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(1), INT(10), INT(-10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(20), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(10), INT(10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(10), INT(-10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(10), INT(-10), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(20), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(20), INT(-10), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#E_E#M_2#B_0>', 'Q-Quem disse isso?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', 'Não reconheço a voz... Mas considerando onde', INT(10), 'nós estamos agora...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-20.53399658203125), FLOAT(80.73397827148438), FLOAT(-49.26899719238281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.3139996528625488), FLOAT(72.94097900390625), FLOAT(-11.340999603271484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-18.236000061035156), FLOAT(81.68499755859375), FLOAT(-50.35198974609375), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40600), '<C1>Opa. Malz aê, gente. Isso foi só uma coisa que meu', INT(10), 'parça Simu-lador me mandou.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(1), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("PARTY_LOOK_POS", [FLOAT(-9.433998107910156), FLOAT(74.87899780273438), FLOAT(-24.15599822998047), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(16.316993713378906), FLOAT(82.88400268554688), FLOAT(-55.532989501953125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.2329999804496765), FLOAT(72.78097534179688), FLOAT(-12.194000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.9739990234375), FLOAT(81.73898315429688), FLOAT(-53.511993408203125), INT(20), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40601), '<C1>Tô sempre na correria, mas um "oi" rápido não', INT(10), 'vai arrancar pedaço. Heehee! ☆'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("PARTY_LOOK_POS", [FLOAT(4.157999038696289), FLOAT(74.87899780273438), FLOAT(-21.05999755859375), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-3.9689998626708984), FLOAT(82.27297973632812), FLOAT(-40.77899169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.5269999504089355), FLOAT(72.531982421875), FLOAT(-12.697998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.7220001220703125), FLOAT(82.99398803710938), FLOAT(-40.4429931640625), INT(20), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40602), '<C1>Peraí! Como vocês são tão fofinhos?!'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("PARTY_LOOK_POS", [FLOAT(-2.655999183654785), FLOAT(79.281982421875), FLOAT(-28.685997009277344), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.870998382568359), FLOAT(73.21298217773438), FLOAT(-14.058998107910156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.100997924804688), FLOAT(-59.33699035644531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.130000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.831998825073242), FLOAT(73.21298217773438), FLOAT(-13.993999481201172), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.100997924804688), FLOAT(-59.85699462890625), FLOAT(-0.0), INT(12), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.5)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40603), '<C1>Uma moleca quase adolescente e uma inteligentinha', INT(10), 'que é um neném? Ah, TEMOS que amar!'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0'])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-2.3269996643066406), FLOAT(73.3699951171875), FLOAT(-14.368999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.579998016357422), FLOAT(32.31098937988281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.290999412536621), FLOAT(73.35397338867188), FLOAT(-14.395000457763672), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.079998016357422), FLOAT(30.51099395751953), FLOAT(-0.0), INT(10), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40604), '<C1>Mais uma maid super-suave e um punk atrevido?', INT(10), 'Parece que tão TENTANDO me biscoitar!'])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("chr_face", [INT(3), '#E_A#M_2#B_0'])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.8479998111724854), FLOAT(73.333984375), FLOAT(-14.722000122070312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.26999998092651367), FLOAT(73.20797729492188), FLOAT(-15.909000396728516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9689998626708984), FLOAT(73.29898071289062), FLOAT(-14.786998748779297), INT(12), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40605), '<C1>E eu tô VIVEN-DO pela heroína sonsa e fofa e', INT(10), 'as manas mais velhas animadas!'])
    CallFunction("wait", [FLOAT(3.5)])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.858999252319336), FLOAT(73.40597534179688), FLOAT(-15.104000091552734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.354000091552734), FLOAT(64.94497680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.299999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.915999412536621), FLOAT(73.44497680664062), FLOAT(-14.991996765136719), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.073999404907227), FLOAT(63.30499267578125), FLOAT(-0.0), INT(12), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40606), '<C1>*gasp* A Espada da Beleza e um DILF de tapa-olho também?!', INT(10), 'A virilidade saltou PRA FORA!'])
    CallFunction("wait", [FLOAT(4.44999885559082)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-0.7899999618530273), FLOAT(73.54098510742188), FLOAT(-15.410999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(24.10199737548828), FLOAT(16.659996032714844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8659999370574951), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.941993713378906), FLOAT(22.05999755859375), FLOAT(-2.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0130000114440918), INT(12), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40607), '<C1>E por último, o "Spriggum", né? Você é um ícone,', INT(10), 'REAL oficial! ❤'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(0), '#E_N#M_2#B_0'])
    CallFunction("wait", [FLOAT(3.299999237060547)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(-3.314999580383301), FLOAT(73.78900146484375), FLOAT(-15.872997283935547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.963996887207031), FLOAT(160.91094970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.188999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.0), FLOAT(73.76699829101562), FLOAT(-15.768997192382812), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("PARTY_FACE", ['#E_8#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0><K>', 'Hum... Obrigada, eu acho?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0><KR>', 'Hum. Seu elogio me deixa honrado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(3), INT(2), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[4]#M_2#B_0><KR>', 'Gah! Dá pra não entrar na onda dela?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.1899999976158142), FLOAT(73.27999877929688), FLOAT(-14.299999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.035999298095703), FLOAT(-52.20899963378906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.11299991607666), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0>', 'Ela forçou a entrada nessa rede isolada, tudo', INT(10), 'enquanto escondia completamente seu ponto de acesso!'])
    CallFunction("PARTY_LOOK_POS", [FLOAT(-2.655999183654785), FLOAT(79.281982421875), FLOAT(-28.685997009277344), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', 'Só tem uma explicação, então... Você está com os', INT(10), 'sequestradores — um membro da Ouroboros!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.562999963760376), FLOAT(73.48898315429688), FLOAT(-15.28499984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.555999755859375), FLOAT(44.95098876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1009998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'Bah. Já tava na hora de você aparecer.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_M#M_2#B_0>', 'E é Spri-GGAN! Com "N"! Não sou nenhum', INT(10), 'chiclete doce pra ser mastigado e cuspido fora!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E[998[autoE8]]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E[998[autoE8]]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8550000190734863), FLOAT(74.19198608398438), FLOAT(-16.58099365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.4389996528625488), FLOAT(72.99600219726562), FLOAT(-14.045997619628906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.0899996757507324), FLOAT(74.35299682617188), FLOAT(-16.624000549316406), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40608), '<C1>Queee? Fala SÉRIO, cara. "Spriggum" é, tipo,', INT(10), 'outro nível de adorável.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40609), '<C1>Voltando ao assunto: por que vocês são tão tóxicos com o', INT(10), 'Bale-mano? Tipo, sim, ele é básico, mas tá tentando com', INT(10), 'o que tem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5469999313354492), FLOAT(78.79498291015625), FLOAT(-30.84600067138672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.323997497558594), FLOAT(152.19097900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.281999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.203994750976562), FLOAT(155.470947265625), FLOAT(-0.0), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40610), '<C1>Bom, tanto faz! Acho que eu mesma vou ter que', INT(10), 'começar esse trem do hype! ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.44999992847442627)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40611), '<C1><S4>BORAAA! <C6>Viés☆Confirmado</C>!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("sound_play_se", [INT(41173), FLOAT(2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41247), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41577), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42152), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(502), INT(62990), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.5469999313354492), FLOAT(78.29498291015625), FLOAT(-30.84600067138672), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.08199691772461), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(0.5), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("PARTY_FACE", ['#L_7#G[1]#M_2#B_0'])
    CallFunction("PARTY_LOOK_CHR", [INT(62990), FLOAT(0.5), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_battle_bgmset", [INT(11), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.5159997940063477), FLOAT(78.552001953125), FLOAT(-30.949996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.323997497558594), FLOAT(-178.16900634765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.3489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7379999160766602), FLOAT(78.12399291992188), FLOAT(-31.086997985839844), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.923995971679688), FLOAT(-168.8089599609375), FLOAT(-5.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.738998413085938), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(0.5), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_se", [INT(42152), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-0.7969999313354492), FLOAT(77.78298950195312), FLOAT(-30.83599853515625), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.923995971679688), FLOAT(-168.8089599609375), FLOAT(-5.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.937999725341797), INT(10), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_boss_name_visual", [INT(0), 'bvis3_m1007_c01', INT(0), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.7589998245239258), FLOAT(76.48797607421875), FLOAT(-30.27599334716797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.643997192382812), FLOAT(-177.40899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(20.89099884033203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(21.72699737548828), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("effect_stop", [INT(65535), INT(502), INT(0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[4]#M_2#B_0><K>', 'A-Algo parece diferente...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0><K>', 'A pressão espiritual dele aumentou drasticamente!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0><KR>', 'Hã?! Como isso aconteceu?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0><K>', 'O sistema não foi adulterado... Foram só as palavras', INT(10), 'dela que fizeram isso?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.0959997177124023), FLOAT(73.39199829101562), FLOAT(-14.953998565673828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.715999603271484), FLOAT(35.83099365234375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5119996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("PARTY_FACE", ['#E_6#M_2#B_0'])
    Command("Cmd_text_06", [INT(5), '<#E_6#M_2#B_0>', 'Não temos escolha. Cuidado com a voz dela, pessoal!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', 'É provável que seja algum tipo de habilidade sobrenatural,', INT(10), 'em vez de apenas um simples aprimoramento!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_6#M_2#B_0><KR>', 'Certo! Vou ficar segura e dar suporte!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.1589999198913574), FLOAT(73.50299072265625), FLOAT(-15.35799789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.355998992919922), FLOAT(-62.569000244140625), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2639999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-2.2799997329711914), FLOAT(76.5789794921875), FLOAT(-21.05999755859375), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E_6#M_2#B_0>', 'Tsc... Dê risada aí do alto enquanto ainda', INT(10), 'pode, madame!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-2.2799997329711914), FLOAT(76.5789794921875), FLOAT(-21.05999755859375), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#L_0#G[3]#M_2#B_0>', 'Não sei onde você tá na cadeia alimentar, mas vamos', INT(10), 'fazer você mostrar quem realmente é, garota misteriosa!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40612), '<C1>Snrk! Chora mais, Tiozão. ♪', INT(10), 'Agora vamo que vamo, Bale-mano☆DaHora! ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.5349998474121094), FLOAT(78.68099975585938), FLOAT(-30.837997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.483993530273438), FLOAT(-171.60894775390625), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.326999664306641), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.6899998188018799), FLOAT(77.0889892578125), FLOAT(-30.755996704101562), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.323997497558594), FLOAT(173.031005859375), FLOAT(5.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(16.599998474121094), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(2.5), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvBtlAttack7', INT(-1), INT(1)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41110), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_blur_attach_chr", [INT(62990), 'Head', INT(0), INT(0), INT(0), INT(150), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.7999999523162842), INT(0), INT(0), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), INT(0), FLOAT(0.5), FLOAT(0.7999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c603
    set_current_function("SB_02G_01_00_END")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_SB_02G_01_00', UNDEF(0x0), 'btl_SB_02G_01_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions SB_02G_01_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_SB_02G_01_00', 'btl_SB_02G_01_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c633
    set_current_function("SB_02G_01_01_MONS_DEAD")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'btl_attack8', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'Center_Point', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), 'JawA2', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), 'LeftWeaponA1', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), 'RightWeaponA1', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), 'RightArmorA_Top', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(15), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), 'Spine4', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(14), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(47), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(48), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions SB_02G_01_01_MONS_DEAD

    CallFunction("chr_set_rim_power", [INT(65534), INT(2), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(65534), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(65534), 'btl_attack8', FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(65534), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("wait_f", [INT(2)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2), 'Center_Point', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), 'JawA2', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), 'LeftWeaponA1', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), 'RightWeaponA1', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), FLOAT(-0.5), INT(0), INT(0), INT(0), INT(0), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), 'RightArmorA_Top', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(15), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.799999713897705), FLOAT(1.799999713897705), FLOAT(1.799999713897705), 'Spine4', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(14), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(INT(3), INT(256))])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", FLOAT(1.5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(22), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(65534), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_color", [INT(65534), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), FLOAT(0.19999998807907104), LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(30), INT(0)])
    CallFunction("chr_set_rim_power", [INT(65534), INT(1), LoadVar("VAR_0"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(65534), INT(3), INT(3), INT(3), LoadVar("VAR_0"), INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(47), INT(0)])
    CallFunction("chr_set_rim_power", [INT(65534), INT(0), FLOAT(0.19999998807907104), INT(2), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(19), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(65534), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), '', or1(INT(3), INT(256))])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(0.7999999523162842), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), FLOAT(1.1999998092651367), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(65534), INT(48), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(65534), FLOAT(0.09999999403953552), INT(0)])
    CallFunction("chr_set_alpha", [INT(65534), FLOAT(0.0), FLOAT(0.25), INT(3)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1ce0d
    set_current_function("SB_02G_01_01")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2010), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2630000114440918), UNDEF(0x0), FLOAT(77.56198120117188), UNDEF(0x0), FLOAT(-30.339996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.146995544433594), UNDEF(0x0), FLOAT(-172.302978515625), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.114999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_1502', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__022', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'battle/cr0000_30_3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/evcetc_044', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon1007_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(211), UNDEF(0x0), INT(191), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOff', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7899999618530273), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.30099868774414), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6699998378753662), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.77499771118164), UNDEF(0x0), FLOAT(187.199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.3639984130859375), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.119998931884766), UNDEF(0x0), FLOAT(176.24298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.252998352050781), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-4.053998947143555), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.055999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(4.019998550415039), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.09000015258789), UNDEF(0x0), FLOAT(185.3089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.368999481201172), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.148998260498047), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7259998321533203), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.865997314453125), UNDEF(0x0), FLOAT(188.55096435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.682999610900879), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.31399917602539), UNDEF(0x0), FLOAT(188.2139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(7.48499870300293), UNDEF(0x0), FLOAT(72.61798095703125), UNDEF(0x0), FLOAT(-29.16399383544922), UNDEF(0x0), FLOAT(328.388916015625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(-0.5219998359680176), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-32.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3959999084472656), UNDEF(0x0), FLOAT(76.19598388671875), UNDEF(0x0), FLOAT(-30.732994079589844), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.306999206542969), UNDEF(0x0), FLOAT(-167.02294921875), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.724998474121094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35290), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), 'SB_02G_01_01_MONS_DEAD', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.932999610900879), UNDEF(0x0), FLOAT(72.83697509765625), UNDEF(0x0), FLOAT(-14.032997131347656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.788999557495117), UNDEF(0x0), FLOAT(-85.15899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.733999252319336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), '*pant* *pant* Target neutralized!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'H-How do you like them apples?!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(149.7879638671875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7559998035430908), UNDEF(0x0), FLOAT(73.56698608398438), UNDEF(0x0), FLOAT(-15.544998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.7309999465942383), UNDEF(0x0), FLOAT(-43.03900146484375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5249998569488525), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8239998817443848), UNDEF(0x0), FLOAT(73.51199340820312), UNDEF(0x0), FLOAT(-15.441997528076172), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.370999336242676), UNDEF(0x0), FLOAT(-43.03900146484375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), 'Got her—right there!', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft03_04', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.13799995183944702), UNDEF(0x0), FLOAT(1.4879999160766602), UNDEF(0x0), FLOAT(0.7719998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41325), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41171), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.136999130249023), UNDEF(0x0), FLOAT(73.70199584960938), UNDEF(0x0), FLOAT(-27.659996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.012998580932617), UNDEF(0x0), FLOAT(74.26397705078125), UNDEF(0x0), FLOAT(-24.24799346923828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.560998916625977), UNDEF(0x0), FLOAT(74.0479736328125), UNDEF(0x0), FLOAT(-27.488998413085938), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(9996), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40613), UNDEF(0x0), '<C1>Wh-Whoa! Time out!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.4889984130859375), UNDEF(0x0), FLOAT(73.95498657226562), UNDEF(0x0), FLOAT(-29.112998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.330999374389648), UNDEF(0x0), FLOAT(120.4010009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.677999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.489999771118164), UNDEF(0x0), FLOAT(74.42999267578125), UNDEF(0x0), FLOAT(-29.133995056152344), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.090999603271484), UNDEF(0x0), FLOAT(129.56097412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.783998489379883), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'TestMonitorEffectMekakushi_A', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOn', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41445), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.483999252319336), UNDEF(0x0), FLOAT(74.8179931640625), UNDEF(0x0), FLOAT(-29.166000366210938), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0><K>', UNDEF(0x0), 'Is that...an orbal drone with a monitor attached?!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'A combat model, most likely—one equipped with', UNDEF(0x0), INT(10), UNDEF(0x0), 'special amplification functions!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.480998992919922), UNDEF(0x0), FLOAT(74.76300048828125), UNDEF(0x0), FLOAT(-29.183998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.388999938964844), UNDEF(0x0), FLOAT(171.08099365234375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.719999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.908998489379883), UNDEF(0x0), FLOAT(163.96099853515625), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.7899999618530273), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.30099868774414), UNDEF(0x0), FLOAT(149.7879638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6699998378753662), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.77499771118164), UNDEF(0x0), FLOAT(167.375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.3639984130859375), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.119998931884766), UNDEF(0x0), FLOAT(142.89794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.252998352050781), UNDEF(0x0), FLOAT(146.65496826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-4.053998947143555), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.055999755859375), UNDEF(0x0), FLOAT(146.65496826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(4.019998550415039), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.09000015258789), UNDEF(0x0), FLOAT(165.48394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.368999481201172), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-14.148998260498047), UNDEF(0x0), FLOAT(146.65496826171875), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7259998321533203), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-13.865997314453125), UNDEF(0x0), FLOAT(168.7259521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.682999610900879), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.31399917602539), UNDEF(0x0), FLOAT(168.38897705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[1,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Mystery Gal', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9#180w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40614), UNDEF(0x0), "<C1>Ugh, what's your damage? A girl can't do a little", UNDEF(0x0), INT(10), UNDEF(0x0), 'violence as a treat?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40615), UNDEF(0x0), '<C1>I was just trying to do some vibemaxxing for my video', UNDEF(0x0), INT(10), UNDEF(0x0), 'recording! Like, opps read the room challenge.', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_M#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaenomeri', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.510000228881836), UNDEF(0x0), FLOAT(74.79098510742188), UNDEF(0x0), FLOAT(-29.20099639892578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.028999328613281), UNDEF(0x0), FLOAT(148.92095947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8989996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2479991912841797), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[6,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMaenomeriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40616), UNDEF(0x0), '<C1>Also? Touching a streamer is a MAJOR no-go!', UNDEF(0x0), INT(10), UNDEF(0x0), 'What, your common sense dip out on you already,', UNDEF(0x0), INT(10), UNDEF(0x0), 'U N C?', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_K#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00400', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_K#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1029999852180481), UNDEF(0x0), FLOAT(73.30999755859375), UNDEF(0x0), FLOAT(-14.933998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.250999450683594), UNDEF(0x0), FLOAT(-75.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8849992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), 'Would you give that word a rest, already?! And just', UNDEF(0x0), INT(10), UNDEF(0x0), 'when did this turn into my fault...?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "D-Don't dwell on it, Van!", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9889998435974121), UNDEF(0x0), FLOAT(73.3289794921875), UNDEF(0x0), FLOAT(-13.588996887207031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.628999710083008), UNDEF(0x0), FLOAT(-55.438995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.184000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0460000038146973), UNDEF(0x0), FLOAT(73.32998657226562), UNDEF(0x0), FLOAT(-13.504997253417969), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.291999816894531), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.493999481201172), UNDEF(0x0), FLOAT(138.220947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.682999610900879), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(-15.31399917602539), UNDEF(0x0), FLOAT(160.25994873046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "(Old fart jokes aside, it sounds like she's being", UNDEF(0x0), INT(10), UNDEF(0x0), 'straight with us here.)', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '(She talks like your typical trend-chasing teen...', UNDEF(0x0), INT(10), UNDEF(0x0), 'Could she really be the same as them...?)', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.158998489379883), UNDEF(0x0), FLOAT(73.24398803710938), UNDEF(0x0), FLOAT(-15.5989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.068998336791992), UNDEF(0x0), FLOAT(42.800994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2849998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft02_2Loop', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41052), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "That's enough, whoever you are! We weren't the ones", UNDEF(0x0), INT(10), UNDEF(0x0), 'who picked this fight!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9489994049072266), UNDEF(0x0), FLOAT(73.39297485351562), UNDEF(0x0), FLOAT(-15.432998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.37099838256836), UNDEF(0x0), FLOAT(-5.518999099731445), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5729999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv31000', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'This may be virtual reality, but it still synchronizes', UNDEF(0x0), INT(10), UNDEF(0x0), 'with our physical bodies.', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41095), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'In that context, launching a one-sided assault as if it', UNDEF(0x0), INT(10), UNDEF(0x0), 'were only a game is rather unscrupulous, no?', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.602998733520508), UNDEF(0x0), FLOAT(74.78997802734375), UNDEF(0x0), FLOAT(-29.13599395751953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.330997467041016), UNDEF(0x0), FLOAT(116.80099487304688), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.339999198913574), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.553998947143555), UNDEF(0x0), FLOAT(74.79299926757812), UNDEF(0x0), FLOAT(-29.23199462890625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.090999603271484), UNDEF(0x0), FLOAT(121.32098388671875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[1,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianF', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40617), UNDEF(0x0), '<C1>Mm, yeah, ya got me there.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40618), UNDEF(0x0), "<C1>The thing is, though, I'm also doing this as a", UNDEF(0x0), INT(10), UNDEF(0x0), 'part-time gig for the prof.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40619), UNDEF(0x0), '<C1>So giving guardians like Balebro gigachad glow-ups is', UNDEF(0x0), INT(10), UNDEF(0x0), 'kiiinda my job.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.498998641967773), UNDEF(0x0), FLOAT(74.72998046875), UNDEF(0x0), FLOAT(-29.23699951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.370994567871094), UNDEF(0x0), FLOAT(164.3609619140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0009994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.89099884033203), UNDEF(0x0), FLOAT(157.80096435546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[111111110[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40620), UNDEF(0x0), "<C1>Newayz, I was only sliding in to say hi, so let's all just", UNDEF(0x0), INT(10), UNDEF(0x0), "be chill about it, 'kay? ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40621), UNDEF(0x0), '<C1>This Grim Garten here is a game board. One the', UNDEF(0x0), INT(10), UNDEF(0x0), "prof's giving a rave-worthy revamp.", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.524999618530273), UNDEF(0x0), FLOAT(74.82098388671875), UNDEF(0x0), FLOAT(-29.219993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.01099967956543), UNDEF(0x0), FLOAT(150.0009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2479991912841797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0719995498657227), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[4,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L[0]#G[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40622), UNDEF(0x0), '<C1>Question is: which one of us is gonna catch that dub?', UNDEF(0x0), INT(10), UNDEF(0x0), "Ouroboros' backstage crew? Or you guys? ♪", UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEv00405', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L[0]#l[0]#G[3]#g[3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.055999755859375), UNDEF(0x0), FLOAT(72.77297973632812), UNDEF(0x0), FLOAT(-15.805999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.508998870849609), UNDEF(0x0), FLOAT(-34.998992919921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.492996215820312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniEv00405End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'W-Wait, damn it!', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.505998611450195), UNDEF(0x0), FLOAT(74.4739990234375), UNDEF(0x0), FLOAT(-29.22100067138672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.53099822998047), UNDEF(0x0), FLOAT(147.08099365234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.491999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.927000045776367), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00415', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#G[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40623), UNDEF(0x0), '<C1>Laters, fam! Stay tuned for next time! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.458000183105469), UNDEF(0x0), FLOAT(73.80499267578125), UNDEF(0x0), FLOAT(-29.120994567871094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.1489992141723633), UNDEF(0x0), FLOAT(151.85595703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.688995361328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.76599884033203), UNDEF(0x0), INT(13), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40624), UNDEF(0x0), '<C1>Grim Garten, Second Domain: Limited liberation', UNDEF(0x0), INT(10), UNDEF(0x0), 'secured.', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02G_01_01

    CallFunction("EVENT_BEGIN", [INT(2010)])
    CallFunction("camera_lookat", [FLOAT(-0.2630000114440918), FLOAT(77.56198120117188), FLOAT(-30.339996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.146995544433594), FLOAT(-172.302978515625), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.114999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_1502'])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__022', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'battle/cr0000_30_3', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/evcetc_044', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/evcetc_045', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon1007_c01', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(191), or1(or1(INT(8), INT(16)), INT(2))])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOff'])
    CallFunction("chr_set_stealth", [INT(191), INT(1), INT(0), INT(0)])
    CallFunction("PARTY_SETARM", [INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("chr_face", [INT(0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(2), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("wait", [INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E[9]#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7899999618530273), FLOAT(72.0), FLOAT(-15.30099868774414), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.6699998378753662), FLOAT(72.0), FLOAT(-14.77499771118164), FLOAT(187.199951171875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.3639984130859375), FLOAT(72.0), FLOAT(-14.119998931884766), FLOAT(176.24298095703125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-0.009999997913837433), FLOAT(72.0), FLOAT(-13.252998352050781), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-4.053998947143555), FLOAT(72.0), FLOAT(-15.055999755859375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(4.019998550415039), FLOAT(72.0), FLOAT(-14.09000015258789), FLOAT(185.3089599609375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.368999481201172), FLOAT(72.0), FLOAT(-14.148998260498047), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7259998321533203), FLOAT(72.0), FLOAT(-13.865997314453125), FLOAT(188.55096435546875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.682999610900879), FLOAT(72.0), FLOAT(-15.31399917602539), FLOAT(188.2139892578125)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(7.48499870300293), FLOAT(72.61798095703125), FLOAT(-29.16399383544922), FLOAT(328.388916015625)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(-0.5219998359680176), FLOAT(72.0), FLOAT(-32.0), FLOAT(0.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(40501), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-0.3959999084472656), FLOAT(76.19598388671875), FLOAT(-30.732994079589844), INT(5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.306999206542969), FLOAT(-167.02294921875), FLOAT(-5.0), INT(5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.724998474121094), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35290)])
    Command("Cmd_system_03", [INT(40501), INT(0), 'SB_02G_01_01_MONS_DEAD'])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-1.932999610900879), FLOAT(72.83697509765625), FLOAT(-14.032997131347656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.788999557495117), FLOAT(-85.15899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.733999252319336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("chr_look_chr", [INT(2), INT(40501), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0><KR>', '*uf* *uf* Alvo neutralizado!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(10), INT(60), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(10), '<#E_6#M_2#B_0><K>', 'C-Como é que cê gosta disso?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(191), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(149.7879638671875), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(-60.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.7559998035430908), FLOAT(73.56698608398438), FLOAT(-15.544998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.7309999465942383), FLOAT(-43.03900146484375), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5249998569488525), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8239998817443848), FLOAT(73.51199340820312), FLOAT(-15.441997528076172), FLOAT(1.0), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.370999336242676), FLOAT(-43.03900146484375), FLOAT(5.0), FLOAT(1.0), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0479998588562012), FLOAT(1.0), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(1.0), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    Command("Cmd_text_06", [INT(0), '<#L_0#G[3]#M_2#B_0>', 'Peguei ela — bem ali!'])
    CallFunction("chr_wait_turn", [INT(0)])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.19999998807907104), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvCraft03_04', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(0), INT(3), INT(0)])
    CallFunction("CHR_PLAY_BTL_WAIT_ADD", [INT(0), FLOAT(0.19999998807907104), FLOAT(0.04999999701976776), INT(2)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(500), INT(0), FLOAT(0.13799995183944702), FLOAT(1.4879999160766602), FLOAT(0.7719998359680176), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("sound_play_se", [INT(41325), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41171), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.136999130249023), FLOAT(73.70199584960938), FLOAT(-27.659996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.012998580932617), FLOAT(74.26397705078125), FLOAT(-24.24799346923828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.560998916625977), FLOAT(74.0479736328125), FLOAT(-27.488998413085938), FLOAT(0.7999999523162842), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.5), FLOAT(0.0), INT(3)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(191), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWait', FLOAT(0.19999998807907104), INT(1)])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.5), FLOAT(0.19999998807907104)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(9996), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(191), FLOAT(0.0), FLOAT(1.3999996185302734), FLOAT(4.0), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_reset_flag", [INT(191), INT(2)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvOdoroki'])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(182), 'Voz'])
    Command("Cmd_text_06", [INT(182), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(40613), '<C1>O-Opa! Tempo!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(182), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.4889984130859375), FLOAT(73.95498657226562), FLOAT(-29.112998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.330999374389648), FLOAT(120.4010009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.677999496459961), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.489999771118164), FLOAT(74.42999267578125), FLOAT(-29.133995056152344), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.090999603271484), FLOAT(129.56097412109375), FLOAT(-0.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.783998489379883), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(191), INT(3), 'TestMonitorEffectMekakushi_A'])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOn'])
    CallFunction("chr_set_stealth", [INT(191), FLOAT(0.0), FLOAT(2.0), INT(0)])
    CallFunction("sound_play_se", [INT(41445), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvOdorokiEnd'])
    CallFunction("PARTY_LOOK_POS", [FLOAT(7.483999252319336), FLOAT(74.8179931640625), FLOAT(-29.166000366210938), FLOAT(0.2999999523162842), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0><K>', 'Isso é... um drone orbal com um monitor acoplado?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0><KR>', 'Um modelo de combate, provavelmente — equipado com', INT(10), 'funções especiais de amplificação!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(7.480998992919922), FLOAT(74.76300048828125), FLOAT(-29.183998107910156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.388999938964844), FLOAT(171.08099365234375), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.719999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.908998489379883), FLOAT(163.96099853515625), FLOAT(-2.0), INT(15), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.7899999618530273), FLOAT(72.0), FLOAT(-15.30099868774414), FLOAT(149.7879638671875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.6699998378753662), FLOAT(72.0), FLOAT(-14.77499771118164), FLOAT(167.375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.3639984130859375), FLOAT(72.0), FLOAT(-14.119998931884766), FLOAT(142.89794921875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-0.009999997913837433), FLOAT(72.0), FLOAT(-13.252998352050781), FLOAT(146.65496826171875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-4.053998947143555), FLOAT(72.0), FLOAT(-15.055999755859375), FLOAT(146.65496826171875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(4.019998550415039), FLOAT(72.0), FLOAT(-14.09000015258789), FLOAT(165.48394775390625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.368999481201172), FLOAT(72.0), FLOAT(-14.148998260498047), FLOAT(146.65496826171875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7259998321533203), FLOAT(72.0), FLOAT(-13.865997314453125), FLOAT(168.7259521484375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.682999610900879), FLOAT(72.0), FLOAT(-15.31399917602539), FLOAT(168.38897705078125)])
    CallFunction("chr_face", [INT(191), '#L[1,]#M_0#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(182), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvYareyare'])
    CallFunction("chr_set_display_name", [INT(182), 'Garota Misteriosa'])
    Command("Cmd_text_06", [INT(182), '<#E[9#180w8[autoE8]]#M_2#B_0>', INT(11), INT(40614), '<C1>Aff, qual é a tua? Uma garota não pode fazer um', INT(10), 'pouquinho de violência como mimo?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[7]#M_2#B_0>', INT(11), INT(40615), '<C1>Eu só tava tentando dar uma maximizada na vibe pra minha', INT(10), 'gravação de vídeo! Tipo, desafio dos inimigos se tocarem.'])
    CallFunction("wait", [FLOAT(2.6999998092651367)])
    CallFunction("chr_face", [INT(182), '#E_M#M_2#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvMaenomeri'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(7.510000228881836), FLOAT(74.79098510742188), FLOAT(-29.20099639892578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.028999328613281), FLOAT(148.92095947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8989996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2479991912841797), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(191), '#L[6,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvMaenomeriEnd'])
    Command("Cmd_text_06", [INT(182), '<#E[7]#M_2#B_0>', INT(11), INT(40616), '<C1>E outra? Tocar numa streamer é TOTALMENTE proibido!', INT(10), 'O quê, seu bom senso já te abandonou,', INT(10), 'T I O Z Ã O?'])
    CallFunction("wait", [FLOAT(3.299999237060547)])
    CallFunction("chr_face", [INT(182), '#E_K#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00400', FLOAT(0.5), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(182), INT(3), INT(0)])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(182), '#E_K#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_set_animeclip_speed", [INT(182), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.1029999852180481), FLOAT(73.30999755859375), FLOAT(-14.933998107910156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.250999450683594), FLOAT(-75.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8849992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(3.0)])
    CallFunction("chr_face", [INT(0), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait', INT(0)])
    CallFunction("EMO_AOZAME", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[4]#M_2#B_0>', 'Dá pra parar com essa palavra, já?! E quando foi', INT(10), 'que isso virou culpa minha...?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', 'N-Não liga pra isso, Van!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.9889998435974121), FLOAT(73.3289794921875), FLOAT(-13.588996887207031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.628999710083008), FLOAT(-55.438995361328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.184000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0460000038146973), FLOAT(73.32998657226562), FLOAT(-13.504997253417969), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.291999816894531), FLOAT(72.0), FLOAT(-15.493999481201172), FLOAT(138.220947265625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.682999610900879), FLOAT(72.0), FLOAT(-15.31399917602539), FLOAT(160.25994873046875)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0>', '(Piadas de velho à parte, parece que ela tá mandando', INT(10), 'o papo reto com a gente aqui.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', '(Ela fala igual a uma adolescente típica modinha...', INT(10), 'Será que ela é mesmo igual a eles...?)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-5.158998489379883), FLOAT(73.24398803710938), FLOAT(-15.5989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.068998336791992), FLOAT(42.800994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2849998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(191), FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvCraft02_2Loop', FLOAT(0.3999999761581421), FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41052), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0>', 'Já chega, quem quer que seja você! Não fomos nós', INT(10), 'que começamos essa briga!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.9489994049072266), FLOAT(73.39297485351562), FLOAT(-15.432998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.37099838256836), FLOAT(-5.518999099731445), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5729999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.19999998807907104), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEv31000', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', 'Isso pode ser realidade virtual, mas ainda sincroniza', INT(10), 'com nossos corpos físicos.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41095), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', 'Nesse contexto, lançar um ataque unilateral como se fosse', INT(10), 'apenas um jogo é bastante inescrupuloso, não?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.602998733520508), FLOAT(74.78997802734375), FLOAT(-29.13599395751953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.330997467041016), FLOAT(116.80099487304688), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.339999198913574), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.553998947143555), FLOAT(74.79299926757812), FLOAT(-29.23199462890625), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.090999603271484), FLOAT(121.32098388671875), FLOAT(2.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[1,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvSianF', INT(-1), INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E[9]#M_2#B_0>', INT(11), INT(40617), '<C1>Hm, é, cê me pegou nessa.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvSianFTeburi', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_2#B_0>', INT(11), INT(40618), '<C1>O lance é que eu também tô fazendo isso como um', INT(10), 'bico pro prof.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_0#B_0>', INT(11), INT(40619), '<C1>Então dar uns glow-ups de gigachad pra guardiões', INT(10), 'tipo o Bale-mano é meio que meu trabalho.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvSianFEnd', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(7.498998641967773), FLOAT(74.72998046875), FLOAT(-29.23699951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.370994567871094), FLOAT(164.3609619140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0009994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.89099884033203), FLOAT(157.80096435546875), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(191), '#L[2,]#M_0#B_0'])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.5), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWait'])
    CallFunction("CHR_HEAD_YES", [INT(182), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(182), '<#E[111111110[autoE0]]#M_0#B_0>', INT(11), INT(40620), '<C1>Enfim, eu só dei uma passada pra dar oi, então vamos', INT(10), 'todos ficar de boa, tá? ❤'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[1]#M_0#B_0>', INT(11), INT(40621), '<C1>Esse Grim Garten aqui é um tabuleiro. Um que o', INT(10), 'prof tá dando uma repaginada digna de festa.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosiRyote'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(7.524999618530273), FLOAT(74.82098388671875), FLOAT(-29.219993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.01099967956543), FLOAT(150.0009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2479991912841797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0719995498657227), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(191), '#L[4,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#L[0]#G[3]#M_0#B_0>', INT(11), INT(40622), '<C1>A questão é: qual de nós vai levar essa vitória?', INT(10), 'A equipe de bastidores da Ouroboros? Ou vocês? ♪'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(3), 'AniEv00405', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(182), '#L[0]#l[0]#G[3]#g[3]#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-1.055999755859375), FLOAT(72.77297973632812), FLOAT(-15.805999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.508998870849609), FLOAT(-34.998992919921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(18.492996215820312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(3), 'AniEv00405End', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosiRyoteEnd'])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[1]#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42038), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(504), INT(191), INT(0), INT(1), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(504), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(504), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(3), '<#E_6#M_2#B_0><K>', 'E-Espere, droga!'])
    CallFunction("wait_prompt", [])
    CallFunction("terminate", [INT(182), INT(2)])
    CallFunction("chr_stop_animeclip", [INT(182), INT(0), INT(1)])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.505998611450195), FLOAT(74.4739990234375), FLOAT(-29.22100067138672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.53099822998047), FLOAT(147.08099365234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.491999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.927000045776367), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00415', INT(-1), INT(1)])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(191), '#L[2,]#G[2,]#M_0#B_0'])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_0#B_0>', INT(11), INT(40623), '<C1>Fui, família! Fiquem ligados pra próxima! ☆'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42038), INT(1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(-2), INT(191), INT(0), INT(1), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(7.458000183105469), FLOAT(73.80499267578125), FLOAT(-29.120994567871094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.1489992141723633), FLOAT(151.85595703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(19.688995361328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(20.76599884033203), INT(13), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ERASE", [INT(191)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_set_display_name", [INT(191), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(191), '<#E_0#M_0#B_0>', INT(11), INT(40624), '<C1>Grim Garten, Segundo Domínio: Liberação limitada', INT(10), 'garantida.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(191), ''])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20b3b
    set_current_function("SB_02G_01_01_END")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5013), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_02G_01_01_END

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5013), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("set_flag", [INT(620)])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(1)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20c64
    set_current_function("FD_BOSS_IN_02")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6092), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_02

    CallFunction("EVENT_BEGIN", [INT(6092)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20c91
    set_current_function("FD_BOSS_IN_02_END")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(33509), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.41600000858306885), UNDEF(0x0), FLOAT(179.12896728515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(180.00396728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.41600000858306885), UNDEF(0x0), FLOAT(179.12896728515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(72.0), UNDEF(0x0), FLOAT(52.0), UNDEF(0x0), FLOAT(180.00396728515625), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_02_END

    CallFunction("flag", [INT(300)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33509)])
    JumpWhenFalse("Loc_177", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("camera_rotate", [FLOAT(-0.41600000858306885), FLOAT(179.12896728515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(72.0), FLOAT(52.0), FLOAT(180.00396728515625)])
    CallFunction("EVENT_END", [])
    JUMP('Loc_178')

    Label("Loc_177")

    CallFunction("camera_rotate", [FLOAT(-0.41600000858306885), FLOAT(179.12896728515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(72.0), FLOAT(52.0), FLOAT(180.00396728515625)])
    CallFunction("EVENT_END", [])

    Label("Loc_178")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20db2
    set_current_function("FD_BTL_02_00")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6004), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_00

    CallFunction("EVENT_BEGIN", [INT(6004)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20ddf
    set_current_function("FD_BTL_02_00_END")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_02_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions FD_BTL_02_00_END

    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_02_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20e0f
    set_current_function("FD_BTL_02_01")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6005), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_01

    CallFunction("EVENT_BEGIN", [INT(6005)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20e3c
    set_current_function("FD_BTL_02_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_01_END

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()