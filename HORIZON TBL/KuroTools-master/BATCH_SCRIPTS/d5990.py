from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5990",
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
	name= "CHR_SETARM",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SET_POS_REL",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "EMO_BIKKURI",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_MUKA",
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
	name= "FD_BOSS_IN_09",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BOSS_IN_09_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_09_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_09_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_09_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_09_01_END",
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
	name= "SB_09G_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_04_01_END",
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
	name= "btl_unlock_enemy_note_flag",
	input_args  = [UNDEF(0x2)],
	output_args = [],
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
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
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
	name= "chr_reset_light_rot",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_set_light_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(-1)],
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
	name= "chr_turn_to_fit_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(3)],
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
	name= "game_unlock_timely_words",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "map_change_env",
	input_args  = [UNDEF(0x1)],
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
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_reset_atomosphere_param",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_atomosphere_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_set_chr_text_color_rgb",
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
	name= "screen_transition_ar",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "trophy_unlock",
	input_args  = [UNDEF(0x1)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x233f8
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
#original file addr: 0x2340a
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
#original file addr: 0x23420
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
#original file addr: 0x23436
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
#original file addr: 0x23460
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
#original file addr: 0x2347b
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
#original file addr: 0x23496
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
#original file addr: 0x234bb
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
#original file addr: 0x234db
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
#original file addr: 0x23505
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
#original file addr: 0x23520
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
#original file addr: 0x23554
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
#original file addr: 0x2356a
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
#original file addr: 0x23585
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
#original file addr: 0x235a5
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
#original file addr: 0x235cf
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
#original file addr: 0x235e5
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
#original file addr: 0x2360a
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
#original file addr: 0x2362a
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
#original file addr: 0x23659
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
#original file addr: 0x23688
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
#original file addr: 0x236b7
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
#original file addr: 0x236dc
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
#original file addr: 0x23701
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
#original file addr: 0x2371c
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
#original file addr: 0x23741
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
#original file addr: 0x23766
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
#original file addr: 0x2377c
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
#original file addr: 0x23797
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
#original file addr: 0x237a4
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
#original file addr: 0x237c4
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
#original file addr: 0x237fd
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
#original file addr: 0x23818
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
#original file addr: 0x23838
    set_current_function("trophy_unlock")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions trophy_unlock

    Command("Cmd_unknown_3_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2384e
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
#original file addr: 0x23864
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
#original file addr: 0x23871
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
#original file addr: 0x23888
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
#original file addr: 0x2389e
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
#original file addr: 0x238b4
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
#original file addr: 0x238ca
    set_current_function("map_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_color

    Command("Cmd_map_0E", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x238f9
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
#original file addr: 0x23923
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
#original file addr: 0x23948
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
#original file addr: 0x23963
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
#original file addr: 0x2397e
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
#original file addr: 0x239a3
    set_current_function("map_set_atomosphere_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(61), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_atomosphere_param

    Command("Cmd_map_3D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239d2
    set_current_function("map_reset_atomosphere_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_reset_atomosphere_param

    Command("Cmd_map_3E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239ed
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
#original file addr: 0x23a08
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
#original file addr: 0x23a2d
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
#original file addr: 0x23a4d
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
#original file addr: 0x23a6d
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
#original file addr: 0x23a8d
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
#original file addr: 0x23ac6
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
#original file addr: 0x23ae1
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
#original file addr: 0x23b01
    set_current_function("chr_set_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_light_rot

    Command("Cmd_characters_63", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23b2b
    set_current_function("chr_reset_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_light_rot

    Command("Cmd_characters_64", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23b41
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
#original file addr: 0x23b66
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
#original file addr: 0x23b81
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
#original file addr: 0x23b97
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
#original file addr: 0x23bcb
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23c0a
    set_current_function("EMO_WBIKKURI")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WBIKKURI

    CallFunction("chr_show_emotion", [INT(30), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23c49
    set_current_function("EMO_MUKA")
    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(34), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_MUKA

    CallFunction("chr_show_emotion", [INT(34), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23c88
    set_current_function("chr_turn_to_fit_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(147), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_fit_chr

    Command("Cmd_characters_93", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23cb7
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
#original file addr: 0x23cd2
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
#original file addr: 0x23d10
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
#original file addr: 0x23d3f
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
#original file addr: 0x23d55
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
#original file addr: 0x23d75
    set_current_function("btl_unlock_enemy_note_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_unlock_enemy_note_flag

    Command("Cmd_btl_5E", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23d8b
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
#original file addr: 0x23daa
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
#original file addr: 0x23dd1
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
	id = 95,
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
#original file addr: 0x23e32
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
#original file addr: 0x23e4a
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
#original file addr: 0x23e6e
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
#original file addr: 0x23e7b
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
#original file addr: 0x23e88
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
#original file addr: 0x23ea8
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
#original file addr: 0x23ec3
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
#original file addr: 0x23ed0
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
#original file addr: 0x23ee6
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
#original file addr: 0x23efc
    set_current_function("mes_set_chr_text_color_rgb")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_chr_text_color_rgb

    Command("Cmd_text_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23f21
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
#original file addr: 0x23f46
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
#original file addr: 0x23f75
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
#original file addr: 0x23f9a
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
#original file addr: 0x23fe2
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
#original file addr: 0x24039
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
#original file addr: 0x24090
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
#original file addr: 0x240c4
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
#original file addr: 0x240ee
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
#original file addr: 0x24122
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
#original file addr: 0x2414c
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
#original file addr: 0x24167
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
#original file addr: 0x2418c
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
#original file addr: 0x241cc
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
#original file addr: 0x24200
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
#original file addr: 0x24216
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
#original file addr: 0x2423b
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
#original file addr: 0x24265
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
#original file addr: 0x2428f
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
#original file addr: 0x242cd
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
#original file addr: 0x24329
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
#original file addr: 0x2433f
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
#original file addr: 0x2435f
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
#original file addr: 0x2437a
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
#original file addr: 0x243b3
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
#original file addr: 0x243dd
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
#original file addr: 0x24402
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
#original file addr: 0x24481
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
#original file addr: 0x244ab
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
#original file addr: 0x244c1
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
#original file addr: 0x244e6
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
#original file addr: 0x244f3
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
#original file addr: 0x24509
    set_current_function("game_unlock_timely_words")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(42), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_unlock_timely_words

    Command("Cmd_Auto_Fix_28_42", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2451f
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
#original file addr: 0x2452c
    set_current_function("CROSS_FADE")
    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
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
#original file addr: 0x2456c
    set_current_function("DOF_ON")
    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 130,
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
#original file addr: 0x2461a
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
#original file addr: 0x24650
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
#original file addr: 0x24686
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
#original file addr: 0x2560f
    set_current_function("CHR_SHOW")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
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
#original file addr: 0x2564e
    set_current_function("CHR_ERASE")
    add_struct(
	id = 76,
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
#original file addr: 0x2568d
    set_current_function("CHR_SET_POS_REL")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions CHR_SET_POS_REL

    CallFunction("chr_move_to_chr_pos", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), INT(0), INT(0), INT(3)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25702
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25744
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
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
#original file addr: 0x2582f
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2585f
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x258a1
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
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
#original file addr: 0x259b2
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259d7
    set_current_function("MAPOBJ_ENABLE")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_ENABLE

    CallFunction("map_obj_reset_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x259fc
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 82,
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
#original file addr: 0x25a93
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 90,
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
#original file addr: 0x25b22
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 89,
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
#original file addr: 0x25ba2
    set_current_function("Init")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5990_0', UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d5990', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_45", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5990_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)

    Label("Loc_45")

    CallFunction("map_load_npc_table", ['t_npc_d5990'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c00
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(101), UNDEF(0x0), INT(2888), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("map_set_heal_obj", ['HealObj00', INT(101), INT(2888), INT(0)])

    Label("Loc_46")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25c6a
    set_current_function("OBJECT_setting")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33570), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33571), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33571), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33570), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33571), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33571), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'wait1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("MAPOBJ_DISABLE", ['EV_foothold_00'])
    CallFunction("MAPOBJ_DISABLE", ['EV_monitor_00'])
    CallFunction("MAPOBJ_DISABLE", ['EV_display_00'])
    CallFunction("MAPOBJ_DISABLE", ['EV_foothold_01'])
    CallFunction("MAPOBJ_DISABLE", ['EV_monitor_01'])
    CallFunction("MAPOBJ_DISABLE", ['EV_display_01'])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_47", LoadResult(0))
    CallFunction("flag", [INT(33570)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33571)])
    JumpWhenFalse("Loc_48", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("MAPOBJ_ENABLE", ['EV_foothold_00'])
    CallFunction("MAPOBJ_ENABLE", ['EV_monitor_00'])
    CallFunction("MAPOBJ_ENABLE", ['EV_display_00'])
    CallFunction("map_obj_play_animeclip", ['EV_foothold_00', 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_00', 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_display_00', 'wait1', FLOAT(0.0), INT(1), INT(0)])

    Label("Loc_48")

    CallFunction("flag", [INT(33571)])
    JumpWhenFalse("Loc_47", LoadResult(0))
    CallFunction("MAPOBJ_ENABLE", ['EV_foothold_01'])
    CallFunction("MAPOBJ_ENABLE", ['EV_monitor_01'])
    CallFunction("MAPOBJ_ENABLE", ['EV_display_01'])
    CallFunction("map_obj_play_animeclip", ['EV_foothold_01', 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_01', 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'wait1', FLOAT(0.0), INT(1), INT(0)])

    Label("Loc_47")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x25eea
    set_current_function("SB_09G_04_00")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(2072), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.174999237060547), UNDEF(0x0), FLOAT(300.6329345703125), UNDEF(0x0), FLOAT(14.895000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.256999969482422), UNDEF(0x0), FLOAT(300.5869140625), UNDEF(0x0), FLOAT(11.893997192382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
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
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_044', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3grim__090', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/evmon2018_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboard', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[1]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL00', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-16.048995971679688), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(16.048995971679688), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-19.27399444580078), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(17.159996032714844), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-16.13299560546875), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(17.62999725341797), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-17.172996520996094), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(19.453994750976562), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-15.05099868774414), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(18.315994262695312), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-17.333999633789062), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(18.02399444580078), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-18.449996948242188), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(15.479999542236328), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-17.951995849609375), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(16.99799346923828), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-19.65099334716797), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(15.507999420166016), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-17.28699493408203), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(15.785999298095703), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-18.972999572753906), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(18.566993713378906), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(8.083999633789062), UNDEF(0x0), FLOAT(300.0299072265625), UNDEF(0x0), FLOAT(-8.083999633789062), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(7.10999870300293), UNDEF(0x0), FLOAT(326.1279296875), UNDEF(0x0), FLOAT(-43.618988037109375), UNDEF(0x0), FLOAT(349.2369384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.639999389648438), UNDEF(0x0), FLOAT(301.2469482421875), UNDEF(0x0), FLOAT(14.715999603271484), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.660999298095703), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(14.660999298095703), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-17.20800018310547), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(15.093997955322266), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.062999725341797), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(15.55999755859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.976997375488281), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(17.25799560546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-13.711997985839844), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(16.977996826171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-15.32699966430664), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(16.016998291015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-16.503997802734375), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(13.534000396728516), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-15.872997283935547), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(14.918998718261719), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-17.805999755859375), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(13.66299819946289), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-15.427997589111328), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(13.926998138427734), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-16.81299591064453), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(16.40599822998047), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35990), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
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
	array2 = [FLOAT(29.021995544433594), UNDEF(0x0), FLOAT(312.7030029296875), UNDEF(0x0), FLOAT(-29.092994689941406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.708999633789062), UNDEF(0x0), FLOAT(111.56097412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.593994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.11199951171875), UNDEF(0x0), FLOAT(311.85791015625), UNDEF(0x0), FLOAT(-29.361000061035156), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.108993530273438), UNDEF(0x0), FLOAT(113.68099975585938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.51799011230469), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.431999206542969), UNDEF(0x0), FLOAT(303.199951171875), UNDEF(0x0), FLOAT(-10.759998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.28799819946289), UNDEF(0x0), FLOAT(132.7669677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.85799789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.930000305175781), UNDEF(0x0), FLOAT(302.6549072265625), UNDEF(0x0), FLOAT(-10.022998809814453), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.327999114990234), UNDEF(0x0), FLOAT(131.32696533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.241996765136719), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5222), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.298999786376953), UNDEF(0x0), FLOAT(301.43994140625), UNDEF(0x0), FLOAT(-8.285999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.071998596191406), UNDEF(0x0), FLOAT(37.239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.872999906539917), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.191993713378906), UNDEF(0x0), FLOAT(25.040000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[1]#M_4#B_0#S[1]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41088), UNDEF(0x0), '<S5>Hahaha! Excellent! Excellent!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7#130w6[autoE6]]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41089), UNDEF(0x0), 'At last! The chest that the Marduk Company—or', UNDEF(0x0), INT(10), UNDEF(0x0), 'should I say, the chest that the Five Houses of Valis', UNDEF(0x0), INT(10), UNDEF(0x0), 'preserved!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41090), UNDEF(0x0), "Modeled after the Goddess' treasure, it may well", UNDEF(0x0), INT(10), UNDEF(0x0), 'prove the sole gratifier of my thirst for knowledge,', UNDEF(0x0), INT(10), UNDEF(0x0), "my inquisitive mind...my very raison d'être!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.977998733520508), UNDEF(0x0), FLOAT(301.489013671875), UNDEF(0x0), FLOAT(-8.178997039794922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.511993408203125), UNDEF(0x0), FLOAT(-164.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.054999351501465), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.217998504638672), UNDEF(0x0), FLOAT(301.31494140625), UNDEF(0x0), FLOAT(-8.28799819946289), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.23199462890625), UNDEF(0x0), FLOAT(-174.51995849609375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5920000076293945), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41091), UNDEF(0x0), 'Roughly two-thousand hours now... No matter how', UNDEF(0x0), INT(10), UNDEF(0x0), 'nigh-infinite the time perceived, cerebrophysiology', UNDEF(0x0), INT(10), UNDEF(0x0), 'has its limits...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[1]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41092), UNDEF(0x0), 'Even still, usurping this castle has allowed me to', UNDEF(0x0), INT(10), UNDEF(0x0), 'throw myself into research like never before in all', UNDEF(0x0), INT(10), UNDEF(0x0), 'my life!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.270000457763672), UNDEF(0x0), FLOAT(301.4039306640625), UNDEF(0x0), FLOAT(-8.2239990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-29.711997985839844), UNDEF(0x0), FLOAT(-111.83999633789062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9119999408721924), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.284000396728516), UNDEF(0x0), FLOAT(301.4429931640625), UNDEF(0x0), FLOAT(-8.299999237060547), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.031997680664062), UNDEF(0x0), FLOAT(-118.07998657226562), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7109999656677246), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardKeep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41093), UNDEF(0x0), '<W800>Ah, I stand corrected... Even this does not compare', UNDEF(0x0), INT(10), UNDEF(0x0), 'to those wondrous days I spent under his tutelage...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#50s1#170w#70s4]#G[#50s3]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41094), UNDEF(0x0), '<W900>...Were they but a dream? <w1900><W1000>No, they most definitively,', UNDEF(0x0), INT(10), UNDEF(0x0), 'unequivocally were not!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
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
	array2 = [FLOAT(8.507999420166016), UNDEF(0x0), FLOAT(301.635009765625), UNDEF(0x0), FLOAT(-8.483997344970703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.813999176025391), UNDEF(0x0), FLOAT(300.0830078125), UNDEF(0x0), FLOAT(-5.789999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.507999420166016), UNDEF(0x0), FLOAT(301.261962890625), UNDEF(0x0), FLOAT(-8.497997283935547), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.512998580932617), UNDEF(0x0), FLOAT(300.0819091796875), UNDEF(0x0), FLOAT(-4.415998458862305), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.199996948242188), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-1.8819999694824219), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.8409996032714844), UNDEF(0x0), FLOAT(135.0059814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.979000091552734), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.6919994354248047), UNDEF(0x0), FLOAT(135.01495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.1379995346069336), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.5109996795654297), UNDEF(0x0), FLOAT(135.00799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-3.870999336242676), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(6.132999420166016), UNDEF(0x0), FLOAT(135.01397705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-2.0029993057250977), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(5.07499885559082), UNDEF(0x0), FLOAT(135.00799560546875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-3.7899999618530273), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(4.628999710083008), UNDEF(0x0), FLOAT(135.0169677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-4.908998489379883), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.744999885559082), UNDEF(0x0), FLOAT(135.0169677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-4.236000061035156), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.429999351501465), UNDEF(0x0), FLOAT(135.010986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-6.411998748779297), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(2.0829992294311523), UNDEF(0x0), FLOAT(135.01397705078125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-3.1499996185302734), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.6479997634887695), UNDEF(0x0), FLOAT(135.01995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-5.507999420166016), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(4.990999221801758), UNDEF(0x0), FLOAT(135.01495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboard', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41095), UNDEF(0x0), 'I am, by all rights, far worthier to serve my illustrious', UNDEF(0x0), INT(10), UNDEF(0x0), "mentor than those three so-called 'leading' disciples!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41096), UNDEF(0x0), 'And now, by demystifying this inscrutable data, I', UNDEF(0x0), INT(10), UNDEF(0x0), 'shall prove that demonstrable fact once and for all!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), "Renne's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41097), UNDEF(0x0), 'Well, well... This research of yours is more intriguing', UNDEF(0x0), INT(10), UNDEF(0x0), 'than I took it for.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.682999849319458), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.7079999446868896), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.9659996032714844), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.23799997568130493), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.2899999618530273), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.13999998569488525), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.6659998893737793), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.7039999961853027), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.372999668121338), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.04500000178813934), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.8039999008178711), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.2829999923706055), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.8789997100830078), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.677999496459961), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.0989999771118164), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.4079999923706055), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-1.4670000076293945), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.115999698638916), UNDEF(0x0), FLOAT(300.868896484375), UNDEF(0x0), FLOAT(-1.119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4809999465942383), UNDEF(0x0), FLOAT(-44.584991455078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0479998588562012), UNDEF(0x0), FLOAT(300.868896484375), UNDEF(0x0), FLOAT(-1.185999870300293), UNDEF(0x0), INT(35), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[4]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41098), UNDEF(0x0), 'Oh, without question! It has me so short on hands,', UNDEF(0x0), INT(10), UNDEF(0x0), "I'd welcome one from whatever the cat drags in!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[#50s3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41099), UNDEF(0x0), 'Just a single step further, however, and my analysis', UNDEF(0x0), INT(10), UNDEF(0x0), 'will reach fruition...<w3100><W800>whereupon you, <W650>in particular,', UNDEF(0x0), INT(10), UNDEF(0x0), '<W500>shall...', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L[#25s7]#G[#25s7]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L[#25s7]#G[#25s7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardKeep', UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42160), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(271.323974609375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.036998748779297), UNDEF(0x0), FLOAT(301.5599365234375), UNDEF(0x0), FLOAT(-8.039997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.918998718261719), UNDEF(0x0), FLOAT(90.65499877929688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1609997749328613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6989998817443848), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.7400000095367432), UNDEF(0x0), FLOAT(134.82098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.053999900817871), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.2329999804496765), UNDEF(0x0), FLOAT(134.4010009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.315999984741211), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0), FLOAT(134.51995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.6659998893737793), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(134.99298095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.7039999961853027), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.372999668121338), UNDEF(0x0), FLOAT(134.23797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.09000000357627869), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(135.60498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.4069995880126953), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.8489999771118164), UNDEF(0x0), FLOAT(134.98394775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(135.615966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.677999496459961), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(134.33099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.0989999771118164), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.4029998779296875), UNDEF(0x0), FLOAT(135.0469970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-1.4670000076293945), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(134.6259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[7]#M[2+7]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41100), UNDEF(0x0), 'Eh?', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1809999942779541), UNDEF(0x0), FLOAT(301.114990234375), UNDEF(0x0), FLOAT(-0.6549999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.398998260498047), UNDEF(0x0), FLOAT(-28.86499786376953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.487998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.18599998950958252), UNDEF(0x0), FLOAT(301.053955078125), UNDEF(0x0), FLOAT(-0.6459999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.172998428344727), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[7]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41101), UNDEF(0x0), 'Wh-Wh-Wha...', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41102), UNDEF(0x0), '<S5>How did all of YOU get in here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.29600000381469727), UNDEF(0x0), FLOAT(301.4439697265625), UNDEF(0x0), FLOAT(-1.001999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.798999786376953), UNDEF(0x0), FLOAT(22.334999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8239998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41103), UNDEF(0x0), "Don't see what the fuss is about. You set up the", UNDEF(0x0), INT(10), UNDEF(0x0), "goalposts, and we cleared 'em.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[0]#e[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41104), UNDEF(0x0), "Long time no see, Professor. It seems we've narrowly", UNDEF(0x0), INT(10), UNDEF(0x0), 'missed each other until now.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.03799819946289), UNDEF(0x0), FLOAT(301.56689453125), UNDEF(0x0), FLOAT(-8.000999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.878997802734375), UNDEF(0x0), FLOAT(73.77499389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.184999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.056999206542969), UNDEF(0x0), FLOAT(301.56494140625), UNDEF(0x0), FLOAT(-8.062000274658203), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(135.615966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.677999496459961), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(134.33099365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-1.4670000076293945), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(134.6259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[2]#M_0#B_0#S_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41105), UNDEF(0x0), '<W600>Y-Yes, quite... Ever since the latest turmoil in', UNDEF(0x0), INT(10), UNDEF(0x0), 'Crossbell, as I recall.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[4#410w0]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41106), UNDEF(0x0), 'Mm... And the younger of the twins is here as well?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Finally feeling inclined to assist in my inquiry, are we?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4549999237060547), UNDEF(0x0), FLOAT(301.3309326171875), UNDEF(0x0), FLOAT(1.0639996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.76099967956543), UNDEF(0x0), FLOAT(-32.06498718261719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41107), UNDEF(0x0), "As if. How many times do I have to say 'no' before", UNDEF(0x0), INT(10), UNDEF(0x0), 'you quit bugging me about it?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-14), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41108), UNDEF(0x0), 'Guh... Then what reason, pray tell, have you to—', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.21099853515625), UNDEF(0x0), FLOAT(301.5269775390625), UNDEF(0x0), FLOAT(-8.191997528076172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.120998382568359), UNDEF(0x0), FLOAT(128.9749755859375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41109), UNDEF(0x0), '<S4>W-Wait! Answer the original question! Just HOW', UNDEF(0x0), INT(10), UNDEF(0x0), 'did you find your way into this place?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[1#230w7]#G[3]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41110), UNDEF(0x0), 'By no possible means could you have penetrated the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Dazh-Kurdalegon—my unassailable data barrier!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4929999113082886), UNDEF(0x0), FLOAT(301.2979736328125), UNDEF(0x0), FLOAT(-0.39800000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.040998458862305), UNDEF(0x0), FLOAT(24.415000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.731999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.6019999980926514), UNDEF(0x0), FLOAT(301.2989501953125), UNDEF(0x0), FLOAT(-0.3489999771118164), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41111), UNDEF(0x0), 'On the contrary, we broke through it perfectly fine', UNDEF(0x0), INT(10), UNDEF(0x0), "with the foundation's help.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41112), UNDEF(0x0), 'Well, that and the key your underling gave us.', UNDEF(0x0), INT(10), UNDEF(0x0), '...Wait, crap. Were we keeping that off the record?', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.59999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[998[autoE8]]#M_A#B[03]', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.479999542236328), UNDEF(0x0), FLOAT(301.5059814453125), UNDEF(0x0), FLOAT(-7.568998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.800998687744141), UNDEF(0x0), FLOAT(-60.345001220703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9639997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[7]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41113), UNDEF(0x0), "'Underling'...? You can't mean Simeon?! Granted, his", UNDEF(0x0), INT(10), UNDEF(0x0), 'abilities would, in theory, make analysis feasible...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.781000137329102), UNDEF(0x0), FLOAT(301.48095703125), UNDEF(0x0), FLOAT(-8.084999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.800998687744141), UNDEF(0x0), FLOAT(143.094970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0909996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[1#330w7[autoL7]]#G[4]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41114), UNDEF(0x0), "Oh, as though any of that even matters! Don't I have", UNDEF(0x0), INT(10), UNDEF(0x0), 'enough personality defects to suffer in Harwood?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41115), UNDEF(0x0), 'What miserable excuse of a subordinate would permit', UNDEF(0x0), INT(10), UNDEF(0x0), 'you to obstruct me—his SUPERIOR—whilst I am', UNDEF(0x0), INT(10), UNDEF(0x0), 'engaged in my work?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9159998893737793), UNDEF(0x0), FLOAT(301.4559326171875), UNDEF(0x0), FLOAT(0.2799999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.840999603271484), UNDEF(0x0), FLOAT(-49.024993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5309996604919434), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9679999351501465), UNDEF(0x0), FLOAT(301.4569091796875), UNDEF(0x0), FLOAT(0.3399999141693115), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41116), UNDEF(0x0), 'Such acts are precisely what Enforcers are apt to do,', UNDEF(0x0), INT(10), UNDEF(0x0), "from what we've gathered.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41117), UNDEF(0x0), "Besides, you're the one who went all-in revamping", UNDEF(0x0), INT(10), UNDEF(0x0), 'this into one giant game, gramps.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41118), UNDEF(0x0), 'In what world, real or virtual, is making it unwinnable', UNDEF(0x0), INT(10), UNDEF(0x0), 'at the last second gonna fly?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7829999923706055), UNDEF(0x0), FLOAT(301.64892578125), UNDEF(0x0), FLOAT(1.3220000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.159000396728516), UNDEF(0x0), FLOAT(-10.664997100830078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0349998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7829999923706055), UNDEF(0x0), FLOAT(301.636962890625), UNDEF(0x0), FLOAT(1.3249998092651367), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2109999656677246), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41119), UNDEF(0x0), 'A salient point, F. Novartis.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41120), UNDEF(0x0), 'Perhaps you could stand to learn a lesson or two on', UNDEF(0x0), INT(10), UNDEF(0x0), 'integrity from the late saintess.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.8489990234375), UNDEF(0x0), FLOAT(301.48291015625), UNDEF(0x0), FLOAT(-7.993000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.800998687744141), UNDEF(0x0), FLOAT(125.57498168945312), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9849998950958252), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.819999694824219), UNDEF(0x0), FLOAT(301.4859619140625), UNDEF(0x0), FLOAT(-8.03499984741211), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.640998840332031), UNDEF(0x0), FLOAT(122.45498657226562), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41121), UNDEF(0x0), "S-Still your tongue! I'd have thought losing your", UNDEF(0x0), INT(10), UNDEF(0x0), 'Stigma would dullen your bite!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_4#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41122), UNDEF(0x0), "And yet, you and all those blasted pupils you've reared", UNDEF(0x0), INT(10), UNDEF(0x0), 'have done nothing but hinder our schemes both near', UNDEF(0x0), INT(10), UNDEF(0x0), 'and far!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41123), UNDEF(0x0), 'What can I say? Master Bergard always delivers.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.479999542236328), UNDEF(0x0), FLOAT(301.3189697265625), UNDEF(0x0), FLOAT(-0.7630000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2789993286132812), UNDEF(0x0), FLOAT(-139.18499755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8509998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.4200000762939453), UNDEF(0x0), FLOAT(301.3218994140625), UNDEF(0x0), FLOAT(-0.8149998188018799), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41124), UNDEF(0x0), 'His disciple in Class VII is pretty incredible, too,', UNDEF(0x0), INT(10), UNDEF(0x0), 'I hear!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41125), UNDEF(0x0), "He's even said to have a distant connection to", UNDEF(0x0), INT(10), UNDEF(0x0), 'the Kruga!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(229.04595947265625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(224.60699462890625), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(37.21699523925781), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(67.64599609375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41126), UNDEF(0x0), "You don't say... This is the church's Eighth", UNDEF(0x0), INT(10), UNDEF(0x0), "Dominion we're talking about, right?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41127), UNDEF(0x0), "If he's a friend of Rean's, that sparks my curiosity all", UNDEF(0x0), INT(10), UNDEF(0x0), 'the more.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3359999656677246), UNDEF(0x0), FLOAT(301.35693359375), UNDEF(0x0), FLOAT(-0.5779998302459717), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3799999952316284), UNDEF(0x0), FLOAT(301.4840087890625), UNDEF(0x0), FLOAT(-2.6009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10999998450279236), UNDEF(0x0), FLOAT(301.31591796875), UNDEF(0x0), FLOAT(-0.5920000076293945), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[110[autoE0]]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41128), UNDEF(0x0), 'I had the pleasure of meeting him once. For someone', UNDEF(0x0), INT(10), UNDEF(0x0), "younger than I, he's quite composed and mature.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41129), UNDEF(0x0), 'Heehee. And more proactive about working with the', UNDEF(0x0), INT(10), UNDEF(0x0), 'guild than his fellow Dominions, by the sound of it.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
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
	array2 = [FLOAT(2.0920000076293945), UNDEF(0x0), FLOAT(301.4439697265625), UNDEF(0x0), FLOAT(-2.3409996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.120998382568359), UNDEF(0x0), FLOAT(133.4549560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7649993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1359996795654297), UNDEF(0x0), FLOAT(301.44189453125), UNDEF(0x0), FLOAT(-2.2950000762939453), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_4#G[6]#M[F]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41130), UNDEF(0x0), 'Is there not a shred of urgency amongst you?!', UNDEF(0x0), INT(10), UNDEF(0x0), 'This is no place for your placid chatter!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7739999294281006), UNDEF(0x0), FLOAT(301.552978515625), UNDEF(0x0), FLOAT(-0.7730000019073486), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.800998687744141), UNDEF(0x0), FLOAT(-23.06499481201172), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9839999675750732), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.053999900817871), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.2329999804496765), UNDEF(0x0), FLOAT(129.94696044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.4069995880126953), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.8489999771118164), UNDEF(0x0), FLOAT(123.91497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(133.20098876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.677999496459961), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(116.260986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.0989999771118164), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.4029998779296875), UNDEF(0x0), FLOAT(129.8509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_J#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41131), UNDEF(0x0), "Oh, yeah? Then how's about you put a sock in it", UNDEF(0x0), INT(10), UNDEF(0x0), 'yourself and let us get on with the final boss fight?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41132), UNDEF(0x0), 'Rrgh...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3969998359680176), UNDEF(0x0), FLOAT(301.385009765625), UNDEF(0x0), FLOAT(-1.8550000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.078998565673828), UNDEF(0x0), FLOAT(-84.02499389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2989997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41133), UNDEF(0x0), "Truth be told, the stuff you're looking into takes a", UNDEF(0x0), INT(10), UNDEF(0x0), 'back seat for us.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41134), UNDEF(0x0), "Still, we're here on a mission: and that's returning the", UNDEF(0x0), INT(10), UNDEF(0x0), 'property you stole to its rightful owners!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7149999141693115), UNDEF(0x0), FLOAT(301.3800048828125), UNDEF(0x0), FLOAT(1.6319999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.041000366210938), UNDEF(0x0), FLOAT(-16.024993896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0369997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41135), UNDEF(0x0), 'I have to wonder what you could want out of data', UNDEF(0x0), INT(10), UNDEF(0x0), "that's no more analyzable than an artifact...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41136), UNDEF(0x0), 'But we can ascertain the rights and wrongs of your', UNDEF(0x0), INT(10), UNDEF(0x0), 'intentions after our 4SPG is complete.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(301.4139404296875), UNDEF(0x0), FLOAT(0.8639998435974121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.041000366210938), UNDEF(0x0), FLOAT(-67.2249755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9889998435974121), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41137), UNDEF(0x0), 'Crisis management intervention may be warranted,', UNDEF(0x0), INT(10), UNDEF(0x0), 'should they happen to involve forbidden technology.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.730998992919922), UNDEF(0x0), FLOAT(301.510986328125), UNDEF(0x0), FLOAT(-7.9889984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.440999984741211), UNDEF(0x0), FLOAT(-139.06500244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8019998073577881), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.760000228881836), UNDEF(0x0), FLOAT(301.511962890625), UNDEF(0x0), FLOAT(-8.014999389648438), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#30sK]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41138), UNDEF(0x0), '<W500>...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#20s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.016998291015625), UNDEF(0x0), FLOAT(301.5809326171875), UNDEF(0x0), FLOAT(-8.009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.5989990234375), UNDEF(0x0), FLOAT(165.3349609375), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8959999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.018997192382812), UNDEF(0x0), FLOAT(301.5509033203125), UNDEF(0x0), FLOAT(-8.016998291015625), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.638999938964844), UNDEF(0x0), FLOAT(155.13494873046875), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.375), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5002), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-14), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41139), UNDEF(0x0), 'Heh heh heh heh... Such as nuclear weaponry, for', UNDEF(0x0), INT(10), UNDEF(0x0), 'example?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3#420w#40sK]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41140), UNDEF(0x0), "I'm not especially selective when it comes to", UNDEF(0x0), INT(10), UNDEF(0x0), 'technology, but neither do I hold much zeal', UNDEF(0x0), INT(10), UNDEF(0x0), 'for their practical applications.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41141), UNDEF(0x0), "You don't...?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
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
	array2 = [FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(301.3389892578125), UNDEF(0x0), FLOAT(-0.6189999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19099998474121094), UNDEF(0x0), FLOAT(301.4869384765625), UNDEF(0x0), FLOAT(-2.545999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(301.2958984375), UNDEF(0x0), FLOAT(-0.6489999294281006), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2329999804496765), UNDEF(0x0), FLOAT(301.5050048828125), UNDEF(0x0), FLOAT(-2.594999313354492), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41142), UNDEF(0x0), 'That may be so... Supposedly, he lost all interest in', UNDEF(0x0), INT(10), UNDEF(0x0), 'nuclear devices after successfully replicating one.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41143), UNDEF(0x0), 'Indeed... The man may be twisted, but as a scientist,', UNDEF(0x0), INT(10), UNDEF(0x0), "he's hardly what I'd consider complicated.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41144), UNDEF(0x0), "No matter the technology, he's quick to patronizingly", UNDEF(0x0), INT(10), UNDEF(0x0), 'analyze, improve upon, and abandon it, in that order.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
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
	array2 = [FLOAT(-1.4709997177124023), UNDEF(0x0), FLOAT(301.333984375), UNDEF(0x0), FLOAT(1.0169997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.680999755859375), UNDEF(0x0), FLOAT(-61.82499694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8949999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8809995651245117), UNDEF(0x0), FLOAT(-71.54498291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41145), UNDEF(0x0), 'Sounds like second nature for a criminal big shot.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Though it does come off as pretty unambitious.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41146), UNDEF(0x0), 'Feels to me like he shares that in common with those', UNDEF(0x0), INT(10), UNDEF(0x0), 'three famous discipl—', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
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
	array2 = [FLOAT(7.968999862670898), UNDEF(0x0), FLOAT(301.5489501953125), UNDEF(0x0), FLOAT(-7.980998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.441997528076172), UNDEF(0x0), FLOAT(301.5579833984375), UNDEF(0x0), FLOAT(-7.518999099731445), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.01199722290039), UNDEF(0x0), FLOAT(301.5489501953125), UNDEF(0x0), FLOAT(-8.020999908447266), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[D]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[D]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41147), UNDEF(0x0), "<W400>Rrgh... Don't...you...", UNDEF(0x0), INT(10), UNDEF(0x0), '<w1800><W1000><S5>DARE lump me in with their lot!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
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
	array2 = [FLOAT(7.822999954223633), UNDEF(0x0), FLOAT(301.4669189453125), UNDEF(0x0), FLOAT(-7.977998733520508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.607999801635742), UNDEF(0x0), FLOAT(133.38397216796875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4909999370574951), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.802999496459961), UNDEF(0x0), FLOAT(301.4989013671875), UNDEF(0x0), FLOAT(-8.076000213623047), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.041000366210938), UNDEF(0x0), FLOAT(133.2149658203125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4950000047683716), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[6]#M_6#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.03999999165534973), UNDEF(0x0), FLOAT(0.03999999165534973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5369999408721924), UNDEF(0x0), FLOAT(301.5169677734375), UNDEF(0x0), FLOAT(-0.7289998531341553), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.520999908447266), UNDEF(0x0), FLOAT(-43.42498779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#L_7#G[4]#M[2]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41148), UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9#120w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41149), UNDEF(0x0), "Whoa now, don't go bitin' the new recruit's head off.", UNDEF(0x0), INT(10), UNDEF(0x0), "Girl's young enough to be your granddaughter.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.239999771118164), UNDEF(0x0), FLOAT(301.409912109375), UNDEF(0x0), FLOAT(-0.7239999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.201000213623047), UNDEF(0x0), FLOAT(-110.50497436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8269996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2679996490478516), UNDEF(0x0), FLOAT(301.409912109375), UNDEF(0x0), FLOAT(-0.6489999294281006), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41150), UNDEF(0x0), 'Yeah, keep it lowkey, Professor. Your mad scientist', UNDEF(0x0), INT(10), UNDEF(0x0), "shtick is more 'peak' that way, remember?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41151), UNDEF(0x0), 'Just as that girl Ulrika said...<w1700> Wait, were you even', UNDEF(0x0), INT(10), UNDEF(0x0), 'there at the time?', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5149998664855957), UNDEF(0x0), FLOAT(301.554931640625), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.8389997482299805), UNDEF(0x0), FLOAT(4.215000152587891), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0419998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6079998016357422), UNDEF(0x0), FLOAT(301.5499267578125), UNDEF(0x0), FLOAT(0.996999979019165), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9589996337890625), UNDEF(0x0), FLOAT(2.2950000762939453), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukaseEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(7.517999649047852), UNDEF(0x0), FLOAT(300.0299072265625), UNDEF(0x0), FLOAT(-7.495998382568359), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41152), UNDEF(0x0), '(What set that off...? His mood flipped on a ten mira', UNDEF(0x0), INT(10), UNDEF(0x0), 'coin there.)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41153), UNDEF(0x0), '(Such has long been a tendency of his. He dislikes—', UNDEF(0x0), INT(10), UNDEF(0x0), 'or rather, absolutely abhors being compared to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'three disciples.)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2369999885559082), UNDEF(0x0), FLOAT(301.501953125), UNDEF(0x0), FLOAT(1.3680000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.560997009277344), UNDEF(0x0), FLOAT(-55.30499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1959996223449707), UNDEF(0x0), FLOAT(301.4989013671875), UNDEF(0x0), FLOAT(1.2979998588562012), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[998]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41154), UNDEF(0x0), '(I-I see... But why react so strongly...?)', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[998]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.278999328613281), UNDEF(0x0), FLOAT(301.345947265625), UNDEF(0x0), FLOAT(-7.271999359130859), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.32099914550781), UNDEF(0x0), FLOAT(-66.864990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3350000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.279998779296875), UNDEF(0x0), FLOAT(301.39599609375), UNDEF(0x0), FLOAT(-7.303998947143555), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.240997314453125), UNDEF(0x0), FLOAT(-74.9849853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMiru', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#40s3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41155), UNDEF(0x0), 'I suppose I cannot disparage Hamilton as bereft of', UNDEF(0x0), INT(10), UNDEF(0x0), 'initiative, in light of her current efforts.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5032), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.369998931884766), UNDEF(0x0), FLOAT(301.4468994140625), UNDEF(0x0), FLOAT(-7.406999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.39898681640625), UNDEF(0x0), FLOAT(135.85498046875), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2579998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.358999252319336), UNDEF(0x0), FLOAT(301.48291015625), UNDEF(0x0), FLOAT(-7.380998611450195), UNDEF(0x0), INT(33), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.14898681640625), UNDEF(0x0), FLOAT(130.989990234375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(33), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9459998607635498), UNDEF(0x0), INT(33), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(33), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#30s3#400w#3sD]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41156), UNDEF(0x0), '<W500>And yet, the woman is in every respect deficient.', UNDEF(0x0), INT(10), UNDEF(0x0), '<w1500><W1000>Utterly, <w400>categorically, <w600>incontrovertibly <w800>deficient.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#20s7]#G[#20s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41157), UNDEF(0x0), '<W800>Her aptitudes, whether innate or acquired, are', UNDEF(0x0), INT(10), UNDEF(0x0), 'overwhelmingly lacking in insight, discernment,', UNDEF(0x0), INT(10), UNDEF(0x0), 'and ingenuity!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#30s4]#G[#30s6]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41158), UNDEF(0x0), '<W600>That someone so unqualified would presume to call', UNDEF(0x0), INT(10), UNDEF(0x0), "themselves a student of C. Epstein's...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41159), UNDEF(0x0), 'Huh...?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41160), UNDEF(0x0), 'Professor... What are you getting at?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMiruEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#60s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.576999664306641), UNDEF(0x0), FLOAT(301.4219970703125), UNDEF(0x0), FLOAT(-7.536998748779297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.278999328613281), UNDEF(0x0), FLOAT(135.239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.405999183654785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.566999435424805), UNDEF(0x0), FLOAT(301.5189208984375), UNDEF(0x0), FLOAT(-7.508998870849609), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.999000549316406), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.090999603271484), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00435', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_00', UNDEF(0x0), 'close', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_00', UNDEF(0x0), 'close', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(101.31500244140625), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), 'down_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0), 'close_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'close_c', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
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
	array2 = [FLOAT(8.987998962402344), UNDEF(0x0), FLOAT(301.708984375), UNDEF(0x0), FLOAT(-6.980998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.461999893188477), UNDEF(0x0), FLOAT(301.073974609375), UNDEF(0x0), FLOAT(-7.091999053955078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.984996795654297), UNDEF(0x0), FLOAT(302.097900390625), UNDEF(0x0), FLOAT(-7.275999069213867), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.919998168945312), UNDEF(0x0), FLOAT(305.990966796875), UNDEF(0x0), FLOAT(-7.982999801635742), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'open', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0260', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40955', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.128997802734375), UNDEF(0x0), FLOAT(301.4949951171875), UNDEF(0x0), FLOAT(-7.385000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.518999099731445), UNDEF(0x0), FLOAT(8.294998168945312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6669998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41161), UNDEF(0x0), 'This conversation ends now. Since you so insist on a', UNDEF(0x0), INT(10), UNDEF(0x0), 'final guardian battle, I shall happily oblige.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.563999176025391), UNDEF(0x0), FLOAT(301.5408935546875), UNDEF(0x0), FLOAT(-7.590000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.798999786376953), UNDEF(0x0), FLOAT(-119.2249755859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.191999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M_4#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41162), UNDEF(0x0), 'However, it may prove to be what one might call', UNDEF(0x0), INT(10), UNDEF(0x0), "'rigged AGAINST your favor.'", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.19999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40956', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41170), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4620000123977661), UNDEF(0x0), FLOAT(301.512939453125), UNDEF(0x0), FLOAT(-0.8190000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.440998077392578), UNDEF(0x0), FLOAT(-69.30499267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1419997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[1]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41163), UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.054999351501465), UNDEF(0x0), FLOAT(301.3289794921875), UNDEF(0x0), FLOAT(-0.22200000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.440994262695312), UNDEF(0x0), FLOAT(-22.86499786376953), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9549999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.043999671936035), UNDEF(0x0), FLOAT(301.31494140625), UNDEF(0x0), FLOAT(-0.22499996423721313), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.600997924804688), UNDEF(0x0), FLOAT(-17.784996032714844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3569998741149902), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41164), UNDEF(0x0), "Something's coming at 10 o'clock!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7239999771118164), UNDEF(0x0), FLOAT(303.053955078125), UNDEF(0x0), FLOAT(-2.2659997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-27.197998046875), UNDEF(0x0), FLOAT(173.60894775390625), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.217998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5119998455047607), UNDEF(0x0), FLOAT(303.27099609375), UNDEF(0x0), FLOAT(-2.234999656677246), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-28.086997985839844), UNDEF(0x0), FLOAT(171.2869873046875), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0579986572265625), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0260', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.6989998817443848), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.7400000095367432), UNDEF(0x0), FLOAT(161.45794677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.053999900817871), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.2329999804496765), UNDEF(0x0), FLOAT(152.9169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.315999984741211), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0), FLOAT(161.30596923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.6659998893737793), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(163.8489990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(1.7039999961853027), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.372999668121338), UNDEF(0x0), FLOAT(167.94696044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.09000000357627869), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(167.51495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.4069995880126953), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.8489999771118164), UNDEF(0x0), FLOAT(150.636962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(157.1219482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.677999496459961), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.550999641418457), UNDEF(0x0), FLOAT(154.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.3999999761581421), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.4069995880126953), UNDEF(0x0), FLOAT(155.08197021484375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-1.4670000076293945), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[1]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(42152), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.106998443603516), UNDEF(0x0), FLOAT(331.1619873046875), UNDEF(0x0), FLOAT(-43.477996826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.36199951171875), UNDEF(0x0), FLOAT(-10.190998077392578), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0889997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.119998931884766), UNDEF(0x0), FLOAT(330.8189697265625), UNDEF(0x0), FLOAT(-43.72999572753906), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.72200012207031), UNDEF(0x0), FLOAT(-12.55099868774414), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.965999603271484), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.69999694824219), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(400), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42152), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.120998382568359), UNDEF(0x0), FLOAT(338.19091796875), UNDEF(0x0), FLOAT(-43.27099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.95800018310547), UNDEF(0x0), FLOAT(134.76898193359375), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.07499885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.066999435424805), UNDEF(0x0), FLOAT(336.669921875), UNDEF(0x0), FLOAT(-43.88099670410156), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.117996215820312), UNDEF(0x0), FLOAT(159.12896728515625), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.38699722290039), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.69999694824219), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41243), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41580), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(15.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10099998116493225), UNDEF(0x0), FLOAT(303.031005859375), UNDEF(0x0), FLOAT(-1.5179996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-32.19898986816406), UNDEF(0x0), FLOAT(170.3349609375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.005998611450195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-32.19898986816406), UNDEF(0x0), FLOAT(170.3349609375), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.406000137329102), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41624), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41165), UNDEF(0x0), '*panicked sputtering* H-Holy mother of...!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41166), UNDEF(0x0), 'Shit... This thing looks more like a demon than', UNDEF(0x0), INT(10), UNDEF(0x0), 'a robot!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.41999995708465576), UNDEF(0x0), FLOAT(301.4429931640625), UNDEF(0x0), FLOAT(-0.035999998450279236), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.76099967956543), UNDEF(0x0), FLOAT(10.21500015258789), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3859996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.35899996757507324), UNDEF(0x0), FLOAT(301.469970703125), UNDEF(0x0), FLOAT(-0.03999999165534973), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.800998687744141), UNDEF(0x0), FLOAT(8.77499771118164), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.4219999313354492), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-2.196000099182129), UNDEF(0x0), FLOAT(150.636962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.5449998378753662), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.5039997100830078), UNDEF(0x0), FLOAT(155.08197021484375), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41167), UNDEF(0x0), 'Different versions of that construct were deployed in', UNDEF(0x0), INT(10), UNDEF(0x0), 'Crossbell and the Empire...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(213), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41168), UNDEF(0x0), "You refer to the Aions—yet that isn't one of the three", UNDEF(0x0), INT(10), UNDEF(0x0), 'variants confirmed thus far!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4759998321533203), UNDEF(0x0), FLOAT(301.344970703125), UNDEF(0x0), FLOAT(1.061999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.041000366210938), UNDEF(0x0), FLOAT(-43.584991455078125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9700000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.20099639892578), UNDEF(0x0), FLOAT(-27.904998779296875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(-1.4670000076293945), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.056999683380127), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(3), UNDEF(0x0), 'PlayDefaultEffect', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41169), UNDEF(0x0), 'I heard about this after joining the society!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41170), UNDEF(0x0), 'A successor model to Types-α, β, and γ has been', UNDEF(0x0), INT(10), UNDEF(0x0), 'under development for the last few years!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9149999618530273), UNDEF(0x0), FLOAT(301.367919921875), UNDEF(0x0), FLOAT(-1.5379996299743652), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6409997940063477), UNDEF(0x0), FLOAT(-81.46499633789062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5319995880126953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.994999885559082), UNDEF(0x0), FLOAT(301.4239501953125), UNDEF(0x0), FLOAT(-1.616999626159668), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9609994888305664), UNDEF(0x0), FLOAT(-82.26498413085938), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4159998893737793), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41171), UNDEF(0x0), "Evidently... But there's something else about it...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.682999610900879), UNDEF(0x0), FLOAT(301.48291015625), UNDEF(0x0), FLOAT(-1.4930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.600997924804688), UNDEF(0x0), FLOAT(-7.784999847412109), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9570000171661377), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6539993286132812), UNDEF(0x0), FLOAT(301.471923828125), UNDEF(0x0), FLOAT(-1.494999885559082), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.560997009277344), UNDEF(0x0), FLOAT(-4.184999465942383), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2589998245239258), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E[7#170w6]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41172), UNDEF(0x0), "Heheh... It just doesn't get more thrilling than this.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.376999855041504), UNDEF(0x0), FLOAT(311.85498046875), UNDEF(0x0), FLOAT(-10.625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.319000244140625), UNDEF(0x0), FLOAT(177.094970703125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(17.949996948242188), UNDEF(0x0), FLOAT(305.0299072265625), UNDEF(0x0), FLOAT(-7.954999923706055), UNDEF(0x0), FLOAT(294.1229248046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.026000000536441803), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.026000000536441803), UNDEF(0x0), FLOAT(167.3599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-5.44999885559082), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(153.2760009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.751999855041504), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.5739998817443848), UNDEF(0x0), FLOAT(170.77099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(2.3289995193481445), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(4.3209991455078125), UNDEF(0x0), FLOAT(172.2869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(3.9029998779296875), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.505000114440918), UNDEF(0x0), FLOAT(171.33294677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.0299999937415123), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.158999443054199), UNDEF(0x0), FLOAT(167.51495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-4.104000091552734), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.1369996070861816), UNDEF(0x0), FLOAT(151.77398681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-3.290999412536621), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.1589999198913574), UNDEF(0x0), FLOAT(149.22296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-6.46099853515625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.6919999122619629), UNDEF(0x0), FLOAT(146.095947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-1.860999584197998), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.5869998931884766), UNDEF(0x0), FLOAT(161.4119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.578000068664551), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(3.578000068664551), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3569998741149902), UNDEF(0x0), FLOAT(311.0189208984375), UNDEF(0x0), FLOAT(-11.010997772216797), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.798995971679688), UNDEF(0x0), FLOAT(-178.78497314453125), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.915000915527344), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'bvis3_m3017', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL01', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41243), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41580), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41583), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41581), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.36199951171875), UNDEF(0x0), FLOAT(305.6729736328125), UNDEF(0x0), FLOAT(-9.11199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.560998916625977), UNDEF(0x0), FLOAT(-102.7449951171875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.720998764038086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.477996826171875), UNDEF(0x0), FLOAT(305.5699462890625), UNDEF(0x0), FLOAT(-9.369998931884766), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.201000213623047), UNDEF(0x0), FLOAT(-105.06500244140625), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.350997924804688), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41173), UNDEF(0x0), "Meet the Aion Type-ε: the line's latest edition, slated", UNDEF(0x0), INT(10), UNDEF(0x0), 'to make its imminent debut in the real world.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41174), UNDEF(0x0), 'Though originally intended for the designation of δ,', UNDEF(0x0), INT(10), UNDEF(0x0), 'its performance exceeded expectations to the point', UNDEF(0x0), INT(10), UNDEF(0x0), 'where I opted to skip a letter.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.870994567871094), UNDEF(0x0), FLOAT(306.5699462890625), UNDEF(0x0), FLOAT(-7.969999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.558998107910156), UNDEF(0x0), FLOAT(151.7349853515625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.182999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.870994567871094), UNDEF(0x0), FLOAT(306.5479736328125), UNDEF(0x0), FLOAT(-7.952999114990234), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.198997497558594), UNDEF(0x0), FLOAT(139.85498046875), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3309998512268066), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#60s3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41175), UNDEF(0x0), 'It is this machine that will serve as the final guardian', UNDEF(0x0), INT(10), UNDEF(0x0), "of the Grim Garten's Ninth Domain.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#60s7]#G[#60s4]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41176), UNDEF(0x0), 'Do give it your very best effort. If nothing else, your', UNDEF(0x0), INT(10), UNDEF(0x0), 'probability of success ought to be greater than zero.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), FLOAT(306.43798828125), UNDEF(0x0), FLOAT(-7.939998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.798995971679688), UNDEF(0x0), FLOAT(118.29498291015625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.292999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.932998657226562), UNDEF(0x0), FLOAT(306.2899169921875), UNDEF(0x0), FLOAT(-7.983999252319336), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.91899871826172), UNDEF(0x0), FLOAT(118.77499389648438), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.102999687194824), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3#450w2[autoE2]]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41177), UNDEF(0x0), 'In the meantime, I shall resume my analysis—and', UNDEF(0x0), INT(10), UNDEF(0x0), "mayhaps even lend 'him' a touch of support to boot.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.84999942779541), UNDEF(0x0), FLOAT(301.3629150390625), UNDEF(0x0), FLOAT(2.7699995040893555), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6009998321533203), UNDEF(0x0), FLOAT(37.614990234375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9039993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.11299991607666), UNDEF(0x0), FLOAT(301.3919677734375), UNDEF(0x0), FLOAT(2.797999382019043), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.240999221801758), UNDEF(0x0), FLOAT(41.01499938964844), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7829999923706055), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[776[autoE6]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41178), UNDEF(0x0), "Don't take us for easy pickings, you crusty, old", UNDEF(0x0), INT(10), UNDEF(0x0), 'crackpot!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_6#M_6#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41179), UNDEF(0x0), 'Beware not only its size, but its speed and guileful', UNDEF(0x0), INT(10), UNDEF(0x0), 'attacks as well!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8579998016357422), UNDEF(0x0), FLOAT(301.3779296875), UNDEF(0x0), FLOAT(0.6699998378753662), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.080999374389648), UNDEF(0x0), FLOAT(-63.345001220703125), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.939999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5689997673034668), UNDEF(0x0), FLOAT(301.347900390625), UNDEF(0x0), FLOAT(0.6719999313354492), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.520999908447266), UNDEF(0x0), FLOAT(-61.38499450683594), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.939999580383301), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41180), UNDEF(0x0), 'If it has yet to be rolled out, there may be a weak', UNDEF(0x0), INT(10), UNDEF(0x0), "point! Let's hold firm and try to discern one!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41181), UNDEF(0x0), "Right. We won't have a shot in hell otherwise!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04599998891353607), UNDEF(0x0), FLOAT(301.5599365234375), UNDEF(0x0), FLOAT(-0.09799998998641968), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.84099578857422), UNDEF(0x0), FLOAT(-16.7449951171875), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7519998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02199999988079071), UNDEF(0x0), FLOAT(301.5780029296875), UNDEF(0x0), FLOAT(-0.16200000047683716), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.000999450683594), UNDEF(0x0), FLOAT(-14.984996795654297), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9779999256134033), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41182), UNDEF(0x0), "Give it all you've got, Arkride Solutions! Shizuna,", UNDEF(0x0), INT(10), UNDEF(0x0), 'Jorda—same goes for you two!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.467998504638672), UNDEF(0x0), FLOAT(301.197998046875), UNDEF(0x0), FLOAT(1.5190000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.880996704101562), UNDEF(0x0), FLOAT(-24.86499786376953), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0769996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.417999267578125), UNDEF(0x0), FLOAT(301.180908203125), UNDEF(0x0), FLOAT(1.4759998321533203), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.080997467041016), UNDEF(0x0), FLOAT(-17.50499725341797), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.435999870300293), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41183), UNDEF(0x0), 'Tamaam! May the breath of battle fill the fray!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.474998474121094), UNDEF(0x0), FLOAT(301.4849853515625), UNDEF(0x0), FLOAT(-0.6579999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.558998107910156), UNDEF(0x0), FLOAT(-72.50497436523438), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9619998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.455999374389648), UNDEF(0x0), FLOAT(301.4569091796875), UNDEF(0x0), FLOAT(-0.6749999523162842), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.398998260498047), UNDEF(0x0), FLOAT(-76.2249755859375), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2269997596740723), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvBtlWaitAction_SHIZUNA', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_6#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41184), UNDEF(0x0), "Aion, Ion, Aeon, I don't care as long as it can put up", UNDEF(0x0), INT(10), UNDEF(0x0), 'a fight!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9869999885559082), UNDEF(0x0), FLOAT(301.3419189453125), UNDEF(0x0), FLOAT(3.5699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.680999755859375), UNDEF(0x0), FLOAT(-15.544998168945312), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7760000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9879999160766602), UNDEF(0x0), FLOAT(301.3349609375), UNDEF(0x0), FLOAT(3.5399999618530273), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.84099578857422), UNDEF(0x0), FLOAT(-19.704994201660156), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0920000076293945), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[3#230w6]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41185), UNDEF(0x0), 'This works out, actually. Gives me the chance to', UNDEF(0x0), INT(10), UNDEF(0x0), 'show an Anguis what a new Enforcer can really do!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.880998611450195), UNDEF(0x0), FLOAT(305.489013671875), UNDEF(0x0), FLOAT(-8.618999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.559000015258789), UNDEF(0x0), FLOAT(104.05499267578125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.469999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9790000915527344), UNDEF(0x0), FLOAT(305.1739501953125), UNDEF(0x0), FLOAT(-10.63699722290039), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.27899932861328), UNDEF(0x0), FLOAT(123.9749755859375), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.354999542236328), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack5', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41285), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41084), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_04_00

    CallFunction("EVENT_BEGIN", [INT(2072)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.174999237060547), FLOAT(300.6329345703125), FLOAT(14.895000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.256999969482422), FLOAT(300.5869140625), FLOAT(11.893997192382812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_044', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/evcetc_045', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3grim__090', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/evmon2018_00', INT(1)])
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
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(162), '', '', INT(0)])
    CallFunction("chr_create", [INT(181), '', '', INT(0)])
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
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(162), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(181), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(162)])
    CallFunction("CHR_ERASE", [INT(62990)])
    CallFunction("chr_set_flag", [INT(62990), or1(INT(8), INT(16))])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKeyboard', INT(0), FLOAT(2.0)])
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
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(181), '#L_7#G[1]#M_4#B_0'])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvAPL00', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-16.048995971679688), FLOAT(300.0), FLOAT(16.048995971679688), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-19.27399444580078), FLOAT(300.0), FLOAT(17.159996032714844), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-16.13299560546875), FLOAT(300.0), FLOAT(17.62999725341797), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-17.172996520996094), FLOAT(300.0), FLOAT(19.453994750976562), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-15.05099868774414), FLOAT(300.0), FLOAT(18.315994262695312), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-17.333999633789062), FLOAT(300.0), FLOAT(18.02399444580078), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-18.449996948242188), FLOAT(300.0), FLOAT(15.479999542236328), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-17.951995849609375), FLOAT(300.0), FLOAT(16.99799346923828), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-19.65099334716797), FLOAT(300.0), FLOAT(15.507999420166016), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-17.28699493408203), FLOAT(300.0), FLOAT(15.785999298095703), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-18.972999572753906), FLOAT(300.0), FLOAT(18.566993713378906), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(181), FLOAT(8.083999633789062), FLOAT(300.0299072265625), FLOAT(-8.083999633789062), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(7.10999870300293), FLOAT(326.1279296875), FLOAT(-43.618988037109375), FLOAT(349.2369384765625)])
    CallFunction("chr_look_dir", [INT(181), INT(-15), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-6.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-14.639999389648438), FLOAT(301.2469482421875), FLOAT(14.715999603271484), INT(4), INT(2), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-14.660999298095703), FLOAT(300.0), FLOAT(14.660999298095703), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-17.20800018310547), FLOAT(300.0), FLOAT(15.093997955322266), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(-14.062999725341797), FLOAT(300.0), FLOAT(15.55999755859375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-14.976997375488281), FLOAT(300.0), FLOAT(17.25799560546875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-13.711997985839844), FLOAT(300.0), FLOAT(16.977996826171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-15.32699966430664), FLOAT(300.0), FLOAT(16.016998291015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-16.503997802734375), FLOAT(300.0), FLOAT(13.534000396728516), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-15.872997283935547), FLOAT(300.0), FLOAT(14.918998718261719), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(-17.805999755859375), FLOAT(300.0), FLOAT(13.66299819946289), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-15.427997589111328), FLOAT(300.0), FLOAT(13.926998138427734), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(159), FLOAT(-16.81299591064453), FLOAT(300.0), FLOAT(16.40599822998047), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(12), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(19), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(159), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_51"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_51")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_52"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_52")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_53"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_53")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_54"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_54")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_55"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_55")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_56"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_56")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_57"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_57")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_58"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_58")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_59"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(12), LoadResult(0)])

    Label("Loc_59")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_60"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(19), LoadResult(0)])

    Label("Loc_60")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_61"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(159), LoadResult(0)])

    Label("Loc_61")

    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35990)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(29.021995544433594), FLOAT(312.7030029296875), FLOAT(-29.092994689941406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.708999633789062), FLOAT(111.56097412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(31.593994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(29.11199951171875), FLOAT(311.85791015625), FLOAT(-29.361000061035156), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.108993530273438), FLOAT(113.68099975585938), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(33.51799011230469), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(181), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(9.431999206542969), FLOAT(303.199951171875), FLOAT(-10.759998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.28799819946289), FLOAT(132.7669677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.85799789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.930000305175781), FLOAT(302.6549072265625), FLOAT(-10.022998809814453), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.327999114990234), FLOAT(131.32696533203125), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.241996765136719), INT(4), INT(0), INT(-1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("sound_play_se", [INT(42160), FLOAT(-20.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5222), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(8.298999786376953), FLOAT(301.43994140625), FLOAT(-8.285999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.071998596191406), FLOAT(37.239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.872999906539917), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.191993713378906), FLOAT(25.040000915527344), FLOAT(-0.0), INT(35), INT(2), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42160), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[1]#M_4#B_0#S[1]>', INT(11), INT(41088), '<S5>Hahaha! Excelente! Excelente!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#E[7#130w6[autoE6]]#M_4#B_0>', INT(11), INT(41089), 'Finalmente! O baú que a Companhia Marduk — ou melhor,', INT(10), 'o baú que as Cinco Casas de Valis preservaram!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[3]#M_4#B_0>', INT(11), INT(41090), 'Inspirado no tesouro da Deusa, ele pode ser o único capaz de', INT(10), 'saciar minha sede de conhecimento, minha mente curiosa...', INT(10), 'minha própria razão de viver!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.977998733520508), FLOAT(301.489013671875), FLOAT(-8.178997039794922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.511993408203125), FLOAT(-164.8399658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.054999351501465), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.217998504638672), FLOAT(301.31494140625), FLOAT(-8.28799819946289), INT(30), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.23199462890625), FLOAT(-174.51995849609375), FLOAT(-3.0), INT(30), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5920000076293945), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#E_6#M_2#B_0>', INT(11), INT(41091), 'Cerca de duas mil horas agora... Não importa o quão infinito', INT(10), 'pareça o tempo, a fisiologia cerebral tem seus limites...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[1]#M_4#B_0>', INT(11), INT(41092), 'Ainda assim, usurpar este castelo me permitiu mergulhar na', INT(10), 'pesquisa como nunca antes em toda a minha vida!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(8.270000457763672), FLOAT(301.4039306640625), FLOAT(-8.2239990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-29.711997985839844), FLOAT(-111.83999633789062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9119999408721924), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.284000396728516), FLOAT(301.4429931640625), FLOAT(-8.299999237060547), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.031997680664062), FLOAT(-118.07998657226562), FLOAT(5.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7109999656677246), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42160), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKeyboardKeep', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_2#B_0>', INT(11), INT(41093), '<W800>Ah, retiro o que eu disse... Nem isso se compara aos dias', INT(10), 'maravilhosos que passei sob a tutela dele...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L[#50s1#170w#70s4]#G[#50s3]#M_2#B_0#S_1>', INT(11), INT(41094), '<W900>...Seriam apenas um sonho? <w1900><W1000>Não, eles com certeza', INT(10), 'absoluta não foram!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.507999420166016), FLOAT(301.635009765625), FLOAT(-8.483997344970703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.813999176025391), FLOAT(300.0830078125), FLOAT(-5.789999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.507999420166016), FLOAT(301.261962890625), FLOAT(-8.497997283935547), INT(20), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(4.512998580932617), FLOAT(300.0819091796875), FLOAT(-4.415998458862305), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(29.199996948242188), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("sound_set_se_volume", [INT(42160), FLOAT(-20.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-1.8819999694824219), FLOAT(300.0), FLOAT(1.8409996032714844), FLOAT(135.0059814453125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.979000091552734), FLOAT(300.0), FLOAT(3.6919994354248047), FLOAT(135.01495361328125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-2.1379995346069336), FLOAT(300.0), FLOAT(3.5109996795654297), FLOAT(135.00799560546875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-3.870999336242676), FLOAT(300.0), FLOAT(6.132999420166016), FLOAT(135.01397705078125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-2.0029993057250977), FLOAT(300.0), FLOAT(5.07499885559082), FLOAT(135.00799560546875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-3.7899999618530273), FLOAT(300.0), FLOAT(4.628999710083008), FLOAT(135.0169677734375)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-4.908998489379883), FLOAT(300.0), FLOAT(1.744999885559082), FLOAT(135.0169677734375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-4.236000061035156), FLOAT(300.0), FLOAT(3.429999351501465), FLOAT(135.010986328125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-6.411998748779297), FLOAT(300.0), FLOAT(2.0829992294311523), FLOAT(135.01397705078125)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-3.1499996185302734), FLOAT(300.0), FLOAT(1.6479997634887695), FLOAT(135.01995849609375)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-5.507999420166016), FLOAT(300.0), FLOAT(4.990999221801758), FLOAT(135.01495361328125)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKeyboard', INT(-1), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[3]#M_4#B_0#S_1>', INT(11), INT(41095), 'Eu tenho todo o direito de ser muito mais digno de servir meu', INT(10), 'ilustre mentor do que esses três discípulos "principais"!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_4#B_0#S_1>', INT(11), INT(41096), 'E agora, desvendando esses dados indecifráveis, vou provar', INT(10), 'esse fato de uma vez por todas!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(19), 'Voz da Renne'])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B_0>', INT(11), INT(41097), 'Ora, ora... Essa sua pesquisa é mais intrigante do que eu', INT(10), 'imaginei.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(0), FLOAT(0.682999849319458), FLOAT(300.0), FLOAT(-0.7079999446868896), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-1.9659996032714844), FLOAT(300.0), FLOAT(-0.23799997568130493), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(1.2899999618530273), FLOAT(300.0), FLOAT(0.13999998569488525), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.6659998893737793), FLOAT(300.0), FLOAT(1.5899996757507324), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(1.7039999961853027), FLOAT(300.0), FLOAT(1.372999668121338), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-0.04500000178813934), FLOAT(300.0), FLOAT(0.8039999008178711), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(-1.2829999923706055), FLOAT(300.0), FLOAT(-1.8789997100830078), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-0.5999999046325684), FLOAT(300.0), FLOAT(-0.29600000381469727), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(-2.677999496459961), FLOAT(300.0), FLOAT(-1.550999641418457), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-0.0989999771118164), FLOAT(300.0), FLOAT(-1.4079999923706055), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(159), FLOAT(-1.4670000076293945), FLOAT(300.0), FLOAT(1.056999683380127), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(12), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(19), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(159), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_62"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_62")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_63"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_63")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_64"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_64")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_67")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_68"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_68")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_69"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_69")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_70"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(12), LoadResult(0)])

    Label("Loc_70")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_71"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(19), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_72"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(159), LoadResult(0)])

    Label("Loc_72")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(19), ''])
    CallFunction("sound_set_se_volume", [INT(42160), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.115999698638916), FLOAT(300.868896484375), FLOAT(-1.119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.4809999465942383), FLOAT(-44.584991455078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0479998588562012), FLOAT(300.868896484375), FLOAT(-1.185999870300293), INT(35), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(181), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_flag", [INT(181), INT(16)])
    CallFunction("chr_look_dir", [INT(181), INT(-8), INT(0), FLOAT(1.1999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[4]#M_4#B_0#S_1>', INT(11), INT(41098), 'Ah, sem dúvida! Tô com tanta falta de gente que aceitaria', INT(10), 'ajuda até de quem passasse na rua!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[#50s3]#M_4#B_0#S_1>', INT(11), INT(41099), 'Só mais um passinho e minha análise vai dar frutos...', INT(10), '<w3100><W800>onde você, <W650>em especial,', INT(10), '<W500>vai...'])
    CallFunction("wait", [FLOAT(8.5)])
    CallFunction("chr_set_animeclip_speed", [INT(181), FLOAT(1.5), INT(0)])
    CallFunction("chr_face", [INT(181), '#L[#25s7]#G[#25s7]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(181), '#L[#25s7]#G[#25s7]#M_2#B_0'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKeyboardKeep', FLOAT(2.0)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(181), INT(3), INT(0)])
    CallFunction("sound_stop_se", [INT(42160), FLOAT(0.19999998807907104)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_chr", [INT(181), INT(19), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to", [INT(181), FLOAT(271.323974609375), multiply(FLOAT(230.0), FLOAT(1.1999998092651367)), INT(0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(181), FLOAT(1.299999713897705), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(8.036998748779297), FLOAT(301.5599365234375), FLOAT(-8.039997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.918998718261719), FLOAT(90.65499877929688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1609997749328613), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_stop_move", [INT(10), INT(0)])
    CallFunction("chr_stop_move", [INT(11), INT(0)])
    CallFunction("chr_stop_move", [INT(12), INT(0)])
    CallFunction("chr_stop_move", [INT(19), INT(0)])
    CallFunction("chr_stop_move", [INT(159), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.6989998817443848), FLOAT(300.0), FLOAT(-0.7400000095367432), FLOAT(134.82098388671875)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.053999900817871), FLOAT(300.0), FLOAT(-0.2329999804496765), FLOAT(134.4010009765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.315999984741211), FLOAT(300.0), FLOAT(0.056999996304512024), FLOAT(134.51995849609375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.6659998893737793), FLOAT(300.0), FLOAT(1.5899996757507324), FLOAT(134.99298095703125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(1.7039999961853027), FLOAT(300.0), FLOAT(1.372999668121338), FLOAT(134.23797607421875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.09000000357627869), FLOAT(300.0), FLOAT(0.9289999008178711), FLOAT(135.60498046875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.4069995880126953), FLOAT(300.0), FLOAT(-1.8489999771118164), FLOAT(134.98394775390625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-0.5999999046325684), FLOAT(300.0), FLOAT(-0.29600000381469727), FLOAT(135.615966796875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.677999496459961), FLOAT(300.0), FLOAT(-1.550999641418457), FLOAT(134.33099365234375)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.0989999771118164), FLOAT(300.0), FLOAT(-1.4029998779296875), FLOAT(135.0469970703125)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-1.4670000076293945), FLOAT(300.0), FLOAT(1.056999683380127), FLOAT(134.6259765625)])
    CallFunction("sound_stop_bgm", [INT(1), INT(0)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[7]#M[2+7]#B_0#S_1>', INT(11), INT(41100), 'Hã?'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.1809999942779541), FLOAT(301.114990234375), FLOAT(-0.6549999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.398998260498047), FLOAT(-28.86499786376953), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.487998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.18599998950958252), FLOAT(301.053955078125), FLOAT(-0.6459999084472656), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.172998428344727), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(2.0)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[7]#M_2#B_0#S_1>', INT(11), INT(41101), 'O-O-Que...'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_vibrate", [FLOAT(0.07999998331069946), FLOAT(0.07999998331069946), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(41102), '<S5>Como foi que todos VOCÊS entraram aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(0.29600000381469727), FLOAT(301.4439697265625), FLOAT(-1.001999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.798999786376953), FLOAT(22.334999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8239998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0>', INT(11), INT(41103), 'Não sei pra que esse escândalo. Você montou o', INT(10), 'desafio e a gente superou ele.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(19), '<#E[0]#e[1]#M_0#B_0>', INT(11), INT(41104), 'Quanto tempo, Professor. Parece que a gente tem se', INT(10), 'desencontrado por pouco até agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(8.03799819946289), FLOAT(301.56689453125), FLOAT(-8.000999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.878997802734375), FLOAT(73.77499389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.184999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.056999206542969), FLOAT(301.56494140625), FLOAT(-8.062000274658203), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-0.5999999046325684), FLOAT(300.0), FLOAT(-0.29600000381469727), FLOAT(135.615966796875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.677999496459961), FLOAT(300.0), FLOAT(-1.550999641418457), FLOAT(134.33099365234375)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-1.4670000076293945), FLOAT(300.0), FLOAT(1.056999683380127), FLOAT(134.6259765625)])
    CallFunction("chr_look_chr", [INT(181), INT(19), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[2]#M_0#B_0#S_0>', INT(11), INT(41105), '<W600>S-Sim, de fato... Desde a última confusão em', INT(10), 'Crossbell, se bem me lembro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(181), INT(159), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[4#410w0]#M_2#B_0>', INT(11), INT(41106), 'Hm... E a mais nova das gêmeas está aqui também?', INT(10), 'Finalmente sentiu vontade de ajudar na minha pesquisa?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-1.4549999237060547), FLOAT(301.3309326171875), FLOAT(1.0639996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.76099967956543), FLOAT(-32.06498718261719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(159), '<#E_N#M_2#B_0>', INT(11), INT(41107), 'Até parece. Quantas vezes vou ter que dizer "não" até', INT(10), 'você parar de me encher o saco com isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(181), INT(-14), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#E[7]#M_2#B_0>', INT(11), INT(41108), 'Guh... Então que motivo, por favor, você tem pra—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(8.21099853515625), FLOAT(301.5269775390625), FLOAT(-8.191997528076172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.120998382568359), FLOAT(128.9749755859375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0789999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(181), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvOdoroki'])
    CallFunction("chr_turn_to", [INT(181), FLOAT(315.0), FLOAT(120.0), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(41109), '<S4>E-Espere! Responda à pergunta original! Como', INT(10), 'DIABOS vocês conseguiram entrar neste lugar?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L[1#230w7]#G[3]#M_6#B_0#S_1>', INT(11), INT(41110), 'De jeito nenhum vocês poderiam ter penetrado a', INT(10), 'Dazh-Kurdalegon—minha barreira de dados inatacável!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.4929999113082886), FLOAT(301.2979736328125), FLOAT(-0.39800000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.040998458862305), FLOAT(24.415000915527344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.731999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.6019999980926514), FLOAT(301.2989501953125), FLOAT(-0.3489999771118164), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvUdegumiFEnd'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', INT(11), INT(41111), 'Pelo contrário, nós passamos por ela de boa', INT(10), 'com a ajuda da fundação.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiRyote', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_0#B_0>', INT(11), INT(41112), 'Bom, isso e a chave que seu lacaio nos deu.', INT(10), '...Pera, droga. Isso era pra ser segredo?'])
    CallFunction("wait", [FLOAT(3.59999942779541)])
    CallFunction("chr_face", [INT(10), '#E[998[autoE8]]#M_A#B[03]'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.479999542236328), FLOAT(301.5059814453125), FLOAT(-7.568998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.800998687744141), FLOAT(-60.345001220703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9639997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("chr_look_chr", [INT(181), INT(10), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(181), '#L_7#G[7]#M_2#B_0#S_1'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvOdorokiEnd'])
    CallFunction("EMO_WBIKKURI", [INT(181), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[7]#M_2#B_0#S_1>', INT(11), INT(41113), '"Lacaio"...? Você não pode estar falando do Simeon?!', INT(10), 'Admito, as habilidades dele tornariam a análise possível...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.781000137329102), FLOAT(301.48095703125), FLOAT(-8.084999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.800998687744141), FLOAT(143.094970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0909996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_NO", [INT(181), FLOAT(1.299999713897705), FLOAT(1.299999713897705), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(181), '<#L[1#330w7[autoL7]]#G[4]#M_2#B_0#S_1>', INT(11), INT(41114), 'Ah, como se isso importasse! Já não bastam os desvios', INT(10), 'de personalidade que tenho que aguentar no Harwood?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(41115), 'Que desculpa miserável de subordinado permitiria que', INT(10), 'vocês me atrapalhassem—o SUPERIOR dele—enquanto', INT(10), 'estou focado no meu trabalho?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.9159998893737793), FLOAT(301.4559326171875), FLOAT(0.2799999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.840999603271484), FLOAT(-49.024993896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5309996604919434), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9679999351501465), FLOAT(301.4569091796875), FLOAT(0.3399999141693115), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', INT(11), INT(41116), 'Esses atos são exatamente o que os Executores costumam', INT(10), 'fazer, pelo que a gente sabe.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2'])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_2#B_0>', INT(11), INT(41117), 'Além disso, foi você quem apostou tudo transformando', INT(10), 'isto aqui num jogo gigante, vovô.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_0#B_0>', INT(11), INT(41118), 'Em que mundo, real ou virtual, tornar o jogo impossível', INT(10), 'de vencer no último segundo ia colar?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.7829999923706055), FLOAT(301.64892578125), FLOAT(1.3220000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.159000396728516), FLOAT(-10.664997100830078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0349998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7829999923706055), FLOAT(301.636962890625), FLOAT(1.3249998092651367), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2109999656677246), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(5), '<#E[3]#M_2#B_0>', INT(11), INT(41119), 'Um ponto pertinente, F. Novartis.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', INT(11), INT(41120), 'Talvez você pudesse aprender uma ou duas lições sobre', INT(10), 'integridade com a falecida santa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.8489990234375), FLOAT(301.48291015625), FLOAT(-7.993000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.800998687744141), FLOAT(125.57498168945312), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9849998950958252), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.819999694824219), FLOAT(301.4859619140625), FLOAT(-8.03499984741211), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.640998840332031), FLOAT(122.45498657226562), FLOAT(2.0), INT(20), INT(2), INT(-1)])
    CallFunction("chr_look_chr", [INT(181), INT(5), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(41121), 'C-Cale essa boca! Pensei que perder sua', INT(10), 'Estigma deixaria você menos afiado!'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKintyoTeburi'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_4#G[6]#M_6#B_0#S_1>', INT(11), INT(41122), 'E no entanto, você e todos esses malditos pupilos que', INT(10), 'você criou só atrapalharam nossos planos por', INT(10), 'toda parte!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', INT(11), INT(41123), 'O que posso dizer? O Mestre Bergard nunca falha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.479999542236328), FLOAT(301.3189697265625), FLOAT(-0.7630000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.2789993286132812), FLOAT(-139.18499755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8509998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.4200000762939453), FLOAT(301.3218994140625), FLOAT(-0.8149998188018799), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_look_chr", [INT(2), INT(5), FLOAT(0.5)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuRyote'])
    Command("Cmd_text_06", [INT(2), '<#E_0#M_0#B_0>', INT(11), INT(41124), 'O discípulo dele na Classe VII também é bem incrível,', INT(10), 'pelo que ouvi!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(41125), 'Dizem até que ele tem uma conexão distante com', INT(10), 'os Kruga!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(2), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(2), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvSianEnd'])
    CallFunction("chr_turn_to", [INT(11), FLOAT(229.04595947265625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(19), FLOAT(224.60699462890625), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(37.21699523925781), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_look_chr", [INT(12), INT(2), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(12), FLOAT(67.64599609375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(12), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(41126), 'Não me diga... Estamos falando do Oitavo', INT(10), 'Dominion da igreja, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_0#M_0#B_0>', INT(11), INT(41127), 'Se ele é amigo do Rean, isso desperta minha curiosidade', INT(10), 'ainda mais.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_wait_turn", [INT(11)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.3359999656677246), FLOAT(301.35693359375), FLOAT(-0.5779998302459717), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.3799999952316284), FLOAT(301.4840087890625), FLOAT(-2.6009998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.10999998450279236), FLOAT(301.31591796875), FLOAT(-0.5920000076293945), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_look_chr", [INT(11), INT(12), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(12), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(12), FLOAT(0.5)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(11), '<#E[110[autoE0]]#M_A#B_0>', INT(11), INT(41128), 'Tive o prazer de conhecê-lo uma vez. Para alguém', INT(10), 'mais jovem que eu, ele é bem composto e maduro.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(41129), 'Hihi. E mais proativo em trabalhar com a', INT(10), 'guilda do que seus colegas Dominions, pelo jeito.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.0920000076293945), FLOAT(301.4439697265625), FLOAT(-2.3409996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.120998382568359), FLOAT(133.4549560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7649993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.1359996795654297), FLOAT(301.44189453125), FLOAT(-2.2950000762939453), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(181), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(181), '#L_4#G[6]#M[F]#B_0#S_1'])
    CallFunction("chr_look_chr", [INT(181), INT(11), FLOAT(0.5)])
    CallFunction("EMO_MUKA", [INT(181), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(41130), 'Não existe um pingo de urgência entre vocês?!', INT(10), 'Este não é lugar para essa conversa fiada!'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_chr", [INT(0), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.5), INT(3)])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(181), FLOAT(0.5)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuRyoteEnd'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2End'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiEnd'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_face", [INT(0), '#E[3]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(0.7739999294281006), FLOAT(301.552978515625), FLOAT(-0.7730000019073486), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.800998687744141), FLOAT(-23.06499481201172), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9839999675750732), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.053999900817871), FLOAT(300.0), FLOAT(-0.2329999804496765), FLOAT(129.94696044921875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.4069995880126953), FLOAT(300.0), FLOAT(-1.8489999771118164), FLOAT(123.91497802734375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-0.5999999046325684), FLOAT(300.0), FLOAT(-0.29600000381469727), FLOAT(133.20098876953125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.677999496459961), FLOAT(300.0), FLOAT(-1.550999641418457), FLOAT(116.260986328125)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.0989999771118164), FLOAT(300.0), FLOAT(-1.4029998779296875), FLOAT(129.8509521484375)])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(0), '<#E_J#M_0#B_0>', INT(11), INT(41131), 'Ah, é? Então que tal você fechar o bico', INT(10), 'e deixar a gente ir pra luta contra o chefão?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#E_6#M[2]#B_0>', INT(11), INT(41132), 'Rrgh...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.3969998359680176), FLOAT(301.385009765625), FLOAT(-1.8550000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.078998565673828), FLOAT(-84.02499389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2989997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(10), '<#E[1]#M_2#B_0>', INT(11), INT(41133), 'Verdade seja dita, as coisas que você está pesquisando', INT(10), 'não são prioridade pra gente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_0#B_0>', INT(11), INT(41134), 'Ainda assim, estamos em missão: e ela é devolver a', INT(10), 'propriedade que você roubou aos donos legítimos!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.7149999141693115), FLOAT(301.3800048828125), FLOAT(1.6319999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.041000366210938), FLOAT(-16.024993896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0369997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(4), '<#E[3]#M_2#B_0>', INT(11), INT(41135), 'Fico imaginando o que você poderia querer com dados', INT(10), 'que não são mais analisáveis que um artefato...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', INT(11), INT(41136), 'Mas podemos verificar o certo e o errado das suas', INT(10), 'intenções depois que nosso 4SPG estiver completo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.023999996483325958), FLOAT(301.4139404296875), FLOAT(0.8639998435974121), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.041000366210938), FLOAT(-67.2249755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9889998435974121), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', INT(11), INT(41137), 'Uma intervenção de gestão de crise pode ser necessária,', INT(10), 'caso elas envolvam tecnologia proibida.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_lookat", [FLOAT(7.730998992919922), FLOAT(301.510986328125), FLOAT(-7.9889984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.440999984741211), FLOAT(-139.06500244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8019998073577881), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.760000228881836), FLOAT(301.511962890625), FLOAT(-8.014999389648438), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(181), INT(6), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#E[#30sK]#M[2]#B_0>', INT(11), INT(41138), '<W500>...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(181), INT(-4), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(181), '#E[#20s3]#M_2#B_0'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKintyoEnd', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(8.016998291015625), FLOAT(301.5809326171875), FLOAT(-8.009998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.5989990234375), FLOAT(165.3349609375), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8959999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.018997192382812), FLOAT(301.5509033203125), FLOAT(-8.016998291015625), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.638999938964844), FLOAT(155.13494873046875), FLOAT(-4.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.375), INT(25), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(25), INT(2), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5002), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_dir", [INT(181), INT(-14), INT(0), FLOAT(1.6999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_4#B_0>', INT(11), INT(41139), 'Heh heh heh heh... Como armamento nuclear, por', INT(10), 'exemplo?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(0), FLOAT(1.0999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#E[3#420w#40sK]#M_4#B_0>', INT(11), INT(41140), 'Não sou muito seletivo quando se trata de', INT(10), 'tecnologia, mas também não tenho muito zelo', INT(10), 'pelas suas aplicações práticas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', INT(11), INT(41141), 'Não tem...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.006999999284744263), FLOAT(301.3389892578125), FLOAT(-0.6189999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.19099998474121094), FLOAT(301.4869384765625), FLOAT(-2.545999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.19999998807907104), FLOAT(301.2958984375), FLOAT(-0.6489999294281006), INT(25), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.2329999804496765), FLOAT(301.5050048828125), FLOAT(-2.594999313354492), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("CHR_ERASE", [INT(0)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', INT(11), INT(41142), 'Pode ser... Dizem que ele perdeu todo o interesse em', INT(10), 'artefatos nucleares depois de replicar um com sucesso.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(19), '<#E[3]#M_2#B_0>', INT(11), INT(41143), 'De fato... O homem pode ser retorcido, mas como cientista,', INT(10), 'dificilmente é o que eu chamaria de complicado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', INT(11), INT(41144), 'Não importa a tecnologia, ele é rápido em analisar com', INT(10), 'arrogância, aprimorar e abandonar, nessa ordem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.4709997177124023), FLOAT(301.333984375), FLOAT(1.0169997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.680999755859375), FLOAT(-61.82499694824219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8949999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.8809995651245117), FLOAT(-71.54498291015625), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_2#B_0>', INT(11), INT(41145), 'Parece instintivo para um chefão do crime.', INT(10), 'Embora soe um tanto quanto sem ambição.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(181), INT(159), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_2#B_0>', INT(11), INT(41146), 'Me parece que ele tem isso em comum com aqueles', INT(10), 'três famosos discípu—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.968999862670898), FLOAT(301.5489501953125), FLOAT(-7.980998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.441997528076172), FLOAT(301.5579833984375), FLOAT(-7.518999099731445), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(13.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.01199722290039), FLOAT(301.5489501953125), FLOAT(-8.020999908447266), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(181), '#E[D]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(181), INT(-20), INT(0), FLOAT(2.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(181), '<#E[D]#M_2#B_0#S_1>', INT(11), INT(41147), '<W400>Rrgh... Não...se...', INT(10), '<w1800><W1000><S5>ATREVA a me misturar com aquela gente!'])
    CallFunction("wait", [FLOAT(3.5)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKintyoTeburi', FLOAT(0.3999999761581421), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.822999954223633), FLOAT(301.4669189453125), FLOAT(-7.977998733520508), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.607999801635742), FLOAT(133.38397216796875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4909999370574951), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.802999496459961), FLOAT(301.4989013671875), FLOAT(-8.076000213623047), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.041000366210938), FLOAT(133.2149658203125), FLOAT(5.0), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.4950000047683716), FLOAT(0.6999998092651367), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), FLOAT(2.0), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(181), '#L_7#G[6]#M_6#B_0#S_1'])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("camera_vibrate", [FLOAT(0.03999999165534973), FLOAT(0.03999999165534973), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.5369999408721924), FLOAT(301.5169677734375), FLOAT(-0.7289998531341553), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.520999908447266), FLOAT(-43.42498779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(159), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(159), '<#L_7#G[4]#M[2]#B_0#S_1>', INT(11), INT(41148), '...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_chr", [INT(0), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.5), INT(3)])
    CallFunction("chr_face", [INT(0), '#E[1]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E[9#120w8[autoE8]]#M_2#B_0>', INT(11), INT(41149), 'Opa, calma lá, não vá arrancar a cabeça da novata.', INT(10), 'A garota é jovem o bastante pra ser sua neta.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.239999771118164), FLOAT(301.409912109375), FLOAT(-0.7239999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.201000213623047), FLOAT(-110.50497436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8269996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.2679996490478516), FLOAT(301.409912109375), FLOAT(-0.6489999294281006), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvTeukase'])
    Command("Cmd_text_06", [INT(12), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(41150), 'É, fica na manha, Professor. Sua pose de cientista', INT(10), 'maluco é mais "top" assim, lembra?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E[1]#M_2#B_0>', INT(11), INT(41151), 'Assim como aquela garota Ulrika disse...<w1700> Pera, você', INT(10), 'estava lá naquela hora?'])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(11), INT(12), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.5149998664855957), FLOAT(301.554931640625), FLOAT(1.0029997825622559), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.8389997482299805), FLOAT(4.215000152587891), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0419998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.6079998016357422), FLOAT(301.5499267578125), FLOAT(0.996999979019165), INT(18), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9589996337890625), FLOAT(2.2950000762939453), FLOAT(-0.0), INT(18), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvTeukaseEnd'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvKintyoEnd'])
    CallFunction("chr_set_pos", [INT(181), FLOAT(7.517999649047852), FLOAT(300.0299072265625), FLOAT(-7.495998382568359), FLOAT(315.0)])
    CallFunction("chr_set_flag", [INT(5), INT(16)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', INT(11), INT(41152), '(O que causou isso...? O humor dele virou num', INT(10), 'piscar de olhos.)'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(5), '<#E[3]#M_2#B_0>', INT(11), INT(41153), '(Isso é uma tendência antiga dele. Ele detesta—', INT(10), 'ou melhor, abomina totalmente ser comparado aos', INT(10), 'três discípulos.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.2369999885559082), FLOAT(301.501953125), FLOAT(1.3680000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.560997009277344), FLOAT(-55.30499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.1959996223449707), FLOAT(301.4989013671875), FLOAT(1.2979998588562012), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E[998]#M_2#B_0>', INT(11), INT(41154), '(E-Entendi... Mas por que reagir tão forte...?)'])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("chr_face", [INT(4), '#E[998]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(181), FLOAT(0.5999999046325684)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(7), INT(0)])
    CallFunction("camera_lookat", [FLOAT(7.278999328613281), FLOAT(301.345947265625), FLOAT(-7.271999359130859), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(34.32099914550781), FLOAT(-66.864990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3350000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.279998779296875), FLOAT(301.39599609375), FLOAT(-7.303998947143555), INT(17), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.240997314453125), FLOAT(-74.9849853515625), FLOAT(-0.0), INT(17), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0399999618530273), INT(17), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(17), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.5)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvOdorokiEnd'])
    CallFunction("chr_look_dir", [INT(181), INT(-35), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvRyoteMiru', INT(-1), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#E[#40s3]#M_4#B_0>', INT(11), INT(41155), 'Suponho que não posso desprezar a Hamilton como sem', INT(10), 'iniciativa, considerando seus esforços atuais.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("SOUND_PLAY_BGM", [INT(5032), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(7.369998931884766), FLOAT(301.4468994140625), FLOAT(-7.406999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-33.39898681640625), FLOAT(135.85498046875), FLOAT(-12.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2579998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.358999252319336), FLOAT(301.48291015625), FLOAT(-7.380998611450195), INT(33), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-33.14898681640625), FLOAT(130.989990234375), FLOAT(4.0), INT(33), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9459998607635498), INT(33), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(33), INT(2), INT(-1)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#E[#30s3#400w#3sD]#M_2#B_0>', INT(11), INT(41156), '<W500>E ainda assim, a mulher é deficiente em todos os aspectos.', INT(10), '<w1500><W1000>Totalmente, <w400>categoricamente, <w600>incontestavelmente <w800>deficiente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L[#20s7]#G[#20s3]#M_2#B_0>', INT(11), INT(41157), '<W800>Suas aptidões, sejam inatas ou adquiridas, carecem', INT(10), 'absurdamente de perspicácia, discernimento', INT(10), 'e engenhosidade!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L[#30s4]#G[#30s6]#M_2#B_0>', INT(11), INT(41158), '<W600>Que alguém tão desqualificada ouse se chamar', INT(10), 'de aluna de C. Epstein...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0>', INT(11), INT(41159), 'Hã...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', INT(11), INT(41160), 'Professor... Aonde você quer chegar?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.0)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvRyoteMiruEnd', INT(-1), FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(181), '#E[#60s3]#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to", [INT(181), FLOAT(135.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(181)])
    CallFunction("camera_lookat", [FLOAT(7.576999664306641), FLOAT(301.4219970703125), FLOAT(-7.536998748779297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.278999328613281), FLOAT(135.239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.405999183654785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.566999435424805), FLOAT(301.5189208984375), FLOAT(-7.508998870849609), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.999000549316406), FLOAT(135.0), FLOAT(-0.0), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.090999603271484), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv00435'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("map_obj_set_alpha", ['EV_foothold_00', FLOAT(0.0), FLOAT(0.5), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_00', 'close', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_display_00', 'close', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_turn_to", [INT(181), FLOAT(101.31500244140625), multiply(FLOAT(120.0), FLOAT(0.5)), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("MAPOBJ_ENABLE", ['EV_foothold_01'])
    CallFunction("MAPOBJ_ENABLE", ['EV_monitor_01'])
    CallFunction("MAPOBJ_ENABLE", ['EV_display_01'])
    CallFunction("map_obj_set_alpha", ['EV_foothold_01', FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_foothold_01', 'down_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_01', 'close_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'close_c', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_set_alpha", ['EV_foothold_01', FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_01', 'open', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.987998962402344), FLOAT(301.708984375), FLOAT(-6.980998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.461999893188477), FLOAT(301.073974609375), FLOAT(-7.091999053955078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.984996795654297), FLOAT(302.097900390625), FLOAT(-7.275999069213867), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(17.919998168945312), FLOAT(305.990966796875), FLOAT(-7.982999801635742), FLOAT(0.5), INT(3)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'open', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.8999996185302734)])
    Command("SetAnimation", [INT(181), INT(3), 'AniAttachEqu0260'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv40955'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.128997802734375), FLOAT(301.4949951171875), FLOAT(-7.385000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.518999099731445), FLOAT(8.294998168945312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6669998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_2#B_0>', INT(11), INT(41161), 'Essa conversa acaba agora. Já que insistem tanto numa', INT(10), 'batalha com o guardião final, terei o prazer de atender.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.563999176025391), FLOAT(301.5408935546875), FLOAT(-7.590000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.798999786376953), FLOAT(-119.2249755859375), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.191999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("sound_stop_bgm", [INT(10), INT(0)])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(-20), FLOAT(1.1999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#E_6#M_4#B[7]>', INT(11), INT(41162), 'Porém, ela pode se provar o que alguém chamaria de', INT(10), '"armada CONTRA vocês".'])
    CallFunction("wait", [FLOAT(5.19999885559082)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv40956'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41170), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.4620000123977661), FLOAT(301.512939453125), FLOAT(-0.8190000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.440998077392578), FLOAT(-69.30499267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1419997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[1]#M[2]#B_0>', INT(11), INT(41163), '...?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#L_7#G[1]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(2), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_look_ik_influence", [INT(2), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(12), INT(62990), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_look_ik_influence", [INT(12), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-2.054999351501465), FLOAT(301.3289794921875), FLOAT(-0.22200000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.440994262695312), FLOAT(-22.86499786376953), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9549999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.043999671936035), FLOAT(301.31494140625), FLOAT(-0.22499996423721313), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.600997924804688), FLOAT(-17.784996032714844), FLOAT(-0.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3569998741149902), INT(3), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0>', INT(11), INT(41164), 'Algo vindo às 10 horas!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.7239999771118164), FLOAT(303.053955078125), FLOAT(-2.2659997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-27.197998046875), FLOAT(173.60894775390625), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.217998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.5119998455047607), FLOAT(303.27099609375), FLOAT(-2.234999656677246), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-28.086997985839844), FLOAT(171.2869873046875), FLOAT(-4.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.0579986572265625), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvAPL02', INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(62990), INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.5)])
    Command("SetAnimation", [INT(181), INT(3), 'AniDetachEqu0260'])
    Command("SetAnimation", [INT(181), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.5)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(0.6989998817443848), FLOAT(300.0), FLOAT(-0.7400000095367432), FLOAT(161.45794677734375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.053999900817871), FLOAT(300.0), FLOAT(-0.2329999804496765), FLOAT(152.9169921875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.315999984741211), FLOAT(300.0), FLOAT(0.056999996304512024), FLOAT(161.30596923828125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.6659998893737793), FLOAT(300.0), FLOAT(1.5899996757507324), FLOAT(163.8489990234375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(1.7039999961853027), FLOAT(300.0), FLOAT(1.372999668121338), FLOAT(167.94696044921875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.09000000357627869), FLOAT(300.0), FLOAT(0.9289999008178711), FLOAT(167.51495361328125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.4069995880126953), FLOAT(300.0), FLOAT(-1.8489999771118164), FLOAT(150.636962890625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-0.5999999046325684), FLOAT(300.0), FLOAT(-0.29600000381469727), FLOAT(157.1219482421875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.677999496459961), FLOAT(300.0), FLOAT(-1.550999641418457), FLOAT(154.5009765625)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.3999999761581421), FLOAT(300.0), FLOAT(-1.4069995880126953), FLOAT(155.08197021484375)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-1.4670000076293945), FLOAT(300.0), FLOAT(1.056999683380127), FLOAT(161.66094970703125)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("chr_set_alpha", [INT(62990), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[1]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(159), INT(62990), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(3), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(6), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(4), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(10), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(5), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(19), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(159), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(62990), INT(0), INT(5), INT(0), INT(0), INT(0), INT(0), INT(10), INT(10), INT(10), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(500), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(500), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("sound_play_se", [INT(42152), FLOAT(2.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3004), INT(503), INT(62990), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(3), INT(3), INT(3), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.106998443603516), FLOAT(331.1619873046875), FLOAT(-43.477996826171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(37.36199951171875), FLOAT(-10.190998077392578), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0889997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.119998931884766), FLOAT(330.8189697265625), FLOAT(-43.72999572753906), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(36.72200012207031), FLOAT(-12.55099868774414), FLOAT(-4.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.965999603271484), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.69999694824219), INT(3), INT(2), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(400), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.5), FLOAT(1.5), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_animeclip_speed", [INT(62990), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("sound_stop_se", [INT(42152), INT(2)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(62990), INT(1), FLOAT(2.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(2.5), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_set_animeclip_speed", [INT(62990), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_battle_bgmset", [INT(13), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.120998382568359), FLOAT(338.19091796875), FLOAT(-43.27099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.95800018310547), FLOAT(134.76898193359375), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.07499885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.066999435424805), FLOAT(336.669921875), FLOAT(-43.88099670410156), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.117996215820312), FLOAT(159.12896728515625), FLOAT(5.0), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.38699722290039), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.69999694824219), FLOAT(3.5), INT(2), INT(-1)])
    CallFunction("screen_blur_set_camera", [INT(1200), FLOAT(0.8999998569488525), FLOAT(0.0), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.5), INT(0)])
    CallFunction("sound_play_se", [INT(41243), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41580), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_move_to", [INT(62990), FLOAT(1.5), FLOAT(300.0), FLOAT(-11.0), FLOAT(15.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(62990), INT(3), INT(3)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.10099998116493225), FLOAT(303.031005859375), FLOAT(-1.5179996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-32.19898986816406), FLOAT(170.3349609375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.005998611450195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-32.19898986816406), FLOAT(170.3349609375), FLOAT(-8.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.406000137329102), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(62990), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("map_obj_play_animeclip", ['EV_foothold_01', 'wait', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41624), FLOAT(6.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(41165), '*engasgando em pânico* M-Minha nossa senhora...!'])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_2#B_0#S_1>', INT(11), INT(41166), 'Merda... Esse negócio parece mais um demônio do que', INT(10), 'um robô!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.41999995708465576), FLOAT(301.4429931640625), FLOAT(-0.035999998450279236), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.76099967956543), FLOAT(10.21500015258789), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3859996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.35899996757507324), FLOAT(301.469970703125), FLOAT(-0.03999999165534973), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.800998687744141), FLOAT(8.77499771118164), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.4219999313354492), FLOAT(300.0), FLOAT(-2.196000099182129), FLOAT(150.636962890625)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.5449998378753662), FLOAT(300.0), FLOAT(-1.5039997100830078), FLOAT(155.08197021484375)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(11), '<#L_7#G[3]#M_2#B_0#S_1>', INT(11), INT(41167), 'Versões diferentes desse construto foram usadas em', INT(10), 'Crossbell e no Império...'])
    CallFunction("wait_prompt", [])
    CallFunction("game_unlock_timely_words", [INT(213)])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0>', INT(11), INT(41168), 'Você se refere aos Aions—mas esse não é uma das três', INT(10), 'variantes confirmadas até agora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.4759998321533203), FLOAT(301.344970703125), FLOAT(1.061999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.041000366210938), FLOAT(-43.584991455078125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9700000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.20099639892578), FLOAT(-27.904998779296875), FLOAT(3.0), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("CHR_SHOW", [INT(162)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(-1.4670000076293945), FLOAT(300.0), FLOAT(1.056999683380127), FLOAT(161.66094970703125)])
    Command("SetAnimation", [INT(162), INT(3), 'PlayDefaultEffect'])
    Command("SetAnimation", [INT(162), INT(2), 'AniEvArmed', INT(0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(159), '<#L_7#G[1]#M_2#B_0>', INT(11), INT(41169), 'Ouvi falar disso depois de entrar para a sociedade!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(41170), 'Um modelo sucessor aos Tipos-α, β e γ está em', INT(10), 'desenvolvimento há alguns anos!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.9149999618530273), FLOAT(301.367919921875), FLOAT(-1.5379996299743652), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.6409997940063477), FLOAT(-81.46499633789062), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5319995880126953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.994999885559082), FLOAT(301.4239501953125), FLOAT(-1.616999626159668), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.9609994888305664), FLOAT(-82.26498413085938), FLOAT(3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4159998893737793), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(19), '<#E_6#M_2#B_0>', INT(11), INT(41171), 'Evidentemente... Mas tem algo a mais nele...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(-2.682999610900879), FLOAT(301.48291015625), FLOAT(-1.4930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(22.600997924804688), FLOAT(-7.784999847412109), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9570000171661377), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.6539993286132812), FLOAT(301.471923828125), FLOAT(-1.494999885559082), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(24.560997009277344), FLOAT(-4.184999465942383), FLOAT(-3.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2589998245239258), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(12), '<#E[7#170w6]#M_4#B_0>', INT(11), INT(41172), 'Heheh... Não fica mais emocionante que isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.376999855041504), FLOAT(311.85498046875), FLOAT(-10.625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.319000244140625), FLOAT(177.094970703125), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.363998413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_set_alpha", [INT(181), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(181), FLOAT(17.949996948242188), FLOAT(305.0299072265625), FLOAT(-7.954999923706055), FLOAT(294.1229248046875)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.026000000536441803), FLOAT(300.0), FLOAT(0.026000000536441803), FLOAT(167.3599853515625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-5.44999885559082), FLOAT(300.0), FLOAT(1.4179997444152832), FLOAT(153.2760009765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.751999855041504), FLOAT(300.0), FLOAT(1.5739998817443848), FLOAT(170.77099609375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(2.3289995193481445), FLOAT(300.0), FLOAT(4.3209991455078125), FLOAT(172.2869873046875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(3.9029998779296875), FLOAT(300.0), FLOAT(3.505000114440918), FLOAT(171.33294677734375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.0299999937415123), FLOAT(300.0), FLOAT(3.158999443054199), FLOAT(167.51495361328125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-4.104000091552734), FLOAT(300.0), FLOAT(-1.1369996070861816), FLOAT(151.77398681640625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-3.290999412536621), FLOAT(300.0), FLOAT(1.1589999198913574), FLOAT(149.22296142578125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-6.46099853515625), FLOAT(300.0), FLOAT(-0.6919999122619629), FLOAT(146.095947265625)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-1.860999584197998), FLOAT(300.0), FLOAT(-0.5869998931884766), FLOAT(161.4119873046875)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-2.0), FLOAT(300.0), FLOAT(3.578000068664551), FLOAT(161.66094970703125)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(-2.0), FLOAT(300.0), FLOAT(3.578000068664551), FLOAT(161.66094970703125)])
    CallFunction("camera_lookat", [FLOAT(1.3569998741149902), FLOAT(311.0189208984375), FLOAT(-11.010997772216797), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.798995971679688), FLOAT(-178.78497314453125), FLOAT(-6.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(16.915000915527344), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(24.899993896484375), INT(15), INT(2), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("ui_boss_name_visual", [INT(0), 'bvis3_m3017', INT(0), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvAPL01', FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41243), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41580), FLOAT(0.0), FLOAT(0.1499999761581421), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41583), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.75), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41581), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.36199951171875), FLOAT(305.6729736328125), FLOAT(-9.11199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.560998916625977), FLOAT(-102.7449951171875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.720998764038086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.477996826171875), FLOAT(305.5699462890625), FLOAT(-9.369998931884766), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.201000213623047), FLOAT(-105.06500244140625), FLOAT(-7.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.350997924804688), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(-2), INT(181), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_alpha", [INT(181), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_4#B_0>', INT(11), INT(41173), 'Conheçam o Aion Tipo-ε: a mais nova edição da linha,', INT(10), 'programada para estrear em breve no mundo real.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#E_2#M_4#B_0>', INT(11), INT(41174), 'Embora originalmente destinado à designação de δ,', INT(10), 'seu desempenho superou expectativas a ponto de', INT(10), 'eu optar por pular uma letra.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvRyoteSiri'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(17.870994567871094), FLOAT(306.5699462890625), FLOAT(-7.969999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.558998107910156), FLOAT(151.7349853515625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.182999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.870994567871094), FLOAT(306.5479736328125), FLOAT(-7.952999114990234), INT(22), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.198997497558594), FLOAT(139.85498046875), FLOAT(-5.0), INT(22), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3309998512268066), INT(22), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(1064), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3003), INT(502), INT(181), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(181), '<#E[#60s3]#M_4#B_0>', INT(11), INT(41175), 'É esta máquina que servirá como guardião final', INT(10), 'do Nono Domínio do Grim Garten.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L[#60s7]#G[#60s4]#M_4#B_0>', INT(11), INT(41176), 'Esforcem-se ao máximo. No mínimo, sua', INT(10), 'probabilidade de sucesso deve ser maior que zero.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.899993896484375), FLOAT(306.43798828125), FLOAT(-7.939998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.798995971679688), FLOAT(118.29498291015625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.292999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(24.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.932998657226562), FLOAT(306.2899169921875), FLOAT(-7.983999252319336), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.91899871826172), FLOAT(118.77499389648438), FLOAT(-5.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.102999687194824), INT(15), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(15), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(181), '<#E[3#450w2[autoE2]]#M_4#B_0>', INT(11), INT(41177), 'Enquanto isso, retomarei minha análise—e', INT(10), 'quem sabe até dou uma ajudinha a "ele" de quebra.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.84999942779541), FLOAT(301.3629150390625), FLOAT(2.7699995040893555), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.6009998321533203), FLOAT(37.614990234375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.9039993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.11299991607666), FLOAT(301.3919677734375), FLOAT(2.797999382019043), INT(20), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.240999221801758), FLOAT(41.01499938964844), FLOAT(-5.0), INT(20), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7829999923706055), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(3), '<#E[776[autoE6]]#M_2#B_0>', INT(11), INT(41178), 'Não pense que somos presas fáceis, seu velho', INT(10), 'maluco e rabugento!'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(3), '#E_6#M_6#B_0'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_6#M_2#B_0>', INT(11), INT(41179), 'Cuidado não só com o tamanho, mas com a velocidade e', INT(10), 'os ataques traiçoeiros também!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.8579998016357422), FLOAT(301.3779296875), FLOAT(0.6699998378753662), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.080999374389648), FLOAT(-63.345001220703125), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.939999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.5689997673034668), FLOAT(301.347900390625), FLOAT(0.6719999313354492), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.520999908447266), FLOAT(-61.38499450683594), FLOAT(5.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.939999580383301), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_look_chr", [INT(3), INT(62990), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', INT(11), INT(41180), 'Se ainda não foi lançado, pode haver um ponto', INT(10), 'fraco! Vamos aguentar firme e tentar achar um!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', INT(11), INT(41181), 'Certo. Não teremos a menor chance caso contrário!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.04599998891353607), FLOAT(301.5599365234375), FLOAT(-0.09799998998641968), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.84099578857422), FLOAT(-16.7449951171875), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7519998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.02199999988079071), FLOAT(301.5780029296875), FLOAT(-0.16200000047683716), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.000999450683594), FLOAT(-14.984996795654297), FLOAT(2.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9779999256134033), INT(12), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', INT(11), INT(41182), 'Deem tudo o que têm, Soluções Arkride! Shizuna,', INT(10), 'Jorda—o mesmo vale pra vocês duas!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-5.467998504638672), FLOAT(301.197998046875), FLOAT(1.5190000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.880996704101562), FLOAT(-24.86499786376953), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0769996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.417999267578125), FLOAT(301.180908203125), FLOAT(1.4759998321533203), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.080997467041016), FLOAT(-17.50499725341797), FLOAT(-4.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.435999870300293), INT(10), INT(0), INT(-1)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWaitAction'])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0>', INT(11), INT(41183), 'Tamaam! Que o sopro da batalha preencha o combate!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-6.474998474121094), FLOAT(301.4849853515625), FLOAT(-0.6579999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.558998107910156), FLOAT(-72.50497436523438), FLOAT(6.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9619998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.455999374389648), FLOAT(301.4569091796875), FLOAT(-0.6749999523162842), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.398998260498047), FLOAT(-76.2249755859375), FLOAT(12.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2269997596740723), INT(10), INT(0), INT(-1)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWaitAction'])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvBtlWaitAction_SHIZUNA'])
    Command("Cmd_text_06", [INT(12), '<#E_6#M_4#B_0>', INT(11), INT(41184), 'Aion, Ion, Aeon, não tô nem aí, contanto que ele', INT(10), 'aguente uma briga!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.9869999885559082), FLOAT(301.3419189453125), FLOAT(3.5699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.680999755859375), FLOAT(-15.544998168945312), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7760000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.9879999160766602), FLOAT(301.3349609375), FLOAT(3.5399999618530273), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.84099578857422), FLOAT(-19.704994201660156), FLOAT(5.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0920000076293945), INT(12), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(159), '<#E[3#230w6]#M_2#B_0>', INT(11), INT(41185), 'Isso até que é bom. Me dá a chance de mostrar a', INT(10), 'um Anguis o que uma nova Executora sabe fazer!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.880998611450195), FLOAT(305.489013671875), FLOAT(-8.618999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.559000015258789), FLOAT(104.05499267578125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.469999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.69999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.9790000915527344), FLOAT(305.1739501953125), FLOAT(-10.63699722290039), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.27899932861328), FLOAT(123.9749755859375), FLOAT(12.0), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.354999542236328), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvBtlAttack5', INT(-1), FLOAT(0.6499998569488525)])
    CallFunction("sound_play_se", [INT(41285), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41084), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31e3b
    set_current_function("SB_09G_04_00_END")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_SB_09G_04_00', UNDEF(0x0), 'btl_SB_09G_04_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions SB_09G_04_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_SB_09G_04_00', 'btl_SB_09G_04_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x31e6b
    set_current_function("SB_09G_04_01")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(2073), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7709999084472656), UNDEF(0x0), FLOAT(303.323974609375), UNDEF(0x0), FLOAT(-12.407997131347656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.039997100830078), UNDEF(0x0), FLOAT(169.32000732421875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.64699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_5_10', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_5_10_01', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'vis3_1505', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_044', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3grim__090', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/ev3etc_00', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/ev3my09G_04_01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/ev3my09G_04_01_00', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'event/ev3my09G_04_01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/ev3my09G_04_01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'event/ev3my09G_04_01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/ev3my09G_04_01_03b', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'event/ev3vis_01', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/ev3my09G_04_01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon3017', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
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
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E_6#M[E+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(162), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.982999801635742), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-3.423999786376953), UNDEF(0x0), FLOAT(167.3599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.440999984741211), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-2.0319995880126953), UNDEF(0x0), FLOAT(153.2760009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(4.76099967956543), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-1.875999927520752), UNDEF(0x0), FLOAT(170.77099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(5.33799934387207), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.870999813079834), UNDEF(0x0), FLOAT(172.2869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(6.911998748779297), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(171.33294677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.9790000915527344), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-0.29100000858306885), UNDEF(0x0), FLOAT(167.51495361328125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-1.0949997901916504), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-4.586999893188477), UNDEF(0x0), FLOAT(151.77398681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.28199994564056396), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-2.290999412536621), UNDEF(0x0), FLOAT(149.22296142578125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-3.4519996643066406), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-4.142000198364258), UNDEF(0x0), FLOAT(146.095947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(1.1479997634887695), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-4.036998748779297), UNDEF(0x0), FLOAT(161.4119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.0089998245239258), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.12799996137619019), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(1.0089998245239258), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(0.12799996137619019), UNDEF(0x0), FLOAT(161.66094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(18.01099395751953), UNDEF(0x0), FLOAT(305.0299072265625), UNDEF(0x0), FLOAT(-7.979000091552734), UNDEF(0x0), FLOAT(286.001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(19.319000244140625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.803997039794922), UNDEF(0x0), FLOAT(334.8199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(21.10699462890625), UNDEF(0x0), FLOAT(295.2569580078125), UNDEF(0x0), FLOAT(-13.871997833251953), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(4.435998916625977), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-15.479999542236328), UNDEF(0x0), FLOAT(347.48193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(503), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.180999755859375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Spine1', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35990), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41537), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), 'LeftHand', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), 'Spine4', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5034), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.90399932861328), UNDEF(0x0), FLOAT(306.544921875), UNDEF(0x0), FLOAT(-8.022998809814453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.199996948242188), UNDEF(0x0), FLOAT(130.3599853515625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.936996459960938), UNDEF(0x0), FLOAT(306.5458984375), UNDEF(0x0), FLOAT(-7.982999801635742), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.079994201660156), UNDEF(0x0), FLOAT(124.87997436523438), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41186), UNDEF(0x0), 'Hmph... Impressive, comparatively speaking. You', UNDEF(0x0), INT(10), UNDEF(0x0), 'have scored higher than anticipated, even after taking', UNDEF(0x0), INT(10), UNDEF(0x0), 'your cumulative experience into account.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(40501), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41187), UNDEF(0x0), 'Nevertheless, it would seem I made the correct choice', UNDEF(0x0), INT(10), UNDEF(0x0), 'in designing this machine to have even higher combat', UNDEF(0x0), INT(10), UNDEF(0x0), 'power than McBurn.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.680999755859375), UNDEF(0x0), FLOAT(301.3629150390625), UNDEF(0x0), FLOAT(-3.8139991760253906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.119998931884766), UNDEF(0x0), FLOAT(-96.27999877929688), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5149993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.919999599456787), UNDEF(0x0), FLOAT(301.3428955078125), UNDEF(0x0), FLOAT(-3.6499996185302734), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.15999984741211), UNDEF(0x0), FLOAT(-93.67999267578125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(118.00497436523438), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(103.92098999023438), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(121.41598510742188), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(122.93197631835938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(121.97799682617188), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(118.16000366210938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(102.41897583007812), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(108.42098999023438), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(96.74099731445312), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(112.05697631835938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(112.30599975585938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(162), UNDEF(0x0), FLOAT(112.30599975585938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41188), UNDEF(0x0), 'Unbelievable... Of all the reckless standards to shoot', UNDEF(0x0), INT(10), UNDEF(0x0), 'for...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41189), UNDEF(0x0), "The society's strongest member...or so everyone keeps", UNDEF(0x0), INT(10), UNDEF(0x0), "claimin'. You've met him before, right, Master?", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.59999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M[22[autoM2]]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.974998474121094), UNDEF(0x0), FLOAT(301.531005859375), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.119998931884766), UNDEF(0x0), FLOAT(-10.279998779296875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0789999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.599998474121094), UNDEF(0x0), FLOAT(-21.360000610351562), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3#280w2]#M_2#B[0#280w3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41190), UNDEF(0x0), 'Yes... He is not what I would strictly call human.', UNDEF(0x0), INT(10), UNDEF(0x0), 'A walking calamity would be the more fitting', UNDEF(0x0), INT(10), UNDEF(0x0), 'descriptor.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41191), UNDEF(0x0), "I've heard a fair few particulars myself... A report on", UNDEF(0x0), INT(10), UNDEF(0x0), 'him melting an Aion in the blink of an eye comes', UNDEF(0x0), INT(10), UNDEF(0x0), 'to mind.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41192), UNDEF(0x0), 'The more I learn, the more nutso this guy sounds...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41193), UNDEF(0x0), "Heehee. What I wouldn't give to meet face to face...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Or better yet, head to head.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.957000732421875), UNDEF(0x0), FLOAT(306.56396484375), UNDEF(0x0), FLOAT(-7.96299934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.284996032714844), UNDEF(0x0), FLOAT(79.07098388671875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.44499969482422), UNDEF(0x0), FLOAT(92.99099731445312), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41194), UNDEF(0x0), 'Indeed. McBurn is yet another individual who exists', UNDEF(0x0), INT(10), UNDEF(0x0), 'precisely halfway outside the laws by which Zemuria', UNDEF(0x0), INT(10), UNDEF(0x0), 'operates.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41195), UNDEF(0x0), 'He may act humanesque, but his essential nature is', UNDEF(0x0), INT(10), UNDEF(0x0), 'interminably foreign from ours.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.93000030517578), UNDEF(0x0), FLOAT(306.5859375), UNDEF(0x0), FLOAT(-7.986000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.444999694824219), UNDEF(0x0), FLOAT(108.7509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.746999979019165), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.873999834060669), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_K#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41196), UNDEF(0x0), 'To use a comparison... It is much akin to the', UNDEF(0x0), INT(10), UNDEF(0x0), "'demon lord' you harbor, Van Arkride.", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.067999839782715), UNDEF(0x0), FLOAT(301.573974609375), UNDEF(0x0), FLOAT(-3.5289993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.041000366210938), UNDEF(0x0), FLOAT(-69.0369873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0289998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.873999834060669), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[1]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41197), UNDEF(0x0), '...!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.513999938964844), UNDEF(0x0), FLOAT(301.468994140625), UNDEF(0x0), FLOAT(-1.9389996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.8769989013671875), UNDEF(0x0), FLOAT(-86.82998657226562), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2269997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3799996376037598), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41198), UNDEF(0x0), "'Demon lord'?!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41199), UNDEF(0x0), 'Bastard... What do you know about that?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.878997802734375), UNDEF(0x0), FLOAT(306.56689453125), UNDEF(0x0), FLOAT(-7.920000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.042999267578125), UNDEF(0x0), FLOAT(35.00999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8039999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.9219970703125), UNDEF(0x0), FLOAT(306.56689453125), UNDEF(0x0), FLOAT(-7.94999885559082), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.96299934387207), UNDEF(0x0), FLOAT(40.209991455078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8359999656677246), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41200), UNDEF(0x0), 'Oh, nothing extensive, rest assured. Though the', UNDEF(0x0), INT(10), UNDEF(0x0), 'myriad speculations it spurs are an abundant source of', UNDEF(0x0), INT(10), UNDEF(0x0), 'intrigue.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40sK]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_K#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41201), UNDEF(0x0), 'I must question in return, however, the extent of', UNDEF(0x0), INT(10), UNDEF(0x0), 'YOUR knowledge about this world.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40s3]#M[#40s2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetu', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5002), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.985000610351562), UNDEF(0x0), FLOAT(306.54296875), UNDEF(0x0), FLOAT(-7.935998916625977), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.56299591064453), UNDEF(0x0), FLOAT(82.44998168945312), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3550000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.95599365234375), UNDEF(0x0), FLOAT(306.4449462890625), UNDEF(0x0), FLOAT(-7.96099853515625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-32.20298767089844), UNDEF(0x0), FLOAT(87.64999389648438), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6279997825622559), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.599998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41202), UNDEF(0x0), 'What exactly was the Great Collapse that transpired', UNDEF(0x0), INT(10), UNDEF(0x0), 'twelve hundred years ago?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40s7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#40s7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41203), UNDEF(0x0), "Why are we unable to reach the 'ends of the earth,'", UNDEF(0x0), INT(10), UNDEF(0x0), 'no matter the distance one travels by sea?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L[#30s7]#G[#30s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#30s7]#G[#30s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41204), UNDEF(0x0), 'How is it that artifacts remain unanalyzable,', UNDEF(0x0), INT(10), UNDEF(0x0), 'regardless of the methods employed?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40s3]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvEnzetuEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40s2]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-80), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7170000076293945), UNDEF(0x0), FLOAT(137.00994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.486000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.099998474121094), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41205), UNDEF(0x0), 'The clues to answering those queries and more lie just', UNDEF(0x0), INT(10), UNDEF(0x0), 'beyond here—within the Abyssal Stratum.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.278999328613281), UNDEF(0x0), FLOAT(301.3739013671875), UNDEF(0x0), FLOAT(0.44499993324279785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.996997833251953), UNDEF(0x0), FLOAT(-45.34999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9529995918273926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.23699951171875), UNDEF(0x0), FLOAT(-50.470001220703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(28.964996337890625), UNDEF(0x0), FLOAT(312.3199462890625), UNDEF(0x0), FLOAT(-29.130996704101562), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41206), UNDEF(0x0), "Y-You can't be serious...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41207), UNDEF(0x0), 'A primal ground... Or, dare I say, a place that exceeds', UNDEF(0x0), INT(10), UNDEF(0x0), 'even that.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9629993438720703), UNDEF(0x0), FLOAT(301.3699951171875), UNDEF(0x0), FLOAT(-1.8959999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.636999130249023), UNDEF(0x0), FLOAT(-9.90999984741211), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.606999397277832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.880000114440918), UNDEF(0x0), FLOAT(301.3218994140625), UNDEF(0x0), FLOAT(-2.003999710083008), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.836997985839844), UNDEF(0x0), FLOAT(-11.109996795654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41208), UNDEF(0x0), 'Why would Marduk have such a thing sealed away', UNDEF(0x0), INT(10), UNDEF(0x0), 'here? And could it hold information on my past?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41209), UNDEF(0x0), "Yeah. Though I get the feelin' there's something", UNDEF(0x0), INT(10), UNDEF(0x0), 'beyond even Marduk at work here.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41210), UNDEF(0x0), "(Mare-Bear's true identity is probably in there, too...", UNDEF(0x0), INT(10), UNDEF(0x0), "But if all that's really the case, then...)", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1419992446899414), UNDEF(0x0), FLOAT(301.593994140625), UNDEF(0x0), FLOAT(-3.5099992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.882999420166016), UNDEF(0x0), FLOAT(8.489997863769531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8929998874664307), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41211), UNDEF(0x0), 'Just to be sure: does this mean it can also unveil who', UNDEF(0x0), INT(10), UNDEF(0x0), 'you really are, F. Novartis?', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.958999633789062), UNDEF(0x0), FLOAT(306.5709228515625), UNDEF(0x0), FLOAT(-7.96099853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-30.08300018310547), UNDEF(0x0), FLOAT(96.20999145507812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2809996604919434), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.95099639892578), UNDEF(0x0), FLOAT(306.583984375), UNDEF(0x0), FLOAT(-7.96099853515625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0439996719360352), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[332]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[3]#M[2]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41212), UNDEF(0x0), '<S5>...!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(301.2789306640625), UNDEF(0x0), FLOAT(-3.9369993209838867), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.437000274658203), UNDEF(0x0), FLOAT(-97.91000366210938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7880001068115234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41213), UNDEF(0x0), 'Now that you mention it, Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41214), UNDEF(0x0), "There're barely any details about him out there, huh?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2709999084472656), UNDEF(0x0), FLOAT(301.4630126953125), UNDEF(0x0), FLOAT(-2.280999183654785), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.996997833251953), UNDEF(0x0), FLOAT(-49.18998718261719), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9709999561309814), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.07699966430664), UNDEF(0x0), FLOAT(-37.470001220703125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41215), UNDEF(0x0), "Even the guild doesn't understand how his archaisms", UNDEF(0x0), INT(10), UNDEF(0x0), 'and other technologies always seem to be several steps', UNDEF(0x0), INT(10), UNDEF(0x0), 'ahead of modern civilization.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41216), UNDEF(0x0), "Yet, it doesn't seem to be the result of him making", UNDEF(0x0), INT(10), UNDEF(0x0), 'use of artifacts.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.11199951171875), UNDEF(0x0), FLOAT(301.4110107421875), UNDEF(0x0), FLOAT(-0.6549999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.517000198364258), UNDEF(0x0), FLOAT(-123.06997680664062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1510000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.028999328613281), UNDEF(0x0), FLOAT(301.4359130859375), UNDEF(0x0), FLOAT(-0.8279998302459717), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.996999740600586), UNDEF(0x0), FLOAT(-124.50997924804688), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41217), UNDEF(0x0), "However much he's employed that covert engineering", UNDEF(0x0), INT(10), UNDEF(0x0), "network of his, the Thirteen Factories alone can't", UNDEF(0x0), INT(10), UNDEF(0x0), 'sufficiently explain his inventions.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41218), UNDEF(0x0), "Heh... I've got a hunch the nitty-gritty of that is what", UNDEF(0x0), INT(10), UNDEF(0x0), 'this whole thing was all about.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.893997192382812), UNDEF(0x0), FLOAT(306.4039306640625), UNDEF(0x0), FLOAT(-8.015998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.282997131347656), UNDEF(0x0), FLOAT(141.72998046875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.186999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.916000366210938), UNDEF(0x0), FLOAT(306.5439453125), UNDEF(0x0), FLOAT(-7.954999923706055), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.642997741699219), UNDEF(0x0), FLOAT(133.52996826171875), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.744999885559082), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#30s7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#30s7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41219), UNDEF(0x0), "<W600>Yes, very much so... You've not the faintest idea how", UNDEF(0x0), INT(10), UNDEF(0x0), "long I've spent waiting, yearning for this moment...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#30sD]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41220), UNDEF(0x0), "<W600>And, oh, how alienating it's been... As though the", UNDEF(0x0), INT(10), UNDEF(0x0), 'world—no, as though history itself were denying me', UNDEF(0x0), INT(10), UNDEF(0x0), 'at every turn...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.9219970703125), UNDEF(0x0), FLOAT(306.56298828125), UNDEF(0x0), FLOAT(-7.94999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.322998046875), UNDEF(0x0), FLOAT(106.28997802734375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7609999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.93000030517578), UNDEF(0x0), FLOAT(306.5408935546875), UNDEF(0x0), FLOAT(-7.9589996337890625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.962997436523438), UNDEF(0x0), FLOAT(107.28997802734375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.125999927520752), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41221), UNDEF(0x0), '<S5>Can you truly claim to comprehend such', UNDEF(0x0), INT(10), UNDEF(0x0), 'unmitigated solitude?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L_7#G[3]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41222), UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41223), UNDEF(0x0), "That's...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.545997619628906), UNDEF(0x0), FLOAT(306.1549072265625), UNDEF(0x0), FLOAT(-7.784999847412109), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.7969970703125), UNDEF(0x0), FLOAT(73.32998657226562), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0769996643066406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.576995849609375), UNDEF(0x0), FLOAT(306.156005859375), UNDEF(0x0), FLOAT(-7.88599967956543), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41547), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'open1', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41224), UNDEF(0x0), '<C1>Stage-0 analysis of Garten Abyssal Stratum complete.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41225), UNDEF(0x0), '<C1>Specified data sample approximating 0.000000001%', UNDEF(0x0), INT(10), UNDEF(0x0), 'of total volume successfully salvaged.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.68499755859375), UNDEF(0x0), FLOAT(306.385009765625), UNDEF(0x0), FLOAT(-7.722999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.91699981689453), UNDEF(0x0), FLOAT(-76.62997436523438), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4109997749328613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6499996185302734), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(20.871994018554688), UNDEF(0x0), FLOAT(307.677978515625), UNDEF(0x0), FLOAT(-7.788999557495117), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(87.39999389648438), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[7]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41226), UNDEF(0x0), '<S5>Aha! Eureka!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41227), UNDEF(0x0), 'No need for suspense, MARS-III. Read it aloud for', UNDEF(0x0), INT(10), UNDEF(0x0), 'us here and now!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.2170000076293945), UNDEF(0x0), FLOAT(301.3209228515625), UNDEF(0x0), FLOAT(-4.123998641967773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.39699935913086), UNDEF(0x0), FLOAT(-38.029998779296875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.555999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41228), UNDEF(0x0), 'R-Read what aloud?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41229), UNDEF(0x0), "Well, I think we're just about to find out...!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.944000244140625), UNDEF(0x0), FLOAT(307.6708984375), UNDEF(0x0), FLOAT(-7.96299934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.08300018310547), UNDEF(0x0), FLOAT(58.84999084472656), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.257999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.861000061035156), UNDEF(0x0), FLOAT(307.6339111328125), UNDEF(0x0), FLOAT(-7.810998916625977), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.12299346923828), UNDEF(0x0), FLOAT(65.92999267578125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.427999496459961), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41548), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'open2', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4419), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'MARS-III', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41230), UNDEF(0x0), '<C1>Personal data extracted from Septian Calendar Year', UNDEF(0x0), INT(10), UNDEF(0x0), '1154 of Grand Archive: Cycle 19,998.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.044998168945312), UNDEF(0x0), FLOAT(306.6309814453125), UNDEF(0x0), FLOAT(-7.913000106811523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.76300048828125), UNDEF(0x0), FLOAT(-64.78997802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9049999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.04199981689453), UNDEF(0x0), FLOAT(306.5849609375), UNDEF(0x0), FLOAT(-7.955999374389648), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.56299591064453), UNDEF(0x0), FLOAT(-69.47000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1449999809265137), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41231), UNDEF(0x0), '<C1>Name: Furio Novartis.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Place of Birth: North-Central Zemuria, Leman State.', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L[#20s7]#G[#20s7]#M_4#B_0#S[#20s1]', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.352998733520508), UNDEF(0x0), FLOAT(301.3919677734375), UNDEF(0x0), FLOAT(0.8320000171661377), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.836997985839844), UNDEF(0x0), FLOAT(-79.58999633789062), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9769999980926514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.47699737548828), UNDEF(0x0), FLOAT(-90.78997802734375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41232), UNDEF(0x0), '<C1>The sole immediate disciple of orbal technology', UNDEF(0x0), INT(10), UNDEF(0x0), 'founder Claude Epstein, issues over his research', UNDEF(0x0), INT(10), UNDEF(0x0), 'approaches led to his expulsion during this year.', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.19999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[4]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L_7#G[3]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L[#50s7]#G[#50s4]#M[#50s2+4]#B_0#S[#50s1]', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.83899688720703), UNDEF(0x0), FLOAT(307.5369873046875), UNDEF(0x0), FLOAT(-7.781999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.962997436523438), UNDEF(0x0), FLOAT(86.12997436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.515998840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.909996032714844), UNDEF(0x0), FLOAT(307.27099609375), UNDEF(0x0), FLOAT(-7.778999328613281), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.979999542236328), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41233), UNDEF(0x0), '<C1>After subsequently severing ties with his mentor, he', UNDEF(0x0), INT(10), UNDEF(0x0), 'then immersed himself in his own independent', UNDEF(0x0), INT(10), UNDEF(0x0), 'research.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[3]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.08599853515625), UNDEF(0x0), FLOAT(306.5029296875), UNDEF(0x0), FLOAT(-7.823999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1969995498657227), UNDEF(0x0), FLOAT(-11.189998626708984), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9670000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41234), UNDEF(0x0), "I've found it... <w1200>", UNDEF(0x0), INT(10), UNDEF(0x0), "<S5>I'VE FINALLY FOUND IT!", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01180', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.191993713378906), UNDEF(0x0), FLOAT(306.493896484375), UNDEF(0x0), FLOAT(-8.036998748779297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-35.00299072265625), UNDEF(0x0), FLOAT(36.61000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.61899995803833), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.14099884033203), UNDEF(0x0), FLOAT(306.4229736328125), UNDEF(0x0), FLOAT(-7.955999374389648), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-33.4429931640625), UNDEF(0x0), FLOAT(26.290000915527344), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8879995346069336), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[6]#M_4#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.995994567871094), UNDEF(0x0), FLOAT(306.489013671875), UNDEF(0x0), FLOAT(-7.937999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.9169921875), UNDEF(0x0), FLOAT(-83.14999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.179999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.0369873046875), UNDEF(0x0), FLOAT(-77.50997924804688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.485999584197998), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[7]#G[3#420w#30s4]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41235), UNDEF(0x0), '<S4><W800>There truly was no mistaking it...<w1100>', UNDEF(0x0), INT(10), UNDEF(0x0), '<W600>I was there... <w1500><W600>Just as I had known', UNDEF(0x0), INT(10), UNDEF(0x0), '<W1000><S5>ALL ALONG!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.354999542236328), UNDEF(0x0), FLOAT(301.4320068359375), UNDEF(0x0), FLOAT(0.8229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.482999801635742), UNDEF(0x0), FLOAT(-100.82998657226562), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0219998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.240999221801758), UNDEF(0x0), FLOAT(301.386962890625), UNDEF(0x0), FLOAT(0.7029998302459717), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.203000068664551), UNDEF(0x0), FLOAT(-103.58999633789062), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2909998893737793), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41236), UNDEF(0x0), 'Impossible...! You, the only direct disciple of', UNDEF(0x0), INT(10), UNDEF(0x0), 'Professor Epstein?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41237), UNDEF(0x0), 'Why would it even say that?! What about Gran and', UNDEF(0x0), INT(10), UNDEF(0x0), 'the others?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41238), UNDEF(0x0), "Wh-What's more, if memory serves, 1154 is the year", UNDEF(0x0), INT(10), UNDEF(0x0), 'Professor Epstein passed away...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2069997787475586), UNDEF(0x0), FLOAT(301.4039306640625), UNDEF(0x0), FLOAT(-4.039999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.282997131347656), UNDEF(0x0), FLOAT(-37.18998718261719), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.402999877929688), UNDEF(0x0), FLOAT(-45.269989013671875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L_0#G[4]#M_2#B_0#S_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41239), UNDEF(0x0), 'Would that make you his unofficial student...?<w1800>', UNDEF(0x0), INT(10), UNDEF(0x0), '(Or else... Could it be...?)', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L[117]#G[4]#M[2]#B[7]#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.072999954223633), UNDEF(0x0), FLOAT(301.5479736328125), UNDEF(0x0), FLOAT(-3.476999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.95699691772461), UNDEF(0x0), FLOAT(-52.8699951171875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8519999980926514), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.996999979019165), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[3]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[1]#M[2+4]#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41240), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4659996032714844), UNDEF(0x0), FLOAT(301.47998046875), UNDEF(0x0), FLOAT(-4.102998733520508), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.522998809814453), UNDEF(0x0), FLOAT(-116.3499755859375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0279998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4509992599487305), UNDEF(0x0), FLOAT(301.4619140625), UNDEF(0x0), FLOAT(-4.138999938964844), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.002998352050781), UNDEF(0x0), FLOAT(-118.75), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1119999885559082), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#L[#50s1#270w0]#G[#50s1#270w3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41241), UNDEF(0x0), 'The pieces are coming together... And man, they are', UNDEF(0x0), INT(10), UNDEF(0x0), 'not disappointing.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.008998870849609), UNDEF(0x0), FLOAT(301.534912109375), UNDEF(0x0), FLOAT(0.034999996423721313), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.442996978759766), UNDEF(0x0), FLOAT(-8.709999084472656), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.986000061035156), UNDEF(0x0), FLOAT(301.5369873046875), UNDEF(0x0), FLOAT(0.02799999713897705), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.562999725341797), UNDEF(0x0), FLOAT(-16.389999389648438), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_7#G[3]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41242), UNDEF(0x0), "(So this is what the solitary 'rung' recorded in the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Book of Ladder referred to...)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.988998413085938), UNDEF(0x0), FLOAT(306.5458984375), UNDEF(0x0), FLOAT(-7.948999404907227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.64299774169922), UNDEF(0x0), FLOAT(92.00997924804688), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2630000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.977996826171875), UNDEF(0x0), FLOAT(306.56689453125), UNDEF(0x0), FLOAT(-7.951000213623047), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-27.64299774169922), UNDEF(0x0), FLOAT(74.12997436523438), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.116999626159668), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(287.1820068359375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41243), UNDEF(0x0), 'Hahahahaha! Just look at you all, wholly ignorant of', UNDEF(0x0), INT(10), UNDEF(0x0), 'the significance this validation holds to me!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#40s7]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[#40s7]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41244), UNDEF(0x0), 'By contrast, I, having gained this newfound insight,', UNDEF(0x0), INT(10), UNDEF(0x0), 'now grasp the Eternal Recurrence Plan in its entirety!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L[#40s7]#G[#40s3]#M_4#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41245), UNDEF(0x0), 'Accordingly, my next natural step is to present myself', UNDEF(0x0), INT(10), UNDEF(0x0), "on the surface and interfere with Gramheart's pla—", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.90599822998047), UNDEF(0x0), FLOAT(306.5699462890625), UNDEF(0x0), FLOAT(-7.952999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.282999038696289), UNDEF(0x0), FLOAT(27.68999481201172), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8689999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.599998474121094), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(130.677978515625), UNDEF(0x0), FLOAT(229.32196044921875), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3269999027252197), UNDEF(0x0), FLOAT(0.29499995708465576), UNDEF(0x0), FLOAT(0.375), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(509), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), FLOAT(0.6449999809265137), UNDEF(0x0), FLOAT(0.3309999704360962), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(235), UNDEF(0x0), INT(255), UNDEF(0x0), INT(235), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41246), UNDEF(0x0), '<S5>I think not, Novartis.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7909998893737793), UNDEF(0x0), FLOAT(0.7869999408721924), UNDEF(0x0), FLOAT(0.7969999313354492), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.91199493408203), UNDEF(0x0), FLOAT(306.302978515625), UNDEF(0x0), FLOAT(-7.813999176025391), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.282997131347656), UNDEF(0x0), FLOAT(79.12997436523438), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.555999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.758998870849609), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L_7#G[7]#M[H]#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_monitor_01', UNDEF(0x0), 'close', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = ['EV_display_01', UNDEF(0x0), 'close', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = ['EV_foothold_01', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09170', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(510), UNDEF(0x0), INT(1024), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(18.01099395751953), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-7.974998474121094), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(42019), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.007999997586011887), UNDEF(0x0), FLOAT(1.3550000190734863), UNDEF(0x0), FLOAT(0.1029999852180481), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(57.756988525390625), UNDEF(0x0), FLOAT(84.25), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2929997444152832), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(61.9169921875), UNDEF(0x0), FLOAT(95.72998046875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9140000343322754), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41624), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(180), UNDEF(0x0), FLOAT(229.32196044921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[7]#M_2#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41247), UNDEF(0x0), '<W600>S-Sweet, merciful—wh-what are YOU doing here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42019), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(490), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.4619998931884766), UNDEF(0x0), FLOAT(301.19091796875), UNDEF(0x0), FLOAT(-2.006999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.676998138427734), UNDEF(0x0), FLOAT(-95.1099853515625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1419997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.35699462890625), UNDEF(0x0), FLOAT(-85.62997436523438), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41248), UNDEF(0x0), 'I just heard...a voice in my head?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.752998352050781), UNDEF(0x0), FLOAT(301.447998046875), UNDEF(0x0), FLOAT(-1.7739996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.516998291015625), UNDEF(0x0), FLOAT(-31.029998779296875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.35699462890625), UNDEF(0x0), FLOAT(-39.62998962402344), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41249), UNDEF(0x0), "Sounded like a woman's...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5339999198913574), UNDEF(0x0), FLOAT(301.344970703125), UNDEF(0x0), FLOAT(-0.8619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.40299999713897705), UNDEF(0x0), FLOAT(-141.8699951171875), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.163999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5669999122619629), UNDEF(0x0), FLOAT(301.302978515625), UNDEF(0x0), FLOAT(-0.5799999237060547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.36299991607666016), UNDEF(0x0), FLOAT(-139.50994873046875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2509994506835938), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40), UNDEF(0x0), INT(-60), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41250), UNDEF(0x0), 'Could it be...?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41251), UNDEF(0x0), 'Ixs and I... We only ever met her once...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1640000343322754), UNDEF(0x0), FLOAT(301.3719482421875), UNDEF(0x0), FLOAT(-4.000999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.957000732421875), UNDEF(0x0), FLOAT(-48.78999328613281), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9749999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.178999900817871), UNDEF(0x0), FLOAT(301.3919677734375), UNDEF(0x0), FLOAT(-4.024999618530273), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.436996459960938), UNDEF(0x0), FLOAT(-56.30999755859375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2890000343322754), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(18.01099395751953), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-7.974998474121094), UNDEF(0x0), FLOAT(287.1820068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[33333333332[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41252), UNDEF(0x0), 'To think she would truly present herself here...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.39599609375), UNDEF(0x0), FLOAT(300.7239990234375), UNDEF(0x0), FLOAT(-10.43899917602539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.676998138427734), UNDEF(0x0), FLOAT(148.76995849609375), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.341999053955078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.422996520996094), UNDEF(0x0), FLOAT(300.7999267578125), UNDEF(0x0), FLOAT(-10.666000366210938), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.597000122070312), UNDEF(0x0), FLOAT(149.28997802734375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0019989013671875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09171', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41111), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1024), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(6), UNDEF(0x0), INT(13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), 'Left_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.8839998245239258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(516), UNDEF(0x0), INT(1024), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(6), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), 'Right_eye', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(516), UNDEF(0x0), FLOAT(0.8839998245239258), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1024), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Center_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(507), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(154.5059814453125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.39299774169922), UNDEF(0x0), FLOAT(301.2279052734375), UNDEF(0x0), FLOAT(-10.861000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.362998962402344), UNDEF(0x0), FLOAT(-45.989990234375), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6939992904663086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.308998107910156), UNDEF(0x0), FLOAT(300.6219482421875), UNDEF(0x0), FLOAT(-10.82699966430664), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.7229995727539062), UNDEF(0x0), FLOAT(-45.75), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.294998168945312), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(500.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41138), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(300), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.319000244140625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.803997039794922), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(500), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41550), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.524999618530273), UNDEF(0x0), FLOAT(321.04296875), UNDEF(0x0), FLOAT(-4.904998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.042999267578125), UNDEF(0x0), FLOAT(-7.029998779296875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.482999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0179996490478516), UNDEF(0x0), FLOAT(310.218994140625), UNDEF(0x0), FLOAT(5.364999771118164), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-47.162994384765625), UNDEF(0x0), FLOAT(-13.90999984741211), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.52400016784668), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(1.3499999046325684), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.3309999704360962), UNDEF(0x0), FLOAT(0.5230000019073486), UNDEF(0x0), FLOAT(0.7300000190734863), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.319000244140625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.803997039794922), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(500), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.319000244140625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.803997039794922), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), FLOAT(0.5099999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.34999942779541), UNDEF(0x0), FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(2.7709999084472656), UNDEF(0x0), FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(500), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.19999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.230995178222656), UNDEF(0x0), FLOAT(300.782958984375), UNDEF(0x0), FLOAT(-11.023998260498047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.762996673583984), UNDEF(0x0), FLOAT(13.64999771118164), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.410999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.37799835205078), UNDEF(0x0), FLOAT(301.14697265625), UNDEF(0x0), FLOAT(-10.794998168945312), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.602996826171875), UNDEF(0x0), FLOAT(15.729999542236328), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.844999313354492), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.599998474121094), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(200.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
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
	array2 = [FLOAT(19.308998107910156), UNDEF(0x0), FLOAT(301.39697265625), UNDEF(0x0), FLOAT(-10.724998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.782997131347656), UNDEF(0x0), FLOAT(301.4019775390625), UNDEF(0x0), FLOAT(-10.827999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.31499481201172), UNDEF(0x0), FLOAT(301.39697265625), UNDEF(0x0), FLOAT(-10.755996704101562), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(211), UNDEF(0x0), INT(180), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), 'Woman', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41253), UNDEF(0x0), 'Novartis—you ought recall the bylaws imposed on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the Anguis.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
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
	array2 = [FLOAT(18.277000427246094), UNDEF(0x0), FLOAT(301.2059326171875), UNDEF(0x0), FLOAT(-7.906999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.354999542236328), UNDEF(0x0), FLOAT(-17.152000427246094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8849992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.06299591064453), UNDEF(0x0), FLOAT(301.365966796875), UNDEF(0x0), FLOAT(-7.9739990234375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.234999656677246), UNDEF(0x0), FLOAT(-20.191993713378906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5079998970031738), UNDEF(0x0), FLOAT(86.948974609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41254), UNDEF(0x0), 'I have shown forbearance turning a blind eye to this', UNDEF(0x0), INT(10), UNDEF(0x0), 'blackened castle...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s8]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41255), UNDEF(0x0), 'Do you intend to repay that by reneging on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'agreement I struck with President Gramheart?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L[1#200w7]#G[4]#M_6#B_0#S_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41256), UNDEF(0x0), "P-Perish the very thought! I may have said 'interfere,'", UNDEF(0x0), INT(10), UNDEF(0x0), 'but what I MEANT was assist with—', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.33300018310547), UNDEF(0x0), FLOAT(301.323974609375), UNDEF(0x0), FLOAT(-10.815998077392578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.224998474121094), UNDEF(0x0), FLOAT(126.16799926757812), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.282997131347656), UNDEF(0x0), FLOAT(301.2239990234375), UNDEF(0x0), FLOAT(-10.739997863769531), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.984996795654297), UNDEF(0x0), FLOAT(121.28799438476562), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3889999389648438), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.099998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41257), UNDEF(0x0), 'That will not do either. He and his collaborators must', UNDEF(0x0), INT(10), UNDEF(0x0), 'carry matters through by their own hands.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41258), UNDEF(0x0), 'Whether you have a role to assume will be contingent', UNDEF(0x0), INT(10), UNDEF(0x0), 'on the results of their efforts.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.138999938964844), UNDEF(0x0), FLOAT(301.5260009765625), UNDEF(0x0), FLOAT(-8.041999816894531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6349997520446777), UNDEF(0x0), FLOAT(55.88800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.07599639892578), UNDEF(0x0), FLOAT(301.5189208984375), UNDEF(0x0), FLOAT(-8.069000244140625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1549997329711914), UNDEF(0x0), FLOAT(54.447998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0169997215270996), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(124.0679931640625), UNDEF(0x0), FLOAT(257.2879638671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#70s9#170w8]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41259), UNDEF(0x0), 'Urk... B-... But I...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.274993896484375), UNDEF(0x0), FLOAT(301.4169921875), UNDEF(0x0), FLOAT(-10.726997375488281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0450000762939453), UNDEF(0x0), FLOAT(65.60800170898438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6569998264312744), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.714999198913574), UNDEF(0x0), FLOAT(56.48799133300781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s8]#M[#50sA]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(18.36199951171875), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-8.772998809814453), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(301.44091796875), UNDEF(0x0), FLOAT(-8.14699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.690998077392578), UNDEF(0x0), FLOAT(10.507999420166016), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.063995361328125), UNDEF(0x0), FLOAT(301.451904296875), UNDEF(0x0), FLOAT(-8.069999694824219), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.050998687744141), UNDEF(0x0), FLOAT(7.387998580932617), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0689997673034668), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70580', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70580', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#50s8]#M[#50s2+3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41260), UNDEF(0x0), '...Doubtless, it was elating to arrive at the answer you', UNDEF(0x0), INT(10), UNDEF(0x0), 'had sought at such length.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41261), UNDEF(0x0), 'Nevertheless, I suspect you were so engrossed in the', UNDEF(0x0), INT(10), UNDEF(0x0), "matter as to forgo over a month's worth of repose.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.21099853515625), UNDEF(0x0), FLOAT(301.387939453125), UNDEF(0x0), FLOAT(-8.413997650146484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.31499481201172), UNDEF(0x0), FLOAT(146.68798828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44599997997283936), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.154998779296875), UNDEF(0x0), FLOAT(143.36798095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.500999927520752), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#40s4]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41262), UNDEF(0x0), 'Slumber now for the time being...that I may entreat', UNDEF(0x0), INT(10), UNDEF(0x0), 'your aid once more hereafter.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(301.4979248046875), UNDEF(0x0), FLOAT(-8.057998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.56499481201172), UNDEF(0x0), FLOAT(16.847999572753906), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8459999561309814), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.055999755859375), UNDEF(0x0), FLOAT(301.4989013671875), UNDEF(0x0), FLOAT(-8.044998168945312), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41263), UNDEF(0x0), 'G-Grandmaster... Such kind words are wasted', UNDEF(0x0), INT(10), UNDEF(0x0), 'on me...', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#E[#50s9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70581', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70581', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41040), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.261993408203125), UNDEF(0x0), FLOAT(300.679931640625), UNDEF(0x0), FLOAT(-8.468997955322266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.884998321533203), UNDEF(0x0), FLOAT(54.967987060546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8090000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.164999008178711), UNDEF(0x0), FLOAT(57.12799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.056999683380127), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50sN]#M_2#B[#50s4]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41264), UNDEF(0x0), '<W700>Victory is yours... <W500>I relinquish my claim on the Grim', UNDEF(0x0), INT(10), UNDEF(0x0), 'Garten...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#40s9]#M_2#B[4]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41265), UNDEF(0x0), '<W400>As for the Abyssal Stratum... I shall leave it unlocked', UNDEF(0x0), INT(10), UNDEF(0x0), 'behind me.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#30s9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41266), UNDEF(0x0), "<W300>What follows...will hinge on today's outcome...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70582', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70582', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41040), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.745994567871094), UNDEF(0x0), FLOAT(300.1859130859375), UNDEF(0x0), FLOAT(-9.68499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.204999923706055), UNDEF(0x0), FLOAT(11.087997436523438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8939998149871826), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.769996643066406), UNDEF(0x0), FLOAT(300.135009765625), UNDEF(0x0), FLOAT(-9.711997985839844), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.364999771118164), UNDEF(0x0), FLOAT(13.927997589111328), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1539998054504395), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41024), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.97699737548828), UNDEF(0x0), FLOAT(301.3319091796875), UNDEF(0x0), FLOAT(-9.362998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.994998931884766), UNDEF(0x0), FLOAT(-55.75199890136719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5739998817443848), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.974998474121094), UNDEF(0x0), FLOAT(301.239990234375), UNDEF(0x0), FLOAT(-9.413997650146484), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.485000610351562), UNDEF(0x0), FLOAT(-68.1519775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(181), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(17.979995727539062), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-9.413997650146484), UNDEF(0x0), FLOAT(103.06597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s0]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(291.5059814453125), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5035), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.995994567871094), UNDEF(0x0), FLOAT(301.43798828125), UNDEF(0x0), FLOAT(-9.402000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.044999599456787), UNDEF(0x0), FLOAT(110.40798950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8059999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.995994567871094), UNDEF(0x0), FLOAT(301.4139404296875), UNDEF(0x0), FLOAT(-9.402999877929688), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6349992752075195), UNDEF(0x0), FLOAT(110.48797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9479999542236328), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(14), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(102.2030029296875), UNDEF(0x0), FLOAT(142.8809814453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(94.0679931640625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(603), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c5330', UNDEF(0x0), INT(1100), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), 'Grandmaster', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41267), UNDEF(0x0), 'Whether by way of introduction, or of', UNDEF(0x0), INT(10), UNDEF(0x0), 'reacquaintance...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s0]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s0]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41268), UNDEF(0x0), 'I am the head of Ouroboros—she who they call the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Grandmaster.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.946998596191406), UNDEF(0x0), FLOAT(301.39794921875), UNDEF(0x0), FLOAT(-9.404998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.044998168945312), UNDEF(0x0), FLOAT(96.46298217773438), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1729998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.959999084472656), UNDEF(0x0), FLOAT(301.35693359375), UNDEF(0x0), FLOAT(-9.39699935913086), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.644996643066406), UNDEF(0x0), FLOAT(91.4229736328125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.497999668121338), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41269), UNDEF(0x0), 'It has been merely days since our last shared presence,', UNDEF(0x0), INT(10), UNDEF(0x0), 'Jorda.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s4]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41270), UNDEF(0x0), 'But you, Renne, I scarce recognize. It was after the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Aureole incident we last spoke, correct?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2219996452331543), UNDEF(0x0), FLOAT(301.3919677734375), UNDEF(0x0), FLOAT(-4.033998489379883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.274999618530273), UNDEF(0x0), FLOAT(-14.911998748779297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0289998054504395), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2129998207092285), UNDEF(0x0), FLOAT(301.39990234375), UNDEF(0x0), FLOAT(-4.038000106811523), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7949998378753662), UNDEF(0x0), FLOAT(-23.071998596191406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9879999160766602), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#60s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41271), UNDEF(0x0), "That's right—it's been quite some time,", UNDEF(0x0), INT(10), UNDEF(0x0), 'Grandmaster.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#60s8]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41272), UNDEF(0x0), 'I believe it was just before I left the society that you', UNDEF(0x0), INT(10), UNDEF(0x0), 'materialized before me.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(301.3419189453125), UNDEF(0x0), FLOAT(0.07799997925758362), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.52499771118164), UNDEF(0x0), FLOAT(-84.83200073242188), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9449999332427979), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0379996299743652), UNDEF(0x0), FLOAT(301.3189697265625), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.924999237060547), UNDEF(0x0), FLOAT(-80.6719970703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1039996147155762), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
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
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41273), UNDEF(0x0), "You don't say... Was that how it went with Ixs, too?", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41274), UNDEF(0x0), 'Yes, although I cannot divulge the words exchanged', UNDEF(0x0), INT(10), UNDEF(0x0), 'between us.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#60s8#150w3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41275), UNDEF(0x0), "...Figures. I won't bother asking, then.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.005000114440918), UNDEF(0x0), FLOAT(301.576904296875), UNDEF(0x0), FLOAT(-3.2729997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.154998779296875), UNDEF(0x0), FLOAT(-39.31199645996094), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.065000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0190000534057617), UNDEF(0x0), FLOAT(301.5589599609375), UNDEF(0x0), FLOAT(-3.3999996185302734), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.914999008178711), UNDEF(0x0), FLOAT(-45.55198669433594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1079998016357422), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(116.44097900390625), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[3#260w0[autoE0]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41276), UNDEF(0x0), "Awful scrupulous for the head of a snake. Not that it's", UNDEF(0x0), INT(10), UNDEF(0x0), "any news, but I'm Van Arkride: spriggan-for-hire.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41277), UNDEF(0x0), 'Schwarzer, Graham, and the others probably woulda', UNDEF(0x0), INT(10), UNDEF(0x0), 'raised a whole lot more of a ruckus over this.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.977996826171875), UNDEF(0x0), FLOAT(301.344970703125), UNDEF(0x0), FLOAT(-9.395999908447266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.194000244140625), UNDEF(0x0), FLOAT(103.99697875976562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7979998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.89099884033203), UNDEF(0x0), FLOAT(301.27099609375), UNDEF(0x0), FLOAT(-9.407997131347656), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.4739990234375), UNDEF(0x0), FLOAT(99.43698120117188), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.115999221801758), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41278), UNDEF(0x0), 'Alas, they are not present. There is but myself having', UNDEF(0x0), INT(10), UNDEF(0x0), 'audience with all of you.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s0]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41279), UNDEF(0x0), 'That, too, was an inevitability, O wanderer on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'threshold of the darkness before daybreak.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41280), UNDEF(0x0), 'Ggh...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41281), UNDEF(0x0), 'How...?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(10.345996856689453), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.315998077392578), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.9739990234375), UNDEF(0x0), FLOAT(301.6439208984375), UNDEF(0x0), FLOAT(-0.028999999165534973), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.164997100830078), UNDEF(0x0), FLOAT(-8.11199951171875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2209997177124023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.96500015258789), UNDEF(0x0), FLOAT(-17.751998901367188), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(132.0570068359375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(127.37899780273438), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(140.60498046875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(149.24298095703125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(149.81396484375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(140.1319580078125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(116.10299682617188), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(125.81298828125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(108.65899658203125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(123.47000122070312), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(112.30599975585938), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41282), UNDEF(0x0), 'After hearing your name so many times, I had hoped', UNDEF(0x0), INT(10), UNDEF(0x0), 'we could one day meet.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4509992599487305), UNDEF(0x0), FLOAT(301.468994140625), UNDEF(0x0), FLOAT(-4.130998611450195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.434999465942383), UNDEF(0x0), FLOAT(-99.9119873046875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8420000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.422999382019043), UNDEF(0x0), FLOAT(301.4609375), UNDEF(0x0), FLOAT(-4.10999870300293), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.07499885559082), UNDEF(0x0), FLOAT(-97.6719970703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9849998950958252), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41283), UNDEF(0x0), "But I get the impression you're just here for a few", UNDEF(0x0), INT(10), UNDEF(0x0), 'quick words, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3969993591308594), UNDEF(0x0), FLOAT(300.8729248046875), UNDEF(0x0), FLOAT(-3.119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7149996757507324), UNDEF(0x0), FLOAT(-42.59199523925781), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.305999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9860000610351562), UNDEF(0x0), FLOAT(300.907958984375), UNDEF(0x0), FLOAT(-3.2079992294311523), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6329994201660156), UNDEF(0x0), FLOAT(-44.433990478515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(10.345996856689453), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-10.315998077392578), UNDEF(0x0), FLOAT(291.5059814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41284), UNDEF(0x0), 'Indeed, Silver Princess. My greetings extend to you,', UNDEF(0x0), INT(10), UNDEF(0x0), "Beauty's Blade, and the erstwhile Roaring Lion.", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41285), UNDEF(0x0), 'As well as the priestess of flames, prodigy of', UNDEF(0x0), INT(10), UNDEF(0x0), 'Langport, Marduk concierge, angelic vessel, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'current iteration of the Phantom Thief Grimcat.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.292999267578125), UNDEF(0x0), FLOAT(301.406005859375), UNDEF(0x0), FLOAT(-10.27499771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.204994201660156), UNDEF(0x0), FLOAT(103.64797973632812), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0069999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.265998840332031), UNDEF(0x0), FLOAT(301.3389892578125), UNDEF(0x0), FLOAT(-10.323997497558594), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.844993591308594), UNDEF(0x0), FLOAT(115.36798095703125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4879999160766602), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s9]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41286), UNDEF(0x0), 'Though the words that ought be woven number', UNDEF(0x0), INT(10), UNDEF(0x0), 'many, to bewilder you is not my intention.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukase', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s0]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41287), UNDEF(0x0), 'First, witness the fate looming ahead, confront it, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'reach your decision.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41288), UNDEF(0x0), '...Sounds reasonable enough.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), '#E[#50s1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeukaseEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.656997680664062), UNDEF(0x0), FLOAT(300.532958984375), UNDEF(0x0), FLOAT(-9.764999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.604999542236328), UNDEF(0x0), FLOAT(-88.43197631835938), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.449996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), INT(181), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s0]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41289), UNDEF(0x0), 'See to the professor, Ulrika.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.521995544433594), UNDEF(0x0), FLOAT(301.992919921875), UNDEF(0x0), FLOAT(-8.923999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.204998016357422), UNDEF(0x0), FLOAT(95.88800048828125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6619997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.547996520996094), UNDEF(0x0), FLOAT(301.844970703125), UNDEF(0x0), FLOAT(-8.949996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.004997253417969), UNDEF(0x0), FLOAT(99.447998046875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.87299919128418), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOff', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(20.52399444580078), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(-8.919998168945312), UNDEF(0x0), FLOAT(262.25), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOn', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41290), UNDEF(0x0), '<C1>Oh, say less, <C6>G-Master</C>! ♪', UNDEF(0x0), INT(10), UNDEF(0x0), 'Highkey shook and humbled to have you HMU. ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41087), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(19.36499786376953), UNDEF(0x0), FLOAT(299.052001953125), UNDEF(0x0), FLOAT(-9.681999206542969), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.147994995117188), UNDEF(0x0), FLOAT(300.3309326171875), UNDEF(0x0), FLOAT(-9.780998229980469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.965000152587891), UNDEF(0x0), FLOAT(48.48799133300781), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7249999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.079994201660156), UNDEF(0x0), FLOAT(300.1859130859375), UNDEF(0x0), FLOAT(-9.746997833251953), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.885000228881836), UNDEF(0x0), FLOAT(46.967987060546875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8020000457763672), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41291), UNDEF(0x0), "<C1>C'mon now. On your feet, <C6>Prof</C>!", UNDEF(0x0), INT(10), UNDEF(0x0), "Crashing here'll just catch you a cold.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41292), UNDEF(0x0), "<C1>I'll help you log out,", UNDEF(0x0), INT(10), UNDEF(0x0), 'so <C6>wakey-wakey</C> a hot sec, mmkay? ❤', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.854995727539062), UNDEF(0x0), FLOAT(300.0718994140625), UNDEF(0x0), FLOAT(-9.805000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.915000915527344), UNDEF(0x0), FLOAT(76.927978515625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7929999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.82599639892578), UNDEF(0x0), FLOAT(300.1119384765625), UNDEF(0x0), FLOAT(-9.786998748779297), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.474998474121094), UNDEF(0x0), FLOAT(72.64797973632812), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9639999866485596), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41293), UNDEF(0x0), '<W300>Nngh... Urgh...', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(181), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv70583', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.91399383544922), UNDEF(0x0), FLOAT(300.8819580078125), UNDEF(0x0), FLOAT(-9.39699935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.764999389648438), UNDEF(0x0), FLOAT(101.8079833984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.506999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.764999389648438), UNDEF(0x0), FLOAT(101.8079833984375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.049999237060547), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(290.2908935546875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(18.45800018310547), UNDEF(0x0), FLOAT(299.0), UNDEF(0x0), FLOAT(-8.766998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(19.36499786376953), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-9.681999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00415', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41294), UNDEF(0x0), '<C1>Gratz on the <C6>100% clear</C>, BTW! ☆', UNDEF(0x0), INT(10), UNDEF(0x0), "I'm still in your corner, ride or die! ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(18.45800018310547), UNDEF(0x0), FLOAT(299.0), UNDEF(0x0), FLOAT(-8.766998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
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
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(19.36499786376953), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(-9.681999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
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
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOff', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.333999633789062), UNDEF(0x0), FLOAT(301.406005859375), UNDEF(0x0), FLOAT(-10.30999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.524999618530273), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.336997985839844), UNDEF(0x0), FLOAT(301.3629150390625), UNDEF(0x0), FLOAT(-10.312999725341797), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.684999465942383), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.995999813079834), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [FLOAT(139.83099365234375), UNDEF(0x0), FLOAT(116.44097900390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(190), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(190), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E[#50s3#200w4]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41295), UNDEF(0x0), 'I look forward to our next encounter—at the end of', UNDEF(0x0), INT(10), UNDEF(0x0), "the heavens' turning.", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(42006), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(508), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42006), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(41620), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.231998443603516), UNDEF(0x0), FLOAT(301.3349609375), UNDEF(0x0), FLOAT(-10.205997467041016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6449995040893555), UNDEF(0x0), FLOAT(135.8079833984375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.323997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.48699951171875), UNDEF(0x0), INT(30), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(190), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41296), UNDEF(0x0), '<C1>Final guardian vanquished. Grim Garten, Ninth', UNDEF(0x0), INT(10), UNDEF(0x0), 'Domain: Liberation secured.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41297), UNDEF(0x0), '<C1>All Grim Garten domains successfully conquered.', UNDEF(0x0), INT(10), UNDEF(0x0), 'We eagerly await your future endeavors.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Thus did Van and company clear the Grim Garten', UNDEF(0x0), INT(10), UNDEF(0x0), 'with great flourish.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>However, they could neither share the results with the', UNDEF(0x0), INT(10), UNDEF(0x0), 'other groups nor contact the foundation, likely due to', UNDEF(0x0), INT(10), UNDEF(0x0), "further restrictions on Edith's orbal net.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Many points of concern yet remained, from the', UNDEF(0x0), INT(10), UNDEF(0x0), 'record that drove Novartis delirious with joy to the', UNDEF(0x0), INT(10), UNDEF(0x0), "lingering words of the society's leader...", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>However, just as the Grandmaster had said, there', UNDEF(0x0), INT(10), UNDEF(0x0), 'were other priorities that demanded attention', UNDEF(0x0), INT(10), UNDEF(0x0), 'at present.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>With that, Van and company decided to take a break', UNDEF(0x0), INT(10), UNDEF(0x0), 'and make their final preparations before heading to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the sector where the president awaited them.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_04_01

    CallFunction("EVENT_BEGIN", [INT(2073)])
    CallFunction("camera_lookat", [FLOAT(3.7709999084472656), FLOAT(303.323974609375), FLOAT(-12.407997131347656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.039997100830078), FLOAT(169.32000732421875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.64699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_5_10'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_5_10_01'])
    CallFunction("PTRT_LOAD", [INT(2), 'vis3_1505'])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_044', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/evcetc_045', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3grim__090', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/ev3etc_00', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/ev3my09G_04_01_04', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/ev3my09G_04_01_00', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'event/ev3my09G_04_01_01', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/ev3my09G_04_01_02', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'event/ev3my09G_04_01_03', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/ev3my09G_04_01_03b', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'event/ev3vis_01', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/ev3my09G_04_01_05', INT(0)])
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
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(162), '', '', INT(0)])
    CallFunction("chr_create", [INT(181), '', '', INT(0)])
    CallFunction("chr_create", [INT(190), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon3017', INT(0)])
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
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(162), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(181), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(190), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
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
    CallFunction("CHR_SETARM", [INT(159), INT(0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(190)])
    CallFunction("CHR_ERASE", [INT(191)])
    CallFunction("chr_face", [INT(181), '#E_6#M[E+5]#B_0'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(162), INT(2), 'AniEvBtlWait', INT(0)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("chr_set_flag", [INT(191), INT(8)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(2.982999801635742), FLOAT(300.0), FLOAT(-3.423999786376953), FLOAT(167.3599853515625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.440999984741211), FLOAT(300.0), FLOAT(-2.0319995880126953), FLOAT(153.2760009765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(4.76099967956543), FLOAT(300.0), FLOAT(-1.875999927520752), FLOAT(170.77099609375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(5.33799934387207), FLOAT(300.0), FLOAT(0.870999813079834), FLOAT(172.2869873046875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(6.911998748779297), FLOAT(300.0), FLOAT(0.05499999225139618), FLOAT(171.33294677734375)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(2.9790000915527344), FLOAT(300.0), FLOAT(-0.29100000858306885), FLOAT(167.51495361328125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-1.0949997901916504), FLOAT(300.0), FLOAT(-4.586999893188477), FLOAT(151.77398681640625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-0.28199994564056396), FLOAT(300.0), FLOAT(-2.290999412536621), FLOAT(149.22296142578125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-3.4519996643066406), FLOAT(300.0), FLOAT(-4.142000198364258), FLOAT(146.095947265625)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(1.1479997634887695), FLOAT(300.0), FLOAT(-4.036998748779297), FLOAT(161.4119873046875)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(1.0089998245239258), FLOAT(300.0), FLOAT(0.12799996137619019), FLOAT(161.66094970703125)])
    CallFunction("chr_set_pos", [INT(162), FLOAT(1.0089998245239258), FLOAT(300.0), FLOAT(0.12799996137619019), FLOAT(161.66094970703125)])
    CallFunction("chr_set_pos", [INT(181), FLOAT(18.01099395751953), FLOAT(305.0299072265625), FLOAT(-7.979000091552734), FLOAT(286.001953125)])
    CallFunction("chr_set_pos", [INT(190), FLOAT(19.319000244140625), FLOAT(300.0), FLOAT(-10.803997039794922), FLOAT(334.8199462890625)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(21.10699462890625), FLOAT(295.2569580078125), FLOAT(-13.871997833251953), FLOAT(315.0)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(4.435998916625977), FLOAT(300.0), FLOAT(-15.479999542236328), FLOAT(347.48193359375)])
    CallFunction("wait", [INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3003), INT(503), INT(181), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(2.0), '', INT(3)])
    CallFunction("chr_look_chr", [INT(0), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(40501), INT(0)])
    CallFunction("chr_look_chr", [INT(181), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(-10.0), INT(0)])
    CallFunction("camera_distance", [FLOAT(11.180999755859375), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("effect_play", [INT(65535), INT(16), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), 'Spine1', INT(3)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35990)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-6.0), INT(1)])
    CallFunction("sound_play_se", [INT(41537), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_play", [INT(65535), INT(16), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), 'LeftHand', INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(0), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(2), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(3), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(4), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(5), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("effect_play", [INT(65535), INT(16), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), 'Spine4', INT(3)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(19), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(10), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(11), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(12), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(6), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvBtlWait', INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(159), INT(3), INT(0)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(-60.0), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5034), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(17.90399932861328), FLOAT(306.544921875), FLOAT(-8.022998809814453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-20.199996948242188), FLOAT(130.3599853515625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1999998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.936996459960938), FLOAT(306.5458984375), FLOAT(-7.982999801635742), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.079994201660156), FLOAT(124.87997436523438), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_2#B_0>', INT(11), INT(41186), 'Hmph... Impressionante, comparativamente falando. Vocês', INT(10), 'pontuaram acima do previsto, mesmo levando em', INT(10), 'conta a experiência acumulada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(181), INT(40501), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.25)])
    Command("Cmd_text_06", [INT(181), '<#E_2#M_4#B_0>', INT(11), INT(41187), 'Ainda assim, parece que fiz a escolha certa', INT(10), 'ao projetar esta máquina para ter um poder de combate', INT(10), 'ainda maior que o do McBurn.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(1.680999755859375), FLOAT(301.3629150390625), FLOAT(-3.8139991760253906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.119998931884766), FLOAT(-96.27999877929688), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5149993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.919999599456787), FLOAT(301.3428955078125), FLOAT(-3.6499996185302734), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.15999984741211), FLOAT(-93.67999267578125), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(181), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(118.00497436523438), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(103.92098999023438), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(121.41598510742188), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(122.93197631835938), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(121.97799682617188), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(118.16000366210938), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(102.41897583007812), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(108.42098999023438), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(12), FLOAT(96.74099731445312), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(19), FLOAT(112.05697631835938), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(159), FLOAT(112.30599975585938), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(162), FLOAT(112.30599975585938), FLOAT(120.0), INT(0), INT(3)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-6.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(19), '<#E_8#M_2#B_0>', INT(11), INT(41188), 'Inacreditável... De todos os padrões imprudentes para', INT(10), 'se basear...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', INT(11), INT(41189), 'O membro mais forte da sociedade... ou é o que todos', INT(10), 'dizem. O senhor já encontrou ele, né, Mestre?'])
    CallFunction("wait", [FLOAT(2.59999942779541)])
    CallFunction("chr_face", [INT(0), '#E_2#M[22[autoM2]]#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(5), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(23), FLOAT(0.0), INT(1)])
    CallFunction("camera_lookat", [FLOAT(6.974998474121094), FLOAT(301.531005859375), FLOAT(0.02499999850988388), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.119998931884766), FLOAT(-10.279998779296875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0789999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.599998474121094), FLOAT(-21.360000610351562), FLOAT(-3.0), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(181), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(181), INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E[3#280w2]#M_2#B[0#280w3]>', INT(11), INT(41190), 'Sim... Ele não é o que eu chamaria estritamente de humano.', INT(10), 'Uma calamidade ambulante seria a descrição', INT(10), 'mais adequada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(10), INT(5), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(5), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', INT(11), INT(41191), 'Eu mesma ouvi alguns detalhes... Um relatório sobre', INT(10), 'ele derretendo um Aion num piscar de olhos me vem', INT(10), 'à mente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', INT(11), INT(41192), 'Quanto mais eu sei, mais biruta esse cara parece...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_0#M_0#B_0>', INT(11), INT(41193), 'Hihi. O que eu não daria para encontrá-lo cara a cara...', INT(10), 'Ou melhor ainda, bater de frente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.957000732421875), FLOAT(306.56396484375), FLOAT(-7.96299934387207), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.284996032714844), FLOAT(79.07098388671875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.44499969482422), FLOAT(92.99099731445312), FLOAT(3.0), INT(25), INT(2), INT(-1)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvUdegumiEnd', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(181), INT(-30), INT(0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_4#B_0>', INT(11), INT(41194), 'De fato. McBurn é mais um indivíduo que existe', INT(10), 'precisamente a meio caminho fora das leis pelas quais', INT(10), 'Zemuria opera.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#E[7]#M_2#B_0>', INT(11), INT(41195), 'Ele pode agir como humano, mas sua natureza essencial é', INT(10), 'interminavelmente estranha à nossa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(17.93000030517578), FLOAT(306.5859375), FLOAT(-7.986000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.444999694824219), FLOAT(108.7509765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.746999979019165), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.873999834060669), INT(5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(5), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(181), '<#E_K#M_4#B_0>', INT(11), INT(41196), 'Para usar uma comparação... É muito semelhante ao', INT(10), "'lorde demônio' que você abriga, Van Arkride."])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(3.067999839782715), FLOAT(301.573974609375), FLOAT(-3.5289993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.041000366210938), FLOAT(-69.0369873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0289998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.873999834060669), INT(5), INT(2), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_7#G[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(5), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(181), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[1]#M[2]#B_0>', INT(11), INT(41197), '...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(4.513999938964844), FLOAT(301.468994140625), FLOAT(-1.9389996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.8769989013671875), FLOAT(-86.82998657226562), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2269997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3799996376037598), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-6.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(41198), "'Lorde demônio'?!"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(41199), 'Desgraçado... O que você sabe sobre isso?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.878997802734375), FLOAT(306.56689453125), FLOAT(-7.920000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.042999267578125), FLOAT(35.00999450683594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8039999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.9219970703125), FLOAT(306.56689453125), FLOAT(-7.94999885559082), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.96299934387207), FLOAT(40.209991455078125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8359999656677246), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_NO", [INT(181), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(181), '<#E[3]#M_4#B_0>', INT(11), INT(41200), 'Ah, nada extenso, fique tranquilo. Embora as', INT(10), 'inúmeras especulações que isso gera sejam uma fonte', INT(10), 'abundante de intriga.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunction("chr_face", [INT(181), '#E[#40sK]#M_4#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(181), '<#E_K#M_4#B_0>', INT(11), INT(41201), 'Eu devo questionar em troca, no entanto, a extensão do', INT(10), 'SEU conhecimento sobre este mundo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#E[#40s3]#M[#40s2]#B_0'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvEnzetu', INT(-1), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("SOUND_PLAY_BGM", [INT(5002), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(17.985000610351562), FLOAT(306.54296875), FLOAT(-7.935998916625977), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.56299591064453), FLOAT(82.44998168945312), FLOAT(7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3550000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.95599365234375), FLOAT(306.4449462890625), FLOAT(-7.96099853515625), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-32.20298767089844), FLOAT(87.64999389648438), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6279997825622559), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.599998474121094), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(181), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(41202), 'O que foi exatamente o Grande Colapso que transcorreu', INT(10), 'mil e duzentos anos atrás?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#E[#40s7]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(181), '<#E[#40s7]#M_2#B_0>', INT(11), INT(41203), "Por que somos incapazes de alcançar os 'confins da terra',", INT(10), 'não importa a distância que se viaje pelo mar?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#L[#30s7]#G[#30s3]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(181), '<#L[#30s7]#G[#30s3]#M_2#B_0>', INT(11), INT(41204), 'Como é que artefatos permanecem inanalisáveis,', INT(10), 'independentemente dos métodos empregados?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#E[#40s3]#M_4#B_0'])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvEnzetuEnd', INT(-1), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(181), '#E[#40s2]#M_4#B_0'])
    CallFunction("chr_look_dir", [INT(181), INT(10), INT(-80), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.7170000076293945), FLOAT(137.00994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(28.486000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.099998474121094), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(181), '<#E_2#M_4#B_0>', INT(11), INT(41205), 'As pistas para responder a essas perguntas e mais estão logo', INT(10), 'além daqui—dentro do Estrato Abissal.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.278999328613281), FLOAT(301.3739013671875), FLOAT(0.44499993324279785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.996997833251953), FLOAT(-45.34999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9529995918273926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.23699951171875), FLOAT(-50.470001220703125), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(159), FLOAT(28.964996337890625), FLOAT(312.3199462890625), FLOAT(-29.130996704101562), FLOAT(0.3999999761581421)])
    CallFunction("EMO_WBIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(41206), 'V-Você não pode estar falando sério...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', INT(11), INT(41207), 'Um solo primordial... Ou, ouso dizer, um lugar que excede', INT(10), 'até mesmo isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.9629993438720703), FLOAT(301.3699951171875), FLOAT(-1.8959999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.636999130249023), FLOAT(-9.90999984741211), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.606999397277832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.880000114440918), FLOAT(301.3218994140625), FLOAT(-2.003999710083008), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.836997985839844), FLOAT(-11.109996795654297), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(6), '<#E_8#M_2#B_0>', INT(11), INT(41208), 'Por que a Marduk teria tal coisa selada aqui?', INT(10), 'E poderia conter informações sobre o meu passado?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', INT(11), INT(41209), 'É. Embora eu tenha a sensação de que há algo', INT(10), 'além até da Marduk agindo aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', INT(11), INT(41210), '(A verdadeira identidade da Mare-Bear provavelmente está lá', INT(10), 'também... Mas se tudo isso for verdade, então...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(181), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(3.1419992446899414), FLOAT(301.593994140625), FLOAT(-3.5099992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.882999420166016), FLOAT(8.489997863769531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8929998874664307), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(41211), 'Só pra ter certeza: isso significa que também pode revelar quem', INT(10), 'você realmente é, F. Novartis?'])
    CallFunction("wait", [FLOAT(1.3999996185302734)])
    CallFunction("camera_lookat", [FLOAT(17.958999633789062), FLOAT(306.5709228515625), FLOAT(-7.96099853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-30.08300018310547), FLOAT(96.20999145507812), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2809996604919434), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.95099639892578), FLOAT(306.583984375), FLOAT(-7.96099853515625), INT(5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0439996719360352), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(181), '#E[332]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(12), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[3]#M[2]#B_0#S_1>', INT(11), INT(41212), '<S5>...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.1529998779296875), FLOAT(301.2789306640625), FLOAT(-3.9369993209838867), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.437000274658203), FLOAT(-97.91000366210938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7880001068115234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(19), '<#L_7#G[1]#M_2#B_0>', INT(11), INT(41213), 'Agora que você mencionou, Van...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_2#M_2#B_0>', INT(11), INT(41214), 'Quase não há detalhes sobre ele por aí, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.2709999084472656), FLOAT(301.4630126953125), FLOAT(-2.280999183654785), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.996997833251953), FLOAT(-49.18998718261719), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9709999561309814), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.07699966430664), FLOAT(-37.470001220703125), FLOAT(-3.0), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', INT(11), INT(41215), 'Até a guilda não entende como seus arcaísmos', INT(10), 'e outras tecnologias sempre parecem estar vários passos', INT(10), 'à frente da civilização moderna.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B[3]>', INT(11), INT(41216), 'No entanto, não parece ser o resultado dele fazendo', INT(10), 'uso de artefatos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.11199951171875), FLOAT(301.4110107421875), FLOAT(-0.6549999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.517000198364258), FLOAT(-123.06997680664062), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1510000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.028999328613281), FLOAT(301.4359130859375), FLOAT(-0.8279998302459717), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.996999740600586), FLOAT(-124.50997924804688), FLOAT(3.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(5), '<#E[3]#M_2#B_0>', INT(11), INT(41217), 'Por mais que ele tenha empregado aquela rede secreta', INT(10), 'de engenharia dele, as Treze Fábricas sozinhas não', INT(10), 'conseguem explicar suficientemente suas invenções.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_0#B_0>', INT(11), INT(41218), 'Heh... Tenho um palpite de que o xis da questão', INT(10), 'é sobre o que tudo isso se tratava.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.893997192382812), FLOAT(306.4039306640625), FLOAT(-8.015998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.282997131347656), FLOAT(141.72998046875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.186999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.916000366210938), FLOAT(306.5439453125), FLOAT(-7.954999923706055), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.642997741699219), FLOAT(133.52996826171875), FLOAT(-8.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.744999885559082), INT(25), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(2), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(5), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(11), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(12), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(159), INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(181), '#E[#30s7]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(181), INT(-12), INT(0), FLOAT(1.299999713897705)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvGyuRyote', INT(-1), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#E[#30s7]#M_2#B_0>', INT(11), INT(41219), '<W600>Sim, muito mesmo... Vocês não têm a menor ideia de quanto', INT(10), 'tempo passei esperando, ansiando por este momento...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(181), INT(-25), INT(0), FLOAT(2.299999237060547)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(181), '<#E[#30sD]#M_2#B_0>', INT(11), INT(41220), '<W600>E, oh, como tem sido alienante... Como se o', INT(10), 'mundo—não, como se a própria história estivesse me negando', INT(10), 'a cada passo...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(17.9219970703125), FLOAT(306.56298828125), FLOAT(-7.94999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.322998046875), FLOAT(106.28997802734375), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7609999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.93000030517578), FLOAT(306.5408935546875), FLOAT(-7.9589996337890625), INT(5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.962997436523438), FLOAT(107.28997802734375), FLOAT(4.0), INT(5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.125999927520752), INT(5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0#S_1>', INT(11), INT(41221), '<S5>Vocês podem realmente afirmar que compreendem tal', INT(10), 'solidão absoluta?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#L_7#G[3]#M[2]#B_0>', INT(11), INT(41222), '...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(41223), 'Isso é...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(19.545997619628906), FLOAT(306.1549072265625), FLOAT(-7.784999847412109), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.7969970703125), FLOAT(73.32998657226562), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0769996643066406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.576995849609375), FLOAT(306.156005859375), FLOAT(-7.88599967956543), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEvGyuRyoteEnd'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41547), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(1.3999996185302734), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'open1', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40501), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41224), '<C1>Análise de Estágio-0 do Estrato Abissal do Garten completa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41225), '<C1>Amostra de dados especificada aproximando 0.000000001%', INT(10), 'do volume total salva com sucesso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.68499755859375), FLOAT(306.385009765625), FLOAT(-7.722999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(22.91699981689453), FLOAT(-76.62997436523438), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4109997749328613), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(26.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6499996185302734), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(159), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_pos", [INT(181), FLOAT(20.871994018554688), FLOAT(307.677978515625), FLOAT(-7.788999557495117), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(2), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(3), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(6), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(4), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(10), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(5), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(19), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(12), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(159), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(181), FLOAT(0.2999999523162842), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(181), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_turn_to", [INT(181), FLOAT(87.39999389648438), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("EMO_WBIKKURI", [INT(181), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_BIKKURI", [INT(159), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[7]#M_4#B_0#S_1>', INT(11), INT(41226), '<S5>Aha! Eureka!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[3]#M_4#B_0#S_1>', INT(11), INT(41227), 'Não precisa de suspense, MARS-III. Leia em voz alta para', INT(10), 'nós aqui e agora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.2170000076293945), FLOAT(301.3209228515625), FLOAT(-4.123998641967773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.39699935913086), FLOAT(-38.029998779296875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.555999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', INT(11), INT(41228), 'L-Ler o que em voz alta?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', INT(11), INT(41229), 'Bom, acho que estamos prestes a descobrir...!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(20.944000244140625), FLOAT(307.6708984375), FLOAT(-7.96299934387207), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.08300018310547), FLOAT(58.84999084472656), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.257999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.861000061035156), FLOAT(307.6339111328125), FLOAT(-7.810998916625977), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.12299346923828), FLOAT(65.92999267578125), FLOAT(5.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.427999496459961), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(41548), FLOAT(-5.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'open2', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(4419), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("chr_set_display_name", [INT(40501), 'MARS-III'])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41230), '<C1>Dados pessoais extraídos do Ano do Calendário Septiano', INT(10), '1154 do Grande Arquivo: Ciclo 19.998.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(18.044998168945312), FLOAT(306.6309814453125), FLOAT(-7.913000106811523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.76300048828125), FLOAT(-64.78997802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9049999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.04199981689453), FLOAT(306.5849609375), FLOAT(-7.955999374389648), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.56299591064453), FLOAT(-69.47000122070312), FLOAT(-0.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1449999809265137), INT(12), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41231), '<C1>Nome: Furio Novartis.', INT(10), 'Local de Nascimento: Centro-Norte de Zemuria, Estado de Leman.'])
    CallFunction("wait", [INT(3)])
    CallFunction("chr_face", [INT(181), '#L[#20s7]#G[#20s7]#M_4#B_0#S[#20s1]'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(5.352998733520508), FLOAT(301.3919677734375), FLOAT(0.8320000171661377), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.836997985839844), FLOAT(-79.58999633789062), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9769999980926514), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.47699737548828), FLOAT(-90.78997802734375), FLOAT(5.0), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41232), '<C1>O único discípulo imediato do fundador da tecnologia', INT(10), 'orbal Claude Epstein, problemas sobre suas abordagens de', INT(10), 'pesquisa levaram à sua expulsão durante este ano.'])
    CallFunction("wait", [FLOAT(4.19999885559082)])
    CallFunction("chr_face", [INT(0), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(2), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(3), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(6), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(10), '#L_7#G[4]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(5), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(19), '#L_7#G[3]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#L[#50s7]#G[#50s4]#M[#50s2+4]#B_0#S[#50s1]'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(20.83899688720703), FLOAT(307.5369873046875), FLOAT(-7.781999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.962997436523438), FLOAT(86.12997436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.515998840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.909996032714844), FLOAT(307.27099609375), FLOAT(-7.778999328613281), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.979999542236328), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40501), '<#E_0#M_0#B_0>', INT(11), INT(41233), '<C1>Após subsequentemente cortar laços com seu mentor, ele', INT(10), 'então imergiu em sua própria pesquisa', INT(10), 'independente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(181), '#E[3]#M_4#B_0'])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(181), INT(5), INT(0), FLOAT(1.0)])
    CallFunction("chr_set_look_ik_influence", [INT(181), FLOAT(0.5), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(18.08599853515625), FLOAT(306.5029296875), FLOAT(-7.823999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.1969995498657227), FLOAT(-11.189998626708984), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9670000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(14.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#E[7]#M_4#B_0>', INT(11), INT(41234), 'Eu encontrei... <w1200>', INT(10), '<S5>EU FINALMENTE ENCONTREI!'])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("chr_look_dir", [INT(181), INT(30), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv01180'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(18.191993713378906), FLOAT(306.493896484375), FLOAT(-8.036998748779297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-35.00299072265625), FLOAT(36.61000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.61899995803833), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.14099884033203), FLOAT(306.4229736328125), FLOAT(-7.955999374389648), INT(2), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-33.4429931640625), FLOAT(26.290000915527344), FLOAT(-5.0), INT(2), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8879995346069336), INT(2), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(181), '#L_7#G[6]#M_4#B_0#S_1'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.995994567871094), FLOAT(306.489013671875), FLOAT(-7.937999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(41.9169921875), FLOAT(-83.14999389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.179999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(42.0369873046875), FLOAT(-77.50997924804688), FLOAT(-0.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.485999584197998), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), '<#L[7]#G[3#420w#30s4]#M_4#B_0#S_1>', INT(11), INT(41235), '<S4><W800>Não havia erro algum...<w1100>', INT(10), '<W600>Eu estava lá... <w1500><W600>Assim como eu sabia', INT(10), '<W1000><S5>O TEMPO TODO!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(5.354999542236328), FLOAT(301.4320068359375), FLOAT(0.8229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.482999801635742), FLOAT(-100.82998657226562), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0219998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.240999221801758), FLOAT(301.386962890625), FLOAT(0.7029998302459717), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.203000068664551), FLOAT(-103.58999633789062), FLOAT(5.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2909998893737793), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(41236), 'Impossível...! Você, o único discípulo direto do', INT(10), 'Professor Epstein?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[3]#M_6#B_0#S_1>', INT(11), INT(41237), 'Por que diria isso?! E quanto a Gran e', INT(10), 'os outros?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(41238), 'A-Além disso, se a memória não falha, 1154 é o ano', INT(10), 'em que o Professor Epstein faleceu...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.2069997787475586), FLOAT(301.4039306640625), FLOAT(-4.039999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.282997131347656), FLOAT(-37.18998718261719), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.402999877929688), FLOAT(-45.269989013671875), FLOAT(-3.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(19), '<#L_0#G[4]#M_2#B_0#S_0>', INT(11), INT(41239), 'Isso faria de você seu aluno não oficial...?<w1800>', INT(10), '(Ou então... Será que...)'])
    CallFunction("wait", [FLOAT(2.6999998092651367)])
    CallFunction("chr_face", [INT(19), '#L[117]#G[4]#M[2]#B[7]#S_1'])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(19), INT(-10), INT(0), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.072999954223633), FLOAT(301.5479736328125), FLOAT(-3.476999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.95699691772461), FLOAT(-52.8699951171875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8519999980926514), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.996999979019165), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(181), INT(-10), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(181), '#E[3]#M_4#B_0'])
    Command("SetAnimation", [INT(181), INT(2), 'AniWait', INT(0)])
    Command("Cmd_text_06", [INT(0), '<#L_7#G[1]#M[2+4]#B_0#S_1>', INT(11), INT(41240), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.4659996032714844), FLOAT(301.47998046875), FLOAT(-4.102998733520508), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.522998809814453), FLOAT(-116.3499755859375), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0279998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.4509992599487305), FLOAT(301.4619140625), FLOAT(-4.138999938964844), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.002998352050781), FLOAT(-118.75), FLOAT(4.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1119999885559082), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(12), '<#L[#50s1#270w0]#G[#50s1#270w3]#M_0#B_0>', INT(11), INT(41241), 'As peças estão se encaixando... E cara, elas não', INT(10), 'estão decepcionando.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.008998870849609), FLOAT(301.534912109375), FLOAT(0.034999996423721313), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.442996978759766), FLOAT(-8.709999084472656), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.986000061035156), FLOAT(301.5369873046875), FLOAT(0.02799999713897705), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.562999725341797), FLOAT(-16.389999389648438), FLOAT(-2.0), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#L_7#G[3]#M[2]#B_0>', INT(11), INT(41242), "(Então é a isso que o 'degrau' solitário registrado no", INT(10), 'Livro da Escada se referia...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.988998413085938), FLOAT(306.5458984375), FLOAT(-7.948999404907227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.64299774169922), FLOAT(92.00997924804688), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2630000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.977996826171875), FLOAT(306.56689453125), FLOAT(-7.951000213623047), INT(30), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-27.64299774169922), FLOAT(74.12997436523438), FLOAT(3.0), INT(30), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.116999626159668), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(181), INT(0), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(181), FLOAT(287.1820068359375), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[3]#M_4#B_0#S_1>', INT(11), INT(41243), 'Hahahahaha! Olhem só para vocês, totalmente ignorantes do', INT(10), 'significado que esta validação tem para mim!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#E[#40s7]#M_4#B_0'])
    CallFunction("chr_look_dir", [INT(181), INT(-10), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(181), '<#E[#40s7]#M_4#B_0>', INT(11), INT(41244), 'Em contraste, eu, tendo obtido essa nova percepção,', INT(10), 'agora compreendo o Plano do Eterno Retorno em sua totalidade!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(181), '<#L[#40s7]#G[#40s3]#M_4#B_0#S_1>', INT(11), INT(41245), 'Consequentemente, meu próximo passo natural é me apresentar', INT(10), 'na superfície e interferir no pla— do Gramheart'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.90599822998047), FLOAT(306.5699462890625), FLOAT(-7.952999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.282999038696289), FLOAT(27.68999481201172), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8689999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(13.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.599998474121094), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("map_set_atomosphere_param", [FLOAT(0.09999999403953552), FLOAT(10.0), FLOAT(0.5), INT(1), INT(1), INT(3)])
    CallFunction("chr_set_light_rot", [FLOAT(130.677978515625), FLOAT(229.32196044921875), FLOAT(0.25), INT(2), INT(-1)])
    CallFunction("map_set_color", [FLOAT(0.3269999027252197), FLOAT(0.29499995708465576), FLOAT(0.375), INT(1), FLOAT(0.25), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3010), INT(509), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_color", [INT(65535), INT(509), FLOAT(0.6449999809265137), FLOAT(0.3309999704360962), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_transform", [INT(65535), INT(509), INT(0), FLOAT(-1.299999713897705), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("mes_set_chr_text_color_rgb", [INT(190), INT(235), INT(255), INT(235)])
    CallFunction("chr_set_display_name", [INT(190), 'Voz'])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_0#M_0#B_0>', INT(11), INT(41246), '<S5>Acho que não, Novartis.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(190), ''])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("chr_set_look_ik_influence", [INT(0), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(2), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(3), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(6), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(4), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(10), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(5), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(19), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(12), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_set_look_ik_influence", [INT(159), FLOAT(0.5), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(181), INT(-10), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_face", [INT(181), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("EMO_WBIKKURI", [INT(181), FLOAT(0.04999999701976776), FLOAT(-0.09999999403953552), FLOAT(-0.04999999701976776), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("map_set_color", [FLOAT(0.7909998893737793), FLOAT(0.7869999408721924), FLOAT(0.7969999313354492), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(18.91199493408203), FLOAT(306.302978515625), FLOAT(-7.813999176025391), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.282997131347656), FLOAT(79.12997436523438), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.555999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.758998870849609), INT(3), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(181), '#L_7#G[7]#M[H]#B_0#S_1'])
    CallFunction("chr_look_dir", [INT(181), INT(30), INT(0), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_play_animeclip", ['EV_monitor_01', 'close', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_display_01', 'close', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("map_obj_set_alpha", ['EV_foothold_01', INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_flag", [INT(181), INT(8)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv09170'])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(510), INT(1024), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(510), INT(181), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), FLOAT(0.5999999046325684), '', or1(INT(3), INT(256))])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), FLOAT(0.6999998092651367), FLOAT(0.75), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(510), FLOAT(0.75), INT(0), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(510), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(181), FLOAT(18.01099395751953), FLOAT(300.0), FLOAT(-7.974998474121094), FLOAT(0.2999999523162842), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(181), INT(1), INT(2)])
    CallFunction("sound_play_se", [INT(42019), FLOAT(-7.0), INT(2), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.799999713897705)])
    CallFunction("camera_follow_chr", [INT(181), FLOAT(0.007999997586011887), FLOAT(1.3550000190734863), FLOAT(0.1029999852180481), '', INT(-1)])
    CallFunction("camera_rotate", [FLOAT(57.756988525390625), FLOAT(84.25), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2929997444152832), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(61.9169921875), FLOAT(95.72998046875), FLOAT(4.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9140000343322754), INT(12), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41624), FLOAT(4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(181), INT(50), INT(0), INT(1)])
    CallFunction("chr_set_light_rot", [INT(180), FLOAT(229.32196044921875), FLOAT(0.0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#L_7#G[7]#M_2#B_0#S_1>', INT(11), INT(41247), '<W600>S-Santo Deus—o-o que VOCÊ está fazendo aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(42019), FLOAT(0.5)])
    CallFunction("SOUND_PLAY_BGM", [INT(490), FLOAT(-0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(-2.0), FLOAT(0.5)])
    CallFunction("camera_follow_chr_reset", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.4619998931884766), FLOAT(301.19091796875), FLOAT(-2.006999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.676998138427734), FLOAT(-95.1099853515625), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1419997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.35699462890625), FLOAT(-85.62997436523438), FLOAT(4.0), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(2), INT(1), INT(1), INT(25), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), INT(15), INT(14), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(41248), 'Eu acabei de ouvir... uma voz na minha cabeça?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(4.752998352050781), FLOAT(301.447998046875), FLOAT(-1.7739996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.516998291015625), FLOAT(-31.029998779296875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.35699462890625), FLOAT(-39.62998962402344), FLOAT(-3.0), INT(12), INT(0), INT(-1)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(3), INT(40), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(3), INT(15), INT(14), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(41249), 'Parecia de mulher...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.5339999198913574), FLOAT(301.344970703125), FLOAT(-0.8619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.40299999713897705), FLOAT(-141.8699951171875), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.163999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.5669999122619629), FLOAT(301.302978515625), FLOAT(-0.5799999237060547), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.36299991607666016), FLOAT(-139.50994873046875), FLOAT(4.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2509994506835938), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(1.0999999046325684)])
    CallFunction("chr_look_dir", [INT(11), INT(40), INT(-60), FLOAT(1.0999999046325684)])
    Command("Cmd_text_06", [INT(11), INT(15), INT(14), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(41250), 'Poderia ser...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), INT(15), INT(14), '<#E_E#M_2#B_0>', INT(11), INT(41251), 'Ixs e eu... Nós só a encontramos uma vez...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.1640000343322754), FLOAT(301.3719482421875), FLOAT(-4.000999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.957000732421875), FLOAT(-48.78999328613281), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9749999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.178999900817871), FLOAT(301.3919677734375), FLOAT(-4.024999618530273), INT(20), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(25.436996459960938), FLOAT(-56.30999755859375), FLOAT(-3.0), INT(20), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2890000343322754), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(181), INT(0)])
    CallFunction("chr_set_pos", [INT(181), FLOAT(18.01099395751953), FLOAT(300.0), FLOAT(-7.974998474121094), FLOAT(287.1820068359375)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(1.0999999046325684)])
    CallFunction("chr_look_dir", [INT(19), INT(25), INT(0), FLOAT(1.0999999046325684)])
    Command("Cmd_text_06", [INT(19), INT(15), INT(14), '<#E[33333333332[autoE2]]#M_2#B_0>', INT(11), INT(41252), 'Pensar que ela realmente se apresentaria aqui...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(19.39599609375), FLOAT(300.7239990234375), FLOAT(-10.43899917602539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.676998138427734), FLOAT(148.76995849609375), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.341999053955078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.422996520996094), FLOAT(300.7999267578125), FLOAT(-10.666000366210938), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.597000122070312), FLOAT(149.28997802734375), FLOAT(-2.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0019989013671875), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv09171', INT(-1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), FLOAT(0.0), FLOAT(0.5), INT(1)])
    CallFunction("sound_play_se", [INT(41111), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_SHOW", [INT(190)])
    CallFunction("chr_set_alpha", [INT(190), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(190), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(506), INT(1024), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(506), INT(190), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(6), INT(13), INT(0), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), 'Left_eye', or1(INT(3), INT(256))])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), FLOAT(0.8839998245239258), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(516), INT(1024), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(516), INT(190), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(6), INT(-13), INT(0), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), FLOAT(1.0999999046325684), 'Right_eye', or1(INT(3), INT(256))])
    CallFunction("effect_set_alpha", [INT(65535), INT(516), FLOAT(0.8839998245239258), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3006), INT(505), INT(1024), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(505), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Center_Point', or1(INT(3), INT(256))])
    CallFunction("effect_set_speed", [INT(65535), INT(505), FLOAT(0.5), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(190), INT(1), FLOAT(2.0), INT(0)])
    CallFunction("chr_set_stealth", [INT(190), INT(0), FLOAT(2.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3008), INT(507), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(507), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(507), FLOAT(0.6499998569488525), FLOAT(0.0), INT(1)])
    CallFunction("effect_set_speed", [INT(65535), INT(507), FLOAT(0.25), FLOAT(1.5), INT(1)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(159), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(159), INT(190), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(181), INT(190), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(181), FLOAT(154.5059814453125), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_stop", [INT(65535), INT(510), INT(0), FLOAT(0.0)])
    CallFunction("camera_lookat", [FLOAT(19.39299774169922), FLOAT(301.2279052734375), FLOAT(-10.861000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.362998962402344), FLOAT(-45.989990234375), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6939992904663086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.308998107910156), FLOAT(300.6219482421875), FLOAT(-10.82699966430664), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.7229995727539062), FLOAT(-45.75), FLOAT(2.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.294998168945312), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(500.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(0), FLOAT(0.0), INT(3)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41138), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(300), FLOAT(0.5999999046325684), FLOAT(200.0), FLOAT(1.0), FLOAT(0.2999999523162842), FLOAT(0.19999998807907104), FLOAT(1.5), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("screen_transition_ar", [FLOAT(19.319000244140625), FLOAT(300.0), FLOAT(-10.803997039794922), INT(0), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(3.34999942779541), FLOAT(3.34999942779541), FLOAT(3.6999998092651367), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(3.23799991607666), FLOAT(0.0009999996982514858), INT(500), INT(11), FLOAT(1.0), FLOAT(3.0), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_play", [INT(65535), INT(3005), INT(504), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(504), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(504), FLOAT(2.0), FLOAT(1.799999713897705), INT(1)])
    CallFunction("sound_play_se", [INT(41550), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.524999618530273), FLOAT(321.04296875), FLOAT(-4.904998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-47.042999267578125), FLOAT(-7.029998779296875), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.482999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0179996490478516), FLOAT(310.218994140625), FLOAT(5.364999771118164), FLOAT(5.5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-47.162994384765625), FLOAT(-13.90999984741211), FLOAT(2.0), FLOAT(5.5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.52400016784668), FLOAT(5.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_flag", [INT(190), INT(16)])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_change_env", [INT(8)])
    CallFunction("effect_set_speed", [INT(65535), INT(504), FLOAT(1.3499999046325684), INT(1), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3004), INT(503), INT(128), FLOAT(0.19999998807907104), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(503), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(503), FLOAT(0.3309999704360962), FLOAT(0.5230000019073486), FLOAT(0.7300000190734863), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(503), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.5), FLOAT(2.0), INT(0)])
    CallFunction("screen_transition_ar", [FLOAT(19.319000244140625), FLOAT(300.0), FLOAT(-10.803997039794922), INT(0), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(3.34999942779541), FLOAT(3.34999942779541), FLOAT(3.6999998092651367), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(3.23799991607666), FLOAT(0.0009999996982514858), INT(500), INT(11), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("screen_transition_ar", [FLOAT(19.319000244140625), FLOAT(300.0), FLOAT(-10.803997039794922), INT(0), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), FLOAT(0.5099999904632568), INT(0), FLOAT(0.019999995827674866), FLOAT(0.04999999701976776), FLOAT(3.34999942779541), FLOAT(3.34999942779541), FLOAT(3.6999998092651367), FLOAT(2.7709999084472656), FLOAT(1.0379996299743652), FLOAT(3.23799991607666), FLOAT(0.0009999996982514858), INT(500), INT(11), FLOAT(0.0), FLOAT(6.5), INT(3)])
    CallFunction("wait", [FLOAT(4.19999885559082)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(-3.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.230995178222656), FLOAT(300.782958984375), FLOAT(-11.023998260498047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.762996673583984), FLOAT(13.64999771118164), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.410999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.37799835205078), FLOAT(301.14697265625), FLOAT(-10.794998168945312), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.602996826171875), FLOAT(15.729999542236328), FLOAT(4.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.844999313354492), INT(5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.599998474121094), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(200.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("wait", [FLOAT(2.5)])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvRyoteMae', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.308998107910156), FLOAT(301.39697265625), FLOAT(-10.724998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(18.782997131347656), FLOAT(301.4019775390625), FLOAT(-10.827999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.31499481201172), FLOAT(301.39697265625), FLOAT(-10.755996704101562), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_set_light_rot", [INT(211), INT(180), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("chr_set_display_name", [INT(190), 'Mulher'])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_0#M_A#B_0>', INT(11), INT(41253), 'Novartis—você deve se lembrar dos estatutos impostos aos', INT(10), 'Anguis.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.277000427246094), FLOAT(301.2059326171875), FLOAT(-7.906999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.354999542236328), FLOAT(-17.152000427246094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.8849992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.06299591064453), FLOAT(301.365966796875), FLOAT(-7.9739990234375), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.234999656677246), FLOAT(-20.191993713378906), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_light_rot", [FLOAT(0.5079998970031738), FLOAT(86.948974609375), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s1]#M_A#B_0>', INT(11), INT(41254), 'Eu mostrei tolerância fazendo vista grossa para este', INT(10), 'castelo enegrecido...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s8]#M_A#B_0>', INT(11), INT(41255), 'Você pretende retribuir isso renegando o', INT(10), 'acordo que firmei com o Presidente Gramheart?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(181), FLOAT(1.1999998092651367), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#L[1#200w7]#G[4]#M_6#B_0#S_0>', INT(11), INT(41256), "L-Longe de mim! Eu posso ter dito 'interferir',", INT(10), 'mas o que eu QUIS DIZER foi ajudar com—'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(19.33300018310547), FLOAT(301.323974609375), FLOAT(-10.815998077392578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.224998474121094), FLOAT(126.16799926757812), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.282997131347656), FLOAT(301.2239990234375), FLOAT(-10.739997863769531), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.984996795654297), FLOAT(121.28799438476562), FLOAT(7.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3889999389648438), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.099998474121094), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s1]#M_0#B_0>', INT(11), INT(41257), 'Isso também não servirá. Ele e seus colaboradores devem', INT(10), 'levar as coisas adiante com suas próprias mãos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s0]#M_0#B_0>', INT(11), INT(41258), 'Se você terá um papel a assumir dependerá', INT(10), 'dos resultados dos esforços deles.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(18.138999938964844), FLOAT(301.5260009765625), FLOAT(-8.041999816894531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.6349997520446777), FLOAT(55.88800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.07599639892578), FLOAT(301.5189208984375), FLOAT(-8.069000244140625), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.1549997329711914), FLOAT(54.447998046875), FLOAT(-0.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0169997215270996), INT(15), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.1999998092651367)])
    CallFunction("chr_look_dir", [INT(181), INT(-25), INT(0), FLOAT(1.1999998092651367)])
    CallFunction("chr_set_light_rot", [FLOAT(124.0679931640625), FLOAT(257.2879638671875), FLOAT(0.0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E[#70s9#170w8]#M_2#B_0>', INT(11), INT(41259), 'Urk... M-... Mas eu...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(19.274993896484375), FLOAT(301.4169921875), FLOAT(-10.726997375488281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.0450000762939453), FLOAT(65.60800170898438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6569998264312744), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.714999198913574), FLOAT(56.48799133300781), FLOAT(-0.0), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(181), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(190), '#E[#50s8]#M[#50sA]#B_0'])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvRyoteMaeEnd', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_move_to", [INT(190), FLOAT(18.36199951171875), FLOAT(300.0), FLOAT(-8.772998809814453), multiply(FLOAT(1.0), FLOAT(0.6999998092651367)), INT(1), INT(4194304)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(18.100997924804688), FLOAT(301.44091796875), FLOAT(-8.14699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.690998077392578), FLOAT(10.507999420166016), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.063995361328125), FLOAT(301.451904296875), FLOAT(-8.069999694824219), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.050998687744141), FLOAT(7.387998580932617), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0689997673034668), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_stop_move", [INT(190), INT(0)])
    CallFunction("CHR_SET_POS_REL", [INT(190), INT(181), INT(0), INT(0), FLOAT(0.5), INT(180)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv70580', INT(0)])
    Command("SetAnimation", [INT(190), INT(2), 'AniEv70580', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(181), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(190), INT(10), INT(1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_look_reset", [INT(181), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_chr", [INT(181), INT(190), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(181), '#E[#50s8]#M[#50s2+3]#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_0#M_A#B_0>', INT(11), INT(41260), '...Sem dúvida, foi exaltante chegar à resposta que você', INT(10), 'procurou por tanto tempo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s1]#M_A#B_0>', INT(11), INT(41261), 'No entanto, suspeito que você estava tão absorto no', INT(10), 'assunto que abriu mão de mais de um mês de repouso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(18.21099853515625), FLOAT(301.387939453125), FLOAT(-8.413997650146484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.31499481201172), FLOAT(146.68798828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.44599997997283936), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(19.154998779296875), FLOAT(143.36798095703125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.500999927520752), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#40s4]#M_A#B_0>', INT(11), INT(41262), 'Durma agora por enquanto... para que eu possa solicitar', INT(10), 'sua ajuda mais uma vez daqui em diante.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(18.100997924804688), FLOAT(301.4979248046875), FLOAT(-8.057998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.56499481201172), FLOAT(16.847999572753906), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8459999561309814), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.055999755859375), FLOAT(301.4989013671875), FLOAT(-8.044998168945312), INT(5), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E_8#M_2#B_0>', INT(11), INT(41263), 'G-Grandmaster... Tais palavras gentis são desperdiçadas', INT(10), 'comigo...'])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunction("chr_face", [INT(181), '#E[#50s9]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.0)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv70581'])
    Command("SetAnimation", [INT(190), INT(2), 'AniEv70581'])
    CallFunction("sound_play_se", [INT(41040), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(18.261993408203125), FLOAT(300.679931640625), FLOAT(-8.468997955322266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.884998321533203), FLOAT(54.967987060546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8090000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.164999008178711), FLOAT(57.12799072265625), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.056999683380127), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(181), INT(0), INT(30), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E[#50sN]#M_2#B[#50s4]>', INT(11), INT(41264), '<W700>A vitória é sua... <W500>Eu renuncio à minha reivindicação sobre o Grim', INT(10), 'Garten...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E[#40s9]#M_2#B[4]>', INT(11), INT(41265), '<W400>Quanto ao Estrato Abissal... Eu o deixarei destrancado', INT(10), 'atrás de mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(181), FLOAT(1.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E[#30s9]#M_2#B_0>', INT(11), INT(41266), '<W300>O que se segue... dependerá do resultado de hoje...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv70582'])
    Command("SetAnimation", [INT(190), INT(2), 'AniEv70582'])
    CallFunction("sound_play_se", [INT(41040), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("sound_stop_bgm", [INT(10), INT(0)])
    CallFunction("camera_lookat", [FLOAT(18.745994567871094), FLOAT(300.1859130859375), FLOAT(-9.68499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.204999923706055), FLOAT(11.087997436523438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8939998149871826), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.769996643066406), FLOAT(300.135009765625), FLOAT(-9.711997985839844), INT(10), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.364999771118164), FLOAT(13.927997589111328), FLOAT(-0.0), INT(10), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1539998054504395), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_look_ik_influence", [INT(190), FLOAT(0.2999999523162842), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41024), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(7)])
    CallFunction("camera_lookat", [FLOAT(17.97699737548828), FLOAT(301.3319091796875), FLOAT(-9.362998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.994998931884766), FLOAT(-55.75199890136719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5739998817443848), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.974998474121094), FLOAT(301.239990234375), FLOAT(-9.413997650146484), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.485000610351562), FLOAT(-68.1519775390625), FLOAT(-0.0), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.09999942779541), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(4.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(190), '#E[1]#M_A#B_0'])
    CallFunction("chr_set_look_ik_influence", [INT(190), FLOAT(0.25), INT(0)])
    CallFunction("chr_look_chr", [INT(190), INT(181), INT(0)])
    Command("SetAnimation", [INT(190), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(190), FLOAT(17.979995727539062), FLOAT(300.0), FLOAT(-9.413997650146484), FLOAT(103.06597900390625)])
    CallFunction("chr_reset_dynamic_bone", [INT(190), INT(10), INT(1)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(190), '#E[#50s0]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(190), INT(0), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(190), FLOAT(291.5059814453125), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(190), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5035), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(17.995994567871094), FLOAT(301.43798828125), FLOAT(-9.402000427246094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.044999599456787), FLOAT(110.40798950195312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8059999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.995994567871094), FLOAT(301.4139404296875), FLOAT(-9.402999877929688), INT(14), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.6349992752075195), FLOAT(110.48797607421875), FLOAT(-0.0), INT(14), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9479999542236328), INT(14), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(14), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_light_rot", [FLOAT(102.2030029296875), FLOAT(142.8809814453125), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_light_rot", [FLOAT(94.0679931640625), FLOAT(120.0), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("game_unlock_timely_words", [INT(603)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c5330', INT(1100), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(190), 'Grandmaster'])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s1]#M_A#B_0>', INT(11), INT(41267), 'Seja por meio de introdução, ou de', INT(10), 'reencontro...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(190), '#E[#50s0]#M_A#B_0'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s0]#M_A#B_0>', INT(11), INT(41268), 'Eu sou a líder da Ouroboros—aquela que chamam de', INT(10), 'Grandmaster.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(17.946998596191406), FLOAT(301.39794921875), FLOAT(-9.404998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.044998168945312), FLOAT(96.46298217773438), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1729998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.959999084472656), FLOAT(301.35693359375), FLOAT(-9.39699935913086), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.644996643066406), FLOAT(91.4229736328125), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.497999668121338), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(190), INT(159), FLOAT(0.5)])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvRyoteMae', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_0#M_A#B_0>', INT(11), INT(41269), 'Faz apenas alguns dias desde nossa última presença compartilhada,', INT(10), 'Jorda.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(190), '#E[#50s1]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(190), INT(19), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s4]#M_A#B_0>', INT(11), INT(41270), 'Mas você, Renne, eu mal reconheço. Foi depois do', INT(10), 'incidente da Aureole que falamos pela última vez, correto?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.2219996452331543), FLOAT(301.3919677734375), FLOAT(-4.033998489379883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.274999618530273), FLOAT(-14.911998748779297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0289998054504395), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.2129998207092285), FLOAT(301.39990234375), FLOAT(-4.038000106811523), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7949998378753662), FLOAT(-23.071998596191406), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9879999160766602), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvDisarm'])
    Command("Cmd_text_06", [INT(19), INT(15), INT(14), '<#E[#60s1]#M_0#B_0>', INT(11), INT(41271), 'Isso mesmo—faz bastante tempo,', INT(10), 'Grandmaster.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), INT(15), INT(14), '<#E[#60s8]#M_0#B_0>', INT(11), INT(41272), 'Acredito que foi logo antes de eu deixar a sociedade que você', INT(10), 'se materializou diante de mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.0130000114440918), FLOAT(301.3419189453125), FLOAT(0.07799997925758362), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.52499771118164), FLOAT(-84.83200073242188), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9449999332427979), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0379996299743652), FLOAT(301.3189697265625), FLOAT(0.08899998664855957), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.924999237060547), FLOAT(-80.6719970703125), FLOAT(1.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1039996147155762), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(162), INT(2), 'AniEvDisarm'])
    CallFunction("chr_look_chr", [INT(159), INT(19), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(159), INT(15), INT(14), '<#L_0#G[2]#M_2#B_0>', INT(11), INT(41273), 'Não me diga... Foi assim que aconteceu com Ixs também?'])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("chr_face", [INT(159), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(159), INT(190), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(190), INT(159), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_8#M_0#B_0>', INT(11), INT(41274), 'Sim, embora eu não possa divulgar as palavras trocadas', INT(10), 'entre nós.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), INT(15), INT(14), '<#E[#60s8#150w3]#M_0#B_0>', INT(11), INT(41275), '...Imaginei. Não vou me incomodar em perguntar, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.005000114440918), FLOAT(301.576904296875), FLOAT(-3.2729997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.154998779296875), FLOAT(-39.31199645996094), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.065000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0190000534057617), FLOAT(301.5589599609375), FLOAT(-3.3999996185302734), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.914999008178711), FLOAT(-45.55198669433594), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1079998016357422), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvDisarm'])
    CallFunction("chr_set_light_rot", [FLOAT(116.44097900390625), FLOAT(120.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#E[3#260w0[autoE0]]#M_2#B_0>', INT(11), INT(41276), 'Muito escrupulosa para a cabeça de uma cobra. Não que seja', INT(10), 'novidade, mas sou Van Arkride: spriggan de aluguel.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(190), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#E_8#M_0#B_0>', INT(11), INT(41277), 'Schwarzer, Graham e os outros provavelmente teriam', INT(10), 'feito muito mais alvoroço por causa disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(17.977996826171875), FLOAT(301.344970703125), FLOAT(-9.395999908447266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.194000244140625), FLOAT(103.99697875976562), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7979998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(17.89099884033203), FLOAT(301.27099609375), FLOAT(-9.407997131347656), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.4739990234375), FLOAT(99.43698120117188), FLOAT(2.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.115999221801758), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(190), FLOAT(0.7999999523162842), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvRyoteMaeEnd', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s3]#M_2#B_0>', INT(11), INT(41278), 'Infelizmente, eles não estão presentes. Há apenas eu tendo', INT(10), 'audiência com todos vocês.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s0]#M_A#B_0>', INT(11), INT(41279), 'Isso, também, foi uma inevitabilidade, ó andarilho no', INT(10), 'limiar da escuridão antes do amanhecer.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#E_2#M[2]#B_0>', INT(11), INT(41280), 'Ggh...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), INT(15), INT(14), '<#E_8#M_2#B_0>', INT(11), INT(41281), 'Como...?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(190), FLOAT(0.5)])
    CallFunction("chr_face", [INT(190), '#E[#50s1]#M_A#B_0'])
    CallFunction("chr_move_to", [INT(190), FLOAT(10.345996856689453), FLOAT(300.0), FLOAT(-10.315998077392578), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(4194304)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(6.9739990234375), FLOAT(301.6439208984375), FLOAT(-0.028999999165534973), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.164997100830078), FLOAT(-8.11199951171875), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2209997177124023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.96500015258789), FLOAT(-17.751998901367188), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(0), FLOAT(132.0570068359375), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(2), FLOAT(127.37899780273438), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(3), FLOAT(140.60498046875), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(4), FLOAT(149.24298095703125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(5), FLOAT(149.81396484375), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(6), FLOAT(140.1319580078125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(10), FLOAT(116.10299682617188), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(11), FLOAT(125.81298828125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(12), FLOAT(108.65899658203125), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(19), FLOAT(123.47000122070312), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("chr_turn_to", [INT(159), FLOAT(112.30599975585938), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(5), INT(15), INT(14), '<#E_2#M_2#B_0>', INT(11), INT(41282), 'Depois de ouvir seu nome tantas vezes, eu esperava que', INT(10), 'pudéssemos nos encontrar um dia.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.4509992599487305), FLOAT(301.468994140625), FLOAT(-4.130998611450195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.434999465942383), FLOAT(-99.9119873046875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8420000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.422999382019043), FLOAT(301.4609375), FLOAT(-4.10999870300293), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.07499885559082), FLOAT(-97.6719970703125), FLOAT(1.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9849998950958252), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(12), INT(15), INT(14), '<#E_2#M_0#B_0>', INT(11), INT(41283), 'Mas tenho a impressão de que você só está aqui para algumas', INT(10), 'palavras rápidas, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.3969993591308594), FLOAT(300.8729248046875), FLOAT(-3.119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.7149996757507324), FLOAT(-42.59199523925781), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.305999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.9860000610351562), FLOAT(300.907958984375), FLOAT(-3.2079992294311523), INT(30), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.6329994201660156), FLOAT(-44.433990478515625), FLOAT(1.0), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(35.0), FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(190), INT(0)])
    CallFunction("chr_set_pos", [INT(190), FLOAT(10.345996856689453), FLOAT(300.0), FLOAT(-10.315998077392578), FLOAT(291.5059814453125)])
    CallFunction("chr_turn_to", [INT(190), FLOAT(315.0), multiply(FLOAT(120.0), FLOAT(0.2999999523162842)), INT(0), INT(3)])
    CallFunction("chr_update", [INT(190)])
    CallFunction("chr_look_chr", [INT(0), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(190), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(190), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(0), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(2), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(3), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(6), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(4), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(10), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(5), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(11), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(19), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(12), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(159), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(190), INT(10), INT(1)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(190), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("chr_look_chr", [INT(190), INT(12), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E_0#M_A#B_0>', INT(11), INT(41284), 'De fato, Princesa Prateada. Meus cumprimentos se estendem a você,', INT(10), 'Espada da Beleza, e ao antigo Leão Rugidor.'])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_look_chr", [INT(190), INT(5), FLOAT(1.1999998092651367)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(190), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s1]#M_A#B_0>', INT(11), INT(41285), 'Bem como à sacerdotisa das chamas, prodígio de', INT(10), 'Langport, concierge da Marduk, receptáculo angelical, e', INT(10), 'iteração atual da Ladra Fantasma Grimcat.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(10.292999267578125), FLOAT(301.406005859375), FLOAT(-10.27499771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.204994201660156), FLOAT(103.64797973632812), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0069999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.265998840332031), FLOAT(301.3389892578125), FLOAT(-10.323997497558594), INT(25), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.844993591308594), FLOAT(115.36798095703125), FLOAT(3.0), INT(25), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4879999160766602), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(181), INT(16)])
    CallFunction("chr_look_chr", [INT(190), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s9]#M_A#B_0>', INT(11), INT(41286), 'Embora as palavras que deveriam ser tecidas sejam', INT(10), 'muitas, confundir vocês não é minha intenção.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvTeukase', INT(-1), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s0]#M_A#B_0>', INT(11), INT(41287), 'Primeiro, testemunhem o destino que se aproxima, confrontem-no e', INT(10), 'cheguem à sua decisão.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), INT(15), INT(14), '<#E[1]#M_0#B_0>', INT(11), INT(41288), '...Parece razoável o suficiente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(190), '#E[#50s1]#M_A#B_0'])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvTeukaseEnd', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(10.656997680664062), FLOAT(300.532958984375), FLOAT(-9.764999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.604999542236328), FLOAT(-88.43197631835938), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.449996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(190), INT(16384)])
    CallFunction("chr_look_chr", [INT(190), INT(181), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s0]#M_A#B_0>', INT(11), INT(41289), 'Cuide do professor, Ulrika.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(20.521995544433594), FLOAT(301.992919921875), FLOAT(-8.923999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.204998016357422), FLOAT(95.88800048828125), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.6619997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(20.547996520996094), FLOAT(301.844970703125), FLOAT(-8.949996948242188), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.004997253417969), FLOAT(99.447998046875), FLOAT(-3.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.87299919128418), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(191)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOff'])
    CallFunction("chr_set_pos", [INT(191), FLOAT(20.52399444580078), FLOAT(300.0), FLOAT(-8.919998168945312), FLOAT(262.25)])
    CallFunction("chr_update", [INT(191)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3002), INT(501), INT(191), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(501), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(501), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOn'])
    CallFunction("chr_set_alpha", [INT(191), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(191), '#L[2,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), INT(15), INT(14), '<#E[5]#M_0#B_0>', INT(11), INT(41290), '<C1>Ah, pode deixar, <C6>G-Master</C>! ♪', INT(10), 'Tô super passada e honrada por você me chamar. ☆'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("sound_play_se", [INT(41087), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_move_to", [INT(191), FLOAT(19.36499786376953), FLOAT(299.052001953125), FLOAT(-9.681999206542969), FLOAT(2.0), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(191), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("chr_wait_move", [INT(191)])
    CallFunction("camera_lookat", [FLOAT(19.147994995117188), FLOAT(300.3309326171875), FLOAT(-9.780998229980469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.965000152587891), FLOAT(48.48799133300781), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7249999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(19.079994201660156), FLOAT(300.1859130859375), FLOAT(-9.746997833251953), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.885000228881836), FLOAT(46.967987060546875), FLOAT(-3.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8020000457763672), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), INT(15), INT(14), '<#E_8#M_0#B_0>', INT(11), INT(41291), '<C1>Vamos lá. De pé, <C6>Prof</C>!', INT(10), 'Apagar aqui só vai te dar um resfriado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), INT(15), INT(14), '<#E_4#M_0#B_0>', INT(11), INT(41292), '<C1>Vou te ajudar a deslogar,', INT(10), 'então <C6>acorda aí</C> um segundinho, tá bom? ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(18.854995727539062), FLOAT(300.0718994140625), FLOAT(-9.805000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.915000915527344), FLOAT(76.927978515625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7929999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(18.82599639892578), FLOAT(300.1119384765625), FLOAT(-9.786998748779297), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.474998474121094), FLOAT(72.64797973632812), FLOAT(-3.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9639999866485596), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(181), INT(15), INT(14), '<#E[9]#M_2#B_0>', INT(11), INT(41293), '<W300>Nngh... Urgh...'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(181), INT(2), 'AniEv70583', FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(18.91399383544922), FLOAT(300.8819580078125), FLOAT(-9.39699935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.764999389648438), FLOAT(101.8079833984375), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.506999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.764999389648438), FLOAT(101.8079833984375), FLOAT(4.0), INT(12), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.049999237060547), INT(12), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    CallFunction("chr_look_reset", [INT(190), FLOAT(0.5)])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(290.2908935546875), multiply(FLOAT(120.0), FLOAT(0.5)), INT(0), INT(3)])
    CallFunction("sound_play_se", [INT(42038), FLOAT(-8.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(500), FLOAT(18.45800018310547), FLOAT(299.0), FLOAT(-8.766998291015625), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(500), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(500), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(501), FLOAT(19.36499786376953), subtract(FLOAT(300.0), FLOAT(0.5)), FLOAT(-9.681999206542969), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(501), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(501), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00415'])
    Command("Cmd_text_06", [INT(182), INT(15), INT(14), '<#E[5]#M_0#B_0>', INT(11), INT(41294), '<C1>Parabéns por <C6>zerar 100%</C>, aliás! ☆', INT(10), 'Tamo junto pro que der e vier! ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(-2), FLOAT(18.45800018310547), FLOAT(299.0), FLOAT(-8.766998291015625), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(1.1999998092651367)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_alpha", [INT(181), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_se", [INT(42038), INT(1)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(-2), FLOAT(19.36499786376953), subtract(FLOAT(300.0), FLOAT(0.5)), FLOAT(-9.681999206542969), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(1.1999998092651367)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOff'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(10.333999633789062), FLOAT(301.406005859375), FLOAT(-10.30999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.524999618530273), FLOAT(135.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.336997985839844), FLOAT(301.3629150390625), FLOAT(-10.312999725341797), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.684999465942383), FLOAT(135.0), FLOAT(0.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.995999813079834), INT(15), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(501), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_light_rot", [FLOAT(139.83099365234375), FLOAT(116.44097900390625), FLOAT(0.0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(190), INT(2), 'AniEvTemune', FLOAT(0.3999999761581421), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(190), INT(15), INT(14), '<#E[#50s3#200w4]#M_A#B_0>', INT(11), INT(41295), 'Aguardo nosso próximo encontro—ao fim do', INT(10), 'girar dos céus.'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41620), FLOAT(-12.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42006), FLOAT(-8.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3009), INT(508), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(508), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(508), FLOAT(0.5999999046325684), INT(0), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(10), INT(0)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42006), INT(2)])
    CallFunction("sound_stop_se", [INT(41620), INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(508), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(506), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(509), INT(0), FLOAT(0.0)])
    CallFunction("CHR_ERASE", [INT(190)])
    CallFunction("map_change_env", [INT(7)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.231998443603516), FLOAT(301.3349609375), FLOAT(-10.205997467041016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.6449995040893555), FLOAT(135.8079833984375), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(17.323997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(19.48699951171875), INT(30), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3012), INT(511), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(511), INT(190), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("effect_set_speed", [INT(65535), INT(511), FLOAT(0.44999992847442627), INT(0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_set_display_name", [INT(40501), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(40501), INT(15), INT(14), '<#E_0#M_0#B_0>', INT(11), INT(41296), '<C1>Guardião final derrotado. Grim Garten, Nono', INT(10), 'Domínio: Libertação garantida.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40501), INT(15), INT(14), '<#E_0#M_0#B_0>', INT(11), INT(41297), '<C1>Todos os domínios do Grim Garten conquistados com sucesso.', INT(10), 'Aguardamos ansiosamente seus futuros empreendimentos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(2)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_set_auto", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Assim, Van e companhia limparam o Grim Garten', INT(10), 'com grande estilo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>No entanto, eles não podiam compartilhar os resultados com os', INT(10), 'outros grupos nem contatar a fundação, provavelmente devido', INT(10), 'a mais restrições na rede orbal de Edith.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(65535), '<C1>Muitos pontos de preocupação ainda restavam, desde o', INT(10), 'registro que deixou Novartis delirando de alegria até as', INT(10), 'palavras persistentes da líder da sociedade...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>No entanto, assim como a Grã-Mestra havia dito, havia', INT(10), 'outras prioridades que exigiam atenção', INT(10), 'no momento.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    Command("Cmd_text_06", [INT(65535), '<C1>Com isso, Van e companhia decidiram fazer uma pausa', INT(10), 'e realizar seus preparativos finais antes de irem para', INT(10), 'o setor onde o presidente os aguardava.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x418ac
    set_current_function("SB_09G_04_01_END")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0336_10s', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_04_01_END

    CallFunction("event_reset_allskip", [])
    CallFunction("sound_stop_bgm", [FLOAT(0.5), INT(0)])
    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("map_set_color", [INT(1), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("map_reset_atomosphere_param", [FLOAT(0.0), INT(3)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("set_flag", [INT(620)])
    CallFunction("btl_unlock_enemy_note_flag", ['chr0336_10s'])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(1)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("trophy_unlock", [INT(45)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41a14
    set_current_function("FD_BOSS_IN_09")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(6099), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_09

    CallFunction("EVENT_BEGIN", [INT(6099)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41a41
    set_current_function("FD_BOSS_IN_09_END")
    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33569), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(33572), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-83.5), UNDEF(0x0), FLOAT(284.0198974609375), UNDEF(0x0), FLOAT(83.5), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-83.5), UNDEF(0x0), FLOAT(284.0198974609375), UNDEF(0x0), FLOAT(83.5), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_09_END

    CallFunction("flag", [INT(33569)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33572)])
    JumpWhenFalse("Loc_49", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-83.5), FLOAT(284.0198974609375), FLOAT(83.5), FLOAT(135.0)])
    CallFunction("EVENT_END", [])
    JUMP('Loc_50')

    Label("Loc_49")

    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-83.5), FLOAT(284.0198974609375), FLOAT(83.5), FLOAT(135.0)])
    CallFunction("EVENT_END", [])

    Label("Loc_50")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41b62
    set_current_function("FD_BTL_09_00")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(6018), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_09_00

    CallFunction("EVENT_BEGIN", [INT(6018)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41b8f
    set_current_function("FD_BTL_09_00_END")
    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_09_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions FD_BTL_09_00_END

    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_09_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41bbf
    set_current_function("FD_BTL_09_01")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(6019), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_09_01

    CallFunction("EVENT_BEGIN", [INT(6019)])
    CallFunction("event_entry_chr", [INT(181), INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x41c0d
    set_current_function("FD_BTL_09_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_09_01_END

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()