from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5890",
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
	name= "EMO_MOYA_LOOP",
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
	name= "FD_BOSS_IN_08",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BOSS_IN_08_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_08_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_08_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_08_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_08_01_END",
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
	name= "MayaEventsb_08g_01_00",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEventsb_08g_01_00ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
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
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_08G_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_08G_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_08G_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_08G_01_01_END",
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
	name= "chr_attach_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_animeclip_by_anifunc",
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
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_release_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_set_animeclip_frame",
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
	name= "chr_set_dynamic_bone_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(0)],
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
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_emotion",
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
	name= "debug_wait",
	input_args  = [],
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
	name= "effect_release",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "event_maya_scene_attach_camera",
	input_args  = [UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_detach_camera",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_load_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_release",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_origin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_wait_animeclip",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "map_load_npc_table",
	input_args  = [UNDEF(0x2)],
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
	name= "set_game_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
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
#original file addr: 0x23620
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
#original file addr: 0x23632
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
#original file addr: 0x23648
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
#original file addr: 0x2365e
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
#original file addr: 0x23674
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
#original file addr: 0x2369e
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
#original file addr: 0x236b9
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
#original file addr: 0x236d4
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
#original file addr: 0x236f9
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
#original file addr: 0x23719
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
#original file addr: 0x23743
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
#original file addr: 0x2375e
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
#original file addr: 0x23792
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
#original file addr: 0x237a8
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
#original file addr: 0x237c3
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
#original file addr: 0x237e3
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
#original file addr: 0x2380d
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
#original file addr: 0x23832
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
#original file addr: 0x2386b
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
#original file addr: 0x2388b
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
#original file addr: 0x238ba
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
#original file addr: 0x238e9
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
#original file addr: 0x23918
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
#original file addr: 0x2393d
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
#original file addr: 0x23962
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
#original file addr: 0x2397d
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
#original file addr: 0x23993
    set_current_function("event_maya_scene_load_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_load_animeclip

    Command("Cmd_event_02", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239b3
    set_current_function("event_maya_scene_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_release

    Command("Cmd_event_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239c9
    set_current_function("event_maya_scene_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_play_animeclip

    Command("Cmd_event_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239e4
    set_current_function("event_maya_scene_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_wait_animeclip

    Command("Cmd_event_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x239fa
    set_current_function("event_maya_scene_set_origin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_origin

    Command("Cmd_event_06", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a29
    set_current_function("event_maya_scene_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_animeclip_frame

    Command("Cmd_event_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a44
    set_current_function("event_maya_scene_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_camera

    Command("Cmd_event_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a5f
    set_current_function("event_maya_scene_attach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_camera

    Command("Cmd_event_09", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a7f
    set_current_function("event_maya_scene_detach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_camera

    Command("Cmd_event_0A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23a9a
    set_current_function("event_maya_scene_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_chr

    Command("Cmd_event_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23aba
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
#original file addr: 0x23adf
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
#original file addr: 0x23b04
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
#original file addr: 0x23b1a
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
#original file addr: 0x23b35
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
#original file addr: 0x23b42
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
#original file addr: 0x23b62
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
#original file addr: 0x23b9b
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
#original file addr: 0x23bb6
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
#original file addr: 0x23bd6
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
#original file addr: 0x23bec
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
#original file addr: 0x23bf9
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
#original file addr: 0x23c1e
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
#original file addr: 0x23c35
    set_current_function("debug_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

#Instructions debug_wait

    Command("Cmd_unknown_4_06", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23c42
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
#original file addr: 0x23c58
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
#original file addr: 0x23c6e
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
#original file addr: 0x23c9d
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
#original file addr: 0x23cc2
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
#original file addr: 0x23cf1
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
#original file addr: 0x23d0c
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
#original file addr: 0x23d27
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
#original file addr: 0x23d4c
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
#original file addr: 0x23d62
    set_current_function("chr_load_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_load_animeclip_by_anifunc

    Command("Cmd_characters_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23d83
    set_current_function("chr_release_animeclip_by_anifunc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(38), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions chr_release_animeclip_by_anifunc

    Command("Cmd_characters_26", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23da4
    set_current_function("chr_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame

    Command("Cmd_characters_27", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23dc4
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
#original file addr: 0x23de4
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
#original file addr: 0x23e04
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
#original file addr: 0x23e24
    set_current_function("chr_attach_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(89), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_alpha

    Command("Cmd_characters_59", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23e4a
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
#original file addr: 0x23e65
    set_current_function("chr_set_dynamic_bone_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_influence

    Command("Cmd_characters_5F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23e8f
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
#original file addr: 0x23eaf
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
#original file addr: 0x23ed9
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
#original file addr: 0x23eef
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
#original file addr: 0x23f1e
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
#original file addr: 0x23f39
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
#original file addr: 0x23f6d
    set_current_function("chr_stop_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(139), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_emotion

    Command("Cmd_characters_8B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23f83
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23fc2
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
#original file addr: 0x24001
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
#original file addr: 0x24040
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
#original file addr: 0x2407f
    set_current_function("EMO_MOYA_LOOP")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions EMO_MOYA_LOOP

    CallFunction("chr_show_emotion", [INT(33), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x240be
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
#original file addr: 0x240d0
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
#original file addr: 0x240e7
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
#original file addr: 0x24102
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
#original file addr: 0x24140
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
#original file addr: 0x24160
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
#original file addr: 0x24176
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
#original file addr: 0x24195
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
#original file addr: 0x241bc
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 105,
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
#original file addr: 0x2421d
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
#original file addr: 0x24235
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
#original file addr: 0x24259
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
#original file addr: 0x24266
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
#original file addr: 0x24273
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
#original file addr: 0x24293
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
#original file addr: 0x242ae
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
#original file addr: 0x242c4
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
#original file addr: 0x242da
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
#original file addr: 0x242ff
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
#original file addr: 0x24315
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
#original file addr: 0x2433a
    set_current_function("effect_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_release

    Command("Cmd_unknown_5_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2435a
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
#original file addr: 0x24389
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
#original file addr: 0x243ae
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
#original file addr: 0x243f6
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
#original file addr: 0x2444d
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
#original file addr: 0x244a4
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
#original file addr: 0x244d8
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
#original file addr: 0x24502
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
#original file addr: 0x24536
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
#original file addr: 0x24560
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
#original file addr: 0x2457b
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
#original file addr: 0x245a0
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
#original file addr: 0x245e0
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
#original file addr: 0x24614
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
#original file addr: 0x2462a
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
#original file addr: 0x2464f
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
#original file addr: 0x24679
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
#original file addr: 0x246b7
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
#original file addr: 0x24713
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
#original file addr: 0x24729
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
#original file addr: 0x24749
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
#original file addr: 0x24764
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
#original file addr: 0x2479d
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
#original file addr: 0x247c2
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
#original file addr: 0x247cf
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
#original file addr: 0x247e5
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
#original file addr: 0x247f2
    set_current_function("DOF_ON")
    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 134,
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
#original file addr: 0x248a0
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
#original file addr: 0x248d6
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
#original file addr: 0x2585f
    set_current_function("PARTY_SETARM")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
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
    JumpWhenFalse("Loc_45", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_45")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_46", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(15), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(15), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_46")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_47", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_47")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_48", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_48")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_49", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_49")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_50", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_50")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_51", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_51")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_52", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_52")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_53", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_53")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_54", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_54")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_55", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(9), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(9), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_55")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_56", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_56")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_57", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_57")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_58", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_58")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_59", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(107), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(107), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_59")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_60", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_60")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_61", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(13), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(13), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_61")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_62", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(7), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(7), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_62")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_63", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(14), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(14), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_63")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_64", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(112), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(112), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_64")

    CallFunction("party_is_join", [INT(108), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(108)])
    JumpWhenFalse("Loc_65", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(108), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(108), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_65")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_66", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(159), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_66")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_67", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_67")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_68", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_68")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_69", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_69")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_70", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(149), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(149), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_70")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_71", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_71")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_72", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_72")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_73", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_73")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_74", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_74")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_75", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_75")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_76", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_76")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_77", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniBtlWait', LoadVar("PARAM_1"), LoadVar("PARAM_0")])

    Label("Loc_77")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x268ea
    set_current_function("CHR_SHOW")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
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
#original file addr: 0x26929
    set_current_function("CHR_ERASE")
    add_struct(
	id = 76,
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
#original file addr: 0x26968
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x269aa
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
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
#original file addr: 0x26abb
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 83,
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
#original file addr: 0x26b4a
    set_current_function("Init")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5890_0', UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d5890', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_78", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5890_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)

    Label("Loc_78")

    CallFunction("map_load_npc_table", ['t_npc_d5890'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26ba8
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(101), UNDEF(0x0), INT(2887), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_79", LoadResult(0))
    CallFunction("map_set_heal_obj", ['HealObj00', INT(101), INT(2887), INT(0)])

    Label("Loc_79")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x26c03
    set_current_function("SB_08G_01_00")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2061), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(0.7039999961853027), UNDEF(0x0), FLOAT(-24.93499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5199995040893555), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.631999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32315), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/ev3chapter03c__62', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/ev3grim__040', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'battle/cr0306_20_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'event/ev3hl_08g_01_00_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(211), UNDEF(0x0), INT(62990), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8599998950958252), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-15.759998321533203), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-11.211997985839844), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.171999990940094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-12.826000213623047), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7739999294281006), UNDEF(0x0), FLOAT(-0.19699996709823608), UNDEF(0x0), FLOAT(-8.864997863769531), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.23100000619888306), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-9.932998657226562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.621999740600586), UNDEF(0x0), FLOAT(-0.07899999618530273), UNDEF(0x0), FLOAT(-9.536998748779297), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.0699996948242188), UNDEF(0x0), FLOAT(-0.1369999647140503), UNDEF(0x0), FLOAT(-11.812000274658203), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7630000114440918), UNDEF(0x0), FLOAT(-0.07999998331069946), UNDEF(0x0), FLOAT(-10.53799819946289), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.9099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-13.593997955322266), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.8389997482299805), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-14.690998077392578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.400999069213867), UNDEF(0x0), FLOAT(-0.0429999977350235), UNDEF(0x0), FLOAT(-13.54800033569336), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9499998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.71999740600586), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.448999404907227), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-15.71999740600586), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.800999641418457), UNDEF(0x0), FLOAT(-0.1979999542236328), UNDEF(0x0), FLOAT(-13.606998443603516), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-5.644998550415039), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-14.32699966430664), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.000999927520752), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-14.46099853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.97499942779541), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-14.847000122070312), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-12.67300033569336), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-4.938999176025391), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.557998657226562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.025999069213867), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.284000396728516), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1919994354248047), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.89999771118164), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-7.654998779296875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-1.7549996376037598), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-8.178997039794922), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-36.31599426269531), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(2.072999954223633), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-3.5929994583129883), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32404), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.756999969482422), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35890), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(510), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M[2]#B_0><K>', UNDEF(0x0), "(Huh...? What's this I'm picking up on...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0><K>', UNDEF(0x0), '(Did the Genesis do a rewind...?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nah. If I had to guess...)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41295), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(2.072999954223633), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-36.90599060058594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_4#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8599998950958252), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.307998657226562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.4949951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.171999990940094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.332000732421875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7739999294281006), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.772994995117188), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.23100000619888306), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.94300079345703), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.621999740600586), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.64299774169922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.0699996948242188), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.12999725341797), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7630000114440918), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.365997314453125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.9099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.063995361328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.8389997482299805), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.492996215820312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.400999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.857994079589844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.1919994354248047), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.55699920654297), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.448999404907227), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.97699737548828), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.800999641418457), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.279998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-5.644998550415039), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.662994384765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.000999927520752), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.607994079589844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.97499942779541), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.717994689941406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.974998474121094), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-4.938999176025391), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.169998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.025999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.98699951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.9499998092651367), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.969993591308594), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.290000915527344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-1.7549996376037598), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.89299774169922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.23499995470046997), UNDEF(0x0), FLOAT(1.2209997177124023), UNDEF(0x0), FLOAT(-36.35198974609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4089999198913574), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(-37.74598693847656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1329999566078186), UNDEF(0x0), FLOAT(1.3249998092651367), UNDEF(0x0), FLOAT(-36.3699951171875), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32404), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35890), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35890), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25999999046325684), UNDEF(0x0), FLOAT(1.430999755859375), UNDEF(0x0), FLOAT(-36.38600158691406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.7969970703125), UNDEF(0x0), FLOAT(125.53298950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.934999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3349999189376831), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(-36.282989501953125), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8599998950958252), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.29999542236328), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-21.751998901367188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.171999990940094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.365997314453125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7739999294281006), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-19.404998779296875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.23100000619888306), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-20.472999572753906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.621999740600586), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-20.076995849609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.0699996948242188), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.35199737548828), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7630000114440918), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-21.07799530029297), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.9099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.133995056152344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.8389997482299805), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.230995178222656), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.400999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.087997436523438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.1919994354248047), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-20.43999481201172), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.448999404907227), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.259994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.800999641418457), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.146995544433594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-5.644998550415039), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.86699676513672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.000999927520752), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.000999450683594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.97499942779541), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.386993408203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.212997436523438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-4.938999176025391), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.097999572753906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.025999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-20.823997497558594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.9499998092651367), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.259994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-18.19499969482422), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-1.7549996376037598), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-18.718994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40962), UNDEF(0x0), 'Hello there, and my commendations.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40963), UNDEF(0x0), "<C1>'Sup, chat? Short day no see! ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8599998950958252), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.307998657226562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.4949951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.171999990940094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.332000732421875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7730000019073486), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.48199462890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.483993530273438), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.5669994354248047), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.044998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.0769996643066406), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.30500030517578), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.6979999542236328), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.479995727539062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.9099998474121094), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.063995361328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.8389997482299805), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.492996215820312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.400999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.857994079589844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.1919994354248047), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.55999755859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.448999404907227), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.97699737548828), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.800999641418457), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.279998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-5.644998550415039), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.662994384765625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.000999927520752), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.607994079589844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.97499942779541), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.717994689941406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.133999824523926), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.974998474121094), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-4.938999176025391), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.169998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.025999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.98699951171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.9499998092651367), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.969993591308594), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.7749998569488525), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-23.290000915527344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-1.7549996376037598), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.89299774169922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8469998836517334), UNDEF(0x0), FLOAT(1.376999855041504), UNDEF(0x0), FLOAT(-28.347999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.322998046875), UNDEF(0x0), FLOAT(8.012996673583984), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9639999866485596), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7919998168945312), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40964), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L[10]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[110]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_0#G[2]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40965), UNDEF(0x0), '(Van...)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40966), UNDEF(0x0), "(Damn... He's way past being pissed off.)", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.375), UNDEF(0x0), FLOAT(0.8939998149871826), UNDEF(0x0), FLOAT(-36.108001708984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5289993286132812), UNDEF(0x0), FLOAT(177.68096923828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.84499740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2149999737739563), UNDEF(0x0), FLOAT(1.001999855041504), UNDEF(0x0), FLOAT(-36.09999084472656), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.964999198913574), UNDEF(0x0), FLOAT(176.77099609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.63399887084961), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5020), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40967), UNDEF(0x0), "At long last, you verge on the Garten's final domain:", UNDEF(0x0), INT(10), UNDEF(0x0), 'the site, I venture, of what will substantially serve as', UNDEF(0x0), INT(10), UNDEF(0x0), 'the climactic confrontation.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40968), UNDEF(0x0), 'Though it would appear the spriggan here is less than', UNDEF(0x0), INT(10), UNDEF(0x0), 'pleased with that.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_0#G[0]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#L_0#G[0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_0#G[0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#L_0#G[0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(341.7559814453125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40969), UNDEF(0x0), "<C1>Wait, deadass? What's the deal, OnlyVans?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8329999446868896), UNDEF(0x0), FLOAT(1.372999668121338), UNDEF(0x0), FLOAT(-28.43499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.13700008392334), UNDEF(0x0), FLOAT(-74.01699829101562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9289999008178711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8659999370574951), UNDEF(0x0), FLOAT(1.3739995956420898), UNDEF(0x0), FLOAT(-28.410995483398438), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.136999130249023), UNDEF(0x0), FLOAT(-66.97698974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9670000076293945), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L[10#200w114]#G[44#200w1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40970), UNDEF(0x0), "Enough with the weird nicknames already. And don't", UNDEF(0x0), INT(10), UNDEF(0x0), "go playin' dumb with me, Imaginator.", UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8329999446868896), UNDEF(0x0), FLOAT(1.370999813079834), UNDEF(0x0), FLOAT(-28.3489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.542999267578125), UNDEF(0x0), FLOAT(19.342994689941406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9459998607635498), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0229997634887695), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[7#300w6[autoE6]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40971), UNDEF(0x0), "I didn't catch the whole story, but... You went and", UNDEF(0x0), INT(10), UNDEF(0x0), "recreated the Grendel Zolga, didn't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.27699995040893555), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(-24.737998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9829998016357422), UNDEF(0x0), FLOAT(62.342987060546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.064999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40972), UNDEF(0x0), 'W-Wait, that happened?!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40973), UNDEF(0x0), "Y-You're saying he cloned it or something?!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.178998947143555), UNDEF(0x0), FLOAT(1.1689996719360352), UNDEF(0x0), FLOAT(-26.33599853515625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.542999267578125), UNDEF(0x0), FLOAT(-3.13700008392334), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5819997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.281000137329102), UNDEF(0x0), FLOAT(1.1679997444152832), UNDEF(0x0), FLOAT(-26.33099365234375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[33333332[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40974), UNDEF(0x0), 'Yes, something like that. Except the color was one of', UNDEF(0x0), INT(10), UNDEF(0x0), 'pure night instead.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E[3#230w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40975), UNDEF(0x0), "It had copied most of the original's abilities... Though", UNDEF(0x0), INT(10), UNDEF(0x0), 'it fell short trying to capture his overwhelming aura.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.560999870300293), UNDEF(0x0), FLOAT(0.873999834060669), UNDEF(0x0), FLOAT(-36.12699890136719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.177000045776367), UNDEF(0x0), FLOAT(1.1929998397827148), UNDEF(0x0), FLOAT(-24.560997009277344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(0.8539998531341553), UNDEF(0x0), FLOAT(-35.983001708984375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40976), UNDEF(0x0), 'Even then, that thing squicked me out like crazy.', UNDEF(0x0), INT(10), UNDEF(0x0), "Probably because this guy didn't have so much as a", UNDEF(0x0), INT(10), UNDEF(0x0), 'speck of emotion for doing it.', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40977), UNDEF(0x0), "I've no rejoinder.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8320000171661377), UNDEF(0x0), FLOAT(1.1640000343322754), UNDEF(0x0), FLOAT(-25.65599822998047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.806999921798706), UNDEF(0x0), FLOAT(1.4659996032714844), UNDEF(0x0), FLOAT(-27.20800018310547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.9800000190734863), UNDEF(0x0), FLOAT(1.2269997596740723), UNDEF(0x0), FLOAT(-25.82799530029297), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7559998035430908), UNDEF(0x0), FLOAT(1.4759998321533203), UNDEF(0x0), FLOAT(-27.149993896484375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_4#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40978), UNDEF(0x0), 'Psh. Listen to this guy, deadpanning it up.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Only makes him even more of a dick.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40979), UNDEF(0x0), 'If what they say is true, then we cannot overlook this', UNDEF(0x0), INT(10), UNDEF(0x0), 'in the slightest.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.40599989891052246), UNDEF(0x0), FLOAT(1.0169997215270996), UNDEF(0x0), FLOAT(-25.49799346923828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.342998504638672), UNDEF(0x0), FLOAT(40.02299499511719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.241999626159668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.18699997663497925), UNDEF(0x0), FLOAT(1.053999900817871), UNDEF(0x0), FLOAT(-25.370994567871094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.46299934387207), UNDEF(0x0), FLOAT(41.222991943359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.241999626159668), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40980), UNDEF(0x0), 'Agreed. The very act tramples on the hearts of those', UNDEF(0x0), INT(10), UNDEF(0x0), 'who were involved in that incident.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40981), UNDEF(0x0), 'And Van has every right to be angry about that.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.86299991607666), UNDEF(0x0), FLOAT(1.0869998931884766), UNDEF(0x0), FLOAT(-26.968994140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.280999183654785), UNDEF(0x0), FLOAT(1.247999668121338), UNDEF(0x0), FLOAT(-28.535995483398438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.979999542236328), UNDEF(0x0), FLOAT(1.121999740600586), UNDEF(0x0), FLOAT(-27.016998291015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40982), UNDEF(0x0), "You're...talking about what happened to Dingo,", UNDEF(0x0), INT(10), UNDEF(0x0), "aren't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40983), UNDEF(0x0), 'Dingo Brad... That would be the journalist who was', UNDEF(0x0), INT(10), UNDEF(0x0), 'pursuing Almata.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40984), UNDEF(0x0), 'Yeah... He did pretty good by me, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.904998779296875), UNDEF(0x0), FLOAT(1.3309998512268066), UNDEF(0x0), FLOAT(-28.51599884033203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5349998474121094), UNDEF(0x0), FLOAT(1.434000015258789), UNDEF(0x0), FLOAT(-29.557998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.986000061035156), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(-28.631996154785156), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[2#270w3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40985), UNDEF(0x0), 'The guy had a rep, even in the free cities. Always', UNDEF(0x0), INT(10), UNDEF(0x0), 'wanted to meet him over a drink, just once.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40986), UNDEF(0x0), "I've only ever heard the name... But either way, what", UNDEF(0x0), INT(10), UNDEF(0x0), 'you did is heinous at best.', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E[332[autoE2]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.985999584197998), UNDEF(0x0), FLOAT(1.7719998359680176), UNDEF(0x0), FLOAT(-37.21199035644531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.856998443603516), UNDEF(0x0), FLOAT(122.822998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.177000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.934999942779541), UNDEF(0x0), FLOAT(1.7729997634887695), UNDEF(0x0), FLOAT(-37.29100036621094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), '#L[6,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(286.35595703125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40987), UNDEF(0x0), '<C1>Yeaaah, that WAS a little outta pocket. Some lanes', UNDEF(0x0), INT(10), UNDEF(0x0), 'are just meant to be stayed in.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40988), UNDEF(0x0), '<C1>Like, no cap? NOT your best look, Simmie-lator.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.12999999523162842), UNDEF(0x0), FLOAT(1.3550000190734863), UNDEF(0x0), FLOAT(-35.37199401855469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.9029998779296875), UNDEF(0x0), FLOAT(-8.416999816894531), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8259997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(2.0759992599487305), UNDEF(0x0), FLOAT(1.9769997596740723), UNDEF(0x0), FLOAT(-36.93699645996094), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.0299999937415123), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40989), UNDEF(0x0), "Et tu, Ulrika? I'll have you know it did leave me with", UNDEF(0x0), INT(10), UNDEF(0x0), 'some small measure of guilt.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.040999993681907654), UNDEF(0x0), FLOAT(1.434999942779541), UNDEF(0x0), FLOAT(-36.27899169921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.45699691772461), UNDEF(0x0), FLOAT(-152.57696533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9559998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(-36.28399658203125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.256999969482422), UNDEF(0x0), FLOAT(-154.4169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2039999961853027), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40990), UNDEF(0x0), 'Nevertheless, you can hardly expect an agent of a', UNDEF(0x0), INT(10), UNDEF(0x0), 'criminal organization to be a paragon of ethicality.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1#330w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40991), UNDEF(0x0), 'See, you have your way of conduct, and we have ours:', UNDEF(0x0), INT(10), UNDEF(0x0), 'to wit, using any means necessary to accomplish', UNDEF(0x0), INT(10), UNDEF(0x0), 'our goals.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9529998302459717), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(-27.714996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.86299991607666), UNDEF(0x0), FLOAT(-67.21697998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.057999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9739999771118164), UNDEF(0x0), FLOAT(1.4179997444152832), UNDEF(0x0), FLOAT(-27.665000915527344), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40992), UNDEF(0x0), "You got it wrong, Imaginator. That ain't what", UNDEF(0x0), INT(10), UNDEF(0x0), "Arkride's so chapped about.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#40sK]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9849998950958252), UNDEF(0x0), FLOAT(1.440000057220459), UNDEF(0x0), FLOAT(-27.618995666503906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.176998138427734), UNDEF(0x0), FLOAT(-17.777000427246094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9509999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40993), UNDEF(0x0), "It's because you went outta your way to create that", UNDEF(0x0), INT(10), UNDEF(0x0), "imposter, even though you didn't NEED to.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02499999850988388), UNDEF(0x0), FLOAT(1.4429998397827148), UNDEF(0x0), FLOAT(-36.269989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.583000183105469), UNDEF(0x0), FLOAT(-152.0169677734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7669999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#30sJ]#M[#30s2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40994), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.8879995346069336), UNDEF(0x0), FLOAT(1.2669997215270996), UNDEF(0x0), FLOAT(-28.38800048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.462997436523438), UNDEF(0x0), FLOAT(-25.61699676513672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9549999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.1829986572265625), UNDEF(0x0), FLOAT(-36.17698669433594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40995), UNDEF(0x0), "That's why I said to cut it out with the false modesty.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E[3#450w2[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40996), UNDEF(0x0), "You're more powerful than a legendary dragon OR", UNDEF(0x0), INT(10), UNDEF(0x0), "that crimson beast. Not to mention you're a fair", UNDEF(0x0), INT(10), UNDEF(0x0), 'match for the Blazing Demon—the mightiest of all.', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(1.3959999084472656), UNDEF(0x0), FLOAT(-36.27099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.102998733520508), UNDEF(0x0), FLOAT(166.782958984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5079998970031738), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.102998733520508), UNDEF(0x0), FLOAT(166.782958984375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6970000267028809), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.399993896484375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.870999813079834), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.341995239257812), UNDEF(0x0), FLOAT(172.96099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_7#G[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40997), UNDEF(0x0), 'That...would be strength enough to stave off the', UNDEF(0x0), INT(10), UNDEF(0x0), 'entire slew of combatants gathered here.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3169999122619629), UNDEF(0x0), FLOAT(0.7839999198913574), UNDEF(0x0), FLOAT(-28.409996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.1829986572265625), UNDEF(0x0), FLOAT(-0.8569998741149902), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7009999752044678), UNDEF(0x0), FLOAT(0.9210000038146973), UNDEF(0x0), FLOAT(-28.412994384765625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.542999267578125), UNDEF(0x0), FLOAT(-3.13700008392334), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1#140w2[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40998), UNDEF(0x0), "Right on the nose. So quit wastin' those brain cells", UNDEF(0x0), INT(10), UNDEF(0x0), "dreamin' up flunkies and face us head-on.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYaruki', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8569998741149902), UNDEF(0x0), FLOAT(1.38100004196167), UNDEF(0x0), FLOAT(-28.375999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.502998352050781), UNDEF(0x0), FLOAT(-6.177000045776367), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7559998035430908), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40999), UNDEF(0x0), "Then, after beatin' your ass into next week and back,", UNDEF(0x0), INT(10), UNDEF(0x0), "we'll move on to the end of this damned castle.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3#80w2[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41000), UNDEF(0x0), 'I only wish Agnès and Renne could be here to see it.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8909997940063477), UNDEF(0x0), FLOAT(1.2430000305175781), UNDEF(0x0), FLOAT(-24.847000122070312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.176998138427734), UNDEF(0x0), FLOAT(36.06298828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.924999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8389999866485596), UNDEF(0x0), FLOAT(1.2430000305175781), UNDEF(0x0), FLOAT(-24.884994506835938), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.171999931335449), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.214996337890625), UNDEF(0x0), FLOAT(163.42596435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.839996337890625), UNDEF(0x0), FLOAT(191.3280029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.30999755859375), UNDEF(0x0), FLOAT(176.89398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-2.1009998321533203), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.557998657226562), UNDEF(0x0), FLOAT(169.18896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_6#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41001), UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41002), UNDEF(0x0), 'Well said, my disciple.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.2189998626708984), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(-26.2969970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.457000732421875), UNDEF(0x0), FLOAT(-41.61698913574219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.2189998626708984), UNDEF(0x0), FLOAT(1.425999641418457), UNDEF(0x0), FLOAT(-26.2969970703125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.97699737548828), UNDEF(0x0), FLOAT(-46.97698974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5479998588562012), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41003), UNDEF(0x0), 'Heh. Sounds like a plan to me. My fists and I are', UNDEF(0x0), INT(10), UNDEF(0x0), 'behind you all the way!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.219999313354492), UNDEF(0x0), FLOAT(1.1449999809265137), UNDEF(0x0), FLOAT(-25.867996215820312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.89699935913086), UNDEF(0x0), FLOAT(39.102996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3029999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.856998443603516), UNDEF(0x0), FLOAT(29.862998962402344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYarukiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41004), UNDEF(0x0), 'Every bit will make a difference against someone on', UNDEF(0x0), INT(10), UNDEF(0x0), 'par with the Conflagration!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.441999912261963), UNDEF(0x0), FLOAT(1.184000015258789), UNDEF(0x0), FLOAT(-22.427993774414062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.416999816894531), UNDEF(0x0), FLOAT(-76.21697998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8459997177124023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4449996948242188), UNDEF(0x0), FLOAT(1.1970000267028809), UNDEF(0x0), FLOAT(-22.44499969482422), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.3769989013671875), UNDEF(0x0), FLOAT(-79.4169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6319999694824219), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(152), UNDEF(0x0), '<#E[9#130w2[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41005), UNDEF(0x0), 'Aidios above... There go whatever qualms I had about', UNDEF(0x0), INT(10), UNDEF(0x0), 'putting in an appearance.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(151), UNDEF(0x0), '<#E_6#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41006), UNDEF(0x0), "No way we can back down after hearin' all that!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2059999704360962), UNDEF(0x0), FLOAT(1.2539997100830078), UNDEF(0x0), FLOAT(-26.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.66299819946289), UNDEF(0x0), FLOAT(2.6229991912841797), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3819999694824219), UNDEF(0x0), FLOAT(1.1989998817443848), UNDEF(0x0), FLOAT(-25.842994689941406), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.822998046875), UNDEF(0x0), FLOAT(9.102996826171875), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8550000190734863), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.599998474121094), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_6#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#L_0#G[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Left_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(501), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Right_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-36.31599426269531), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.870999813079834), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.341995239257812), UNDEF(0x0), FLOAT(172.47198486328125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4679999351501465), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.429000854492188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.13099998235702515), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.40899658203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7709999084472656), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.467994689941406), UNDEF(0x0), FLOAT(180.010986328125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.29600000381469727), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.483993530273438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.51200008392334), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.923995971679688), UNDEF(0x0), FLOAT(167.9119873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-3.171999931335449), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.214996337890625), UNDEF(0x0), FLOAT(163.42596435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.6979999542236328), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.479995727539062), UNDEF(0x0), FLOAT(186.76995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.8559999465942383), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.00299835205078), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-2.9029998779296875), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-28.37999725341797), UNDEF(0x0), FLOAT(158.05096435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(4.407999038696289), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.867996215820312), UNDEF(0x0), FLOAT(206.031982421875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.1529998779296875), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.582000732421875), UNDEF(0x0), FLOAT(196.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.4589996337890625), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-29.02599334716797), UNDEF(0x0), FLOAT(147.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.8139991760253906), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.256996154785156), UNDEF(0x0), FLOAT(155.99798583984375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-5.717998504638672), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.628997802734375), UNDEF(0x0), FLOAT(147.32196044921875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.0269999504089355), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.607994079589844), UNDEF(0x0), FLOAT(184.11297607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(3.053999900817871), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.722999572753906), UNDEF(0x0), FLOAT(197.96197509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-25.839996337890625), UNDEF(0x0), FLOAT(191.3280029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-4.947999954223633), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-26.104995727539062), UNDEF(0x0), FLOAT(154.73797607421875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.025999069213867), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.98699951171875), UNDEF(0x0), FLOAT(161.7969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.9389991760253906), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-24.90899658203125), UNDEF(0x0), FLOAT(201.9849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.30999755859375), UNDEF(0x0), FLOAT(176.89398193359375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-2.1009998321533203), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-22.557998657226562), UNDEF(0x0), FLOAT(169.18896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41017), UNDEF(0x0), 'Heh! Bring it, punks!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41018), UNDEF(0x0), "There's no obstacle my analysis can't crack!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.471999168395996), UNDEF(0x0), FLOAT(1.2100000381469727), UNDEF(0x0), FLOAT(-28.665000915527344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.4569997787475586), UNDEF(0x0), FLOAT(-94.177001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4659996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.9639997482299805), UNDEF(0x0), FLOAT(1.2659997940063477), UNDEF(0x0), FLOAT(-28.41199493408203), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.216999053955078), UNDEF(0x0), FLOAT(-88.69699096679688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1579999923706055), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(1.0269999504089355), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-27.607994079589844), UNDEF(0x0), FLOAT(184.94000244140625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L[110]#G[3]#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41019), UNDEF(0x0), "Shizuna! Let's join together on this!", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41020), UNDEF(0x0), 'Took the words right outta my mouth, Rean!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3549998998641968), UNDEF(0x0), FLOAT(1.2890000343322754), UNDEF(0x0), FLOAT(-28.28899383544922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.782999038696289), UNDEF(0x0), FLOAT(55.58299255371094), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.800999641418457), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.22499996423721313), UNDEF(0x0), FLOAT(1.3299999237060547), UNDEF(0x0), FLOAT(-28.08599853515625), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6630001068115234), UNDEF(0x0), FLOAT(60.38299560546875), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5939998626708984), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(-24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[#40s3]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41021), UNDEF(0x0), "(This here's the same mighty foe Rufina dealt with on", UNDEF(0x0), INT(10), UNDEF(0x0), 'top of the Bladelord for years. And now...)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E[#60s6]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv31000', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41266), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(10554), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(1.3629999160766602), UNDEF(0x0), FLOAT(-27.719993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0229997634887695), UNDEF(0x0), FLOAT(14.542999267578125), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.251999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0959997177124023), UNDEF(0x0), FLOAT(1.310999870300293), UNDEF(0x0), FLOAT(-27.89299774169922), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7829999923706055), UNDEF(0x0), FLOAT(11.182998657226562), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6659998893737793), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41022), UNDEF(0x0), 'The battle begins anew, Imaginator!', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(2.751999855041504), UNDEF(0x0), FLOAT(-36.332000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-26.696998596191406), UNDEF(0x0), FLOAT(179.14300537109375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2139997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.004999998956918716), UNDEF(0x0), FLOAT(2.667999267578125), UNDEF(0x0), FLOAT(-36.3699951171875), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.816993713378906), UNDEF(0x0), FLOAT(179.10296630859375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0190000534057617), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_08G_01_00

    CallFunction("EVENT_BEGIN", [INT(2061)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(0.7039999961853027), FLOAT(-24.93499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.5199995040893555), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.631999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("flag", [INT(32315)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    JumpWhenFalse("Loc_80", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_80")

    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/ev3chapter03c__62', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/ev3grim__040', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'battle/cr0306_20_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'event/ev3hl_08g_01_00_01', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    JumpWhenFalse("Loc_81", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])

    Label("Loc_81")

    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    JumpWhenFalse("Loc_82", isfalse(LoadVar("VAR_0")))
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])

    Label("Loc_82")

    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(176), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(62990), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(62990), or1(INT(8), INT(16))])
    CallFunction("MayaEventsb_08g_01_00", [INT(0), INT(1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.8599998950958252), FLOAT(-0.19999998807907104), FLOAT(-15.759998321533203), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.4099998474121094), FLOAT(-0.19999998807907104), FLOAT(-11.211997985839844), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.171999990940094), FLOAT(-0.19999998807907104), FLOAT(-12.826000213623047), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.7739999294281006), FLOAT(-0.19699996709823608), FLOAT(-8.864997863769531), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.23100000619888306), FLOAT(-0.19999998807907104), FLOAT(-9.932998657226562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.621999740600586), FLOAT(-0.07899999618530273), FLOAT(-9.536998748779297), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-3.0699996948242188), FLOAT(-0.1369999647140503), FLOAT(-11.812000274658203), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7630000114440918), FLOAT(-0.07999998331069946), FLOAT(-10.53799819946289), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.9099998474121094), FLOAT(-0.19999998807907104), FLOAT(-13.593997955322266), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.8389997482299805), FLOAT(-0.19999998807907104), FLOAT(-14.690998077392578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(4.400999069213867), FLOAT(-0.0429999977350235), FLOAT(-13.54800033569336), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.9499998092651367), FLOAT(0.0), FLOAT(-11.71999740600586), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.448999404907227), FLOAT(-0.19999998807907104), FLOAT(-15.71999740600586), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-3.800999641418457), FLOAT(-0.1979999542236328), FLOAT(-13.606998443603516), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-5.644998550415039), FLOAT(0.0), FLOAT(-14.32699966430664), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(1.000999927520752), FLOAT(-0.19999998807907104), FLOAT(-14.46099853515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.97499942779541), FLOAT(-0.19999998807907104), FLOAT(-14.847000122070312), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(2.133999824523926), FLOAT(-0.19999998807907104), FLOAT(-12.67300033569336), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-4.938999176025391), FLOAT(0.0), FLOAT(-12.557998657226562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.025999069213867), FLOAT(-0.0), FLOAT(-10.284000396728516), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.1919994354248047), FLOAT(0.0), FLOAT(-9.89999771118164), FLOAT(180.0)])
    JumpWhenFalse("Loc_83", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_set_pos", [INT(151), FLOAT(-0.7749998569488525), FLOAT(-0.19999998807907104), FLOAT(-7.654998779296875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-1.7549996376037598), FLOAT(-0.19999998807907104), FLOAT(-8.178997039794922), FLOAT(180.0)])

    Label("Loc_83")

    CallFunction("chr_set_pos", [INT(176), FLOAT(0.0), FLOAT(-0.19999998807907104), FLOAT(-36.31599426269531), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(2.072999954223633), FLOAT(-0.19999998807907104), FLOAT(-3.5929994583129883), FLOAT(0.0)])
    CallFunction("chr_reset_dynamic_bone", [INT(176), INT(10), INT(1)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("flag", [INT(32270)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("flag", [INT(32404)])
    JumpWhenFalse("Loc_84", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(23)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(20)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(63)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("CHR_ERASE", [INT(8)])
    CallFunction("CHR_ERASE", [INT(62)])
    CallFunction("CHR_ERASE", [INT(176)])
    CallFunction("CHR_ERASE", [INT(62990)])
    CallFunction("camera_distance", [FLOAT(6.756999969482422), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35890)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(510), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_85", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(0), '<#E_E#M[2]#B_0><K>', '(Hã...? O que é isso que estou captando...?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0><K>', '(O Genesis fez um rewind...?', INT(10), 'Não. Se eu tivesse que chutar...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_85")

    CallFunction("sound_play_se", [INT(41295), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3012), INT(511), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.5), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(23)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(20)])
    CallFunction("CHR_SHOW", [INT(22)])
    CallFunction("CHR_SHOW", [INT(21)])
    CallFunction("CHR_SHOW", [INT(63)])
    CallFunction("CHR_SHOW", [INT(169)])
    CallFunction("CHR_SHOW", [INT(8)])
    CallFunction("CHR_SHOW", [INT(62)])
    CallFunction("CHR_SHOW", [INT(176)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("wait", [INT(1)])

    Label("Loc_84")

    CallFunction("chr_set_pos", [INT(62990), FLOAT(2.072999954223633), FLOAT(-0.19999998807907104), FLOAT(-36.90599060058594), FLOAT(0.0)])
    CallFunction("chr_face", [INT(0), '#L_4#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(176), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.8599998950958252), FLOAT(-0.19999998807907104), FLOAT(-28.307998657226562), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-1.4099998474121094), FLOAT(-0.19999998807907104), FLOAT(-25.4949951171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(0.171999990940094), FLOAT(-0.19999998807907104), FLOAT(-26.332000732421875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.7739999294281006), FLOAT(-0.19999998807907104), FLOAT(-23.772994995117188), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-0.23100000619888306), FLOAT(-0.19999998807907104), FLOAT(-24.94300079345703), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-2.621999740600586), FLOAT(-0.19999998807907104), FLOAT(-24.64299774169922), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(-3.0699996948242188), FLOAT(-0.19999998807907104), FLOAT(-26.12999725341797), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(1.7630000114440918), FLOAT(-0.19999998807907104), FLOAT(-24.365997314453125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-1.9099998474121094), FLOAT(-0.19999998807907104), FLOAT(-27.063995361328125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(-2.8389997482299805), FLOAT(-0.19999998807907104), FLOAT(-28.492996215820312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(17), FLOAT(4.400999069213867), FLOAT(-0.19999998807907104), FLOAT(-26.857994079589844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(3.1919994354248047), FLOAT(-0.19999998807907104), FLOAT(-24.55699920654297), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(20), FLOAT(-4.448999404907227), FLOAT(-0.19999998807907104), FLOAT(-28.97699737548828), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-3.800999641418457), FLOAT(-0.19999998807907104), FLOAT(-27.279998779296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-5.644998550415039), FLOAT(-0.19999998807907104), FLOAT(-27.662994384765625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(1.000999927520752), FLOAT(-0.19999998807907104), FLOAT(-27.607994079589844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(2.97499942779541), FLOAT(-0.19999998807907104), FLOAT(-27.717994689941406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(2.133999824523926), FLOAT(-0.19999998807907104), FLOAT(-25.974998474121094), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(-4.938999176025391), FLOAT(-0.19999998807907104), FLOAT(-26.169998168945312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(-4.025999069213867), FLOAT(-0.19999998807907104), FLOAT(-24.98699951171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(3.9499998092651367), FLOAT(-0.19999998807907104), FLOAT(-24.969993591308594), FLOAT(1.0), INT(1), INT(67108864)])
    JumpWhenFalse("Loc_86", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(151), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(152), INT(176), INT(0)])
    CallFunction("chr_move_to", [INT(151), FLOAT(-0.7749998569488525), FLOAT(-0.19999998807907104), FLOAT(-23.290000915527344), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(152), FLOAT(-1.7549996376037598), FLOAT(-0.19999998807907104), FLOAT(-22.89299774169922), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(151), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(152), INT(0), FLOAT(0.19999998807907104)])

    Label("Loc_86")

    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(8), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(12), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(17), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(18), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(20), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(21), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(22), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(23), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(24), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(63), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(169), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(173), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(176), INT(0), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_139"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(0), LoadResult(0)])

    Label("Loc_139")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_140"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(2), LoadResult(0)])

    Label("Loc_140")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_141"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(3), LoadResult(0)])

    Label("Loc_141")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_142"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(4), LoadResult(0)])

    Label("Loc_142")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_143"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(5), LoadResult(0)])

    Label("Loc_143")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_144"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(6), LoadResult(0)])

    Label("Loc_144")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_145"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(8), LoadResult(0)])

    Label("Loc_145")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_146"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(10), LoadResult(0)])

    Label("Loc_146")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_147"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(11), LoadResult(0)])

    Label("Loc_147")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_148"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(12), LoadResult(0)])

    Label("Loc_148")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_149"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(17), LoadResult(0)])

    Label("Loc_149")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_150"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(18), LoadResult(0)])

    Label("Loc_150")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_151"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(20), LoadResult(0)])

    Label("Loc_151")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_152"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(21), LoadResult(0)])

    Label("Loc_152")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_153"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(22), LoadResult(0)])

    Label("Loc_153")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_154"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(23), LoadResult(0)])

    Label("Loc_154")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_155"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(24), LoadResult(0)])

    Label("Loc_155")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_156"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(62), LoadResult(0)])

    Label("Loc_156")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_157"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(63), LoadResult(0)])

    Label("Loc_157")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_158"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(169), LoadResult(0)])

    Label("Loc_158")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_159"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(173), LoadResult(0)])

    Label("Loc_159")

    JumpWhenFalse("Loc_87", isfalse(LoadVar("VAR_0")))
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_160"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(151), LoadResult(0)])

    Label("Loc_160")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_87"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(152), LoadResult(0)])

    Label("Loc_87")

    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.23499995470046997), FLOAT(1.2209997177124023), FLOAT(-36.35198974609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.4089999198913574), FLOAT(1.0329999923706055), FLOAT(-37.74598693847656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.1329999566078186), FLOAT(1.3249998092651367), FLOAT(-36.3699951171875), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("flag", [INT(32270)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("flag", [INT(32404)])
    JumpWhenFalse("Loc_88", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35890)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_89')

    Label("Loc_88")

    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35890)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_89")

    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.25999999046325684), FLOAT(1.430999755859375), FLOAT(-36.38600158691406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.7969970703125), FLOAT(125.53298950195312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.934999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3349999189376831), FLOAT(1.425999641418457), FLOAT(-36.282989501953125), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_stop_move", [INT(8), INT(0)])
    CallFunction("chr_stop_move", [INT(10), INT(0)])
    CallFunction("chr_stop_move", [INT(11), INT(0)])
    CallFunction("chr_stop_move", [INT(12), INT(0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(20), INT(0)])
    CallFunction("chr_stop_move", [INT(21), INT(0)])
    CallFunction("chr_stop_move", [INT(22), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(62), INT(0)])
    CallFunction("chr_stop_move", [INT(63), INT(0)])
    CallFunction("chr_stop_move", [INT(169), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.8599998950958252), FLOAT(-0.19999998807907104), FLOAT(-26.29999542236328), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.4099998474121094), FLOAT(-0.19999998807907104), FLOAT(-21.751998901367188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.171999990940094), FLOAT(-0.19999998807907104), FLOAT(-23.365997314453125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.7739999294281006), FLOAT(-0.19999998807907104), FLOAT(-19.404998779296875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.23100000619888306), FLOAT(-0.19999998807907104), FLOAT(-20.472999572753906), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.621999740600586), FLOAT(-0.19999998807907104), FLOAT(-20.076995849609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-3.0699996948242188), FLOAT(-0.19999998807907104), FLOAT(-22.35199737548828), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7630000114440918), FLOAT(-0.19999998807907104), FLOAT(-21.07799530029297), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.9099998474121094), FLOAT(-0.19999998807907104), FLOAT(-24.133995056152344), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.8389997482299805), FLOAT(-0.19999998807907104), FLOAT(-25.230995178222656), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(4.400999069213867), FLOAT(-0.19999998807907104), FLOAT(-24.087997436523438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.1919994354248047), FLOAT(-0.19999998807907104), FLOAT(-20.43999481201172), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.448999404907227), FLOAT(-0.19999998807907104), FLOAT(-26.259994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-3.800999641418457), FLOAT(-0.19999998807907104), FLOAT(-24.146995544433594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-5.644998550415039), FLOAT(-0.19999998807907104), FLOAT(-24.86699676513672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(1.000999927520752), FLOAT(-0.19999998807907104), FLOAT(-25.000999450683594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.97499942779541), FLOAT(-0.19999998807907104), FLOAT(-25.386993408203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(2.133999824523926), FLOAT(-0.19999998807907104), FLOAT(-23.212997436523438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-4.938999176025391), FLOAT(-0.19999998807907104), FLOAT(-23.097999572753906), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.025999069213867), FLOAT(-0.19999998807907104), FLOAT(-20.823997497558594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.9499998092651367), FLOAT(-0.19999998807907104), FLOAT(-22.259994506835938), FLOAT(180.0)])
    JumpWhenFalse("Loc_90", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_stop_move", [INT(151), INT(0)])
    CallFunction("chr_stop_move", [INT(152), INT(0)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-0.7749998569488525), FLOAT(-0.19999998807907104), FLOAT(-18.19499969482422), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-1.7549996376037598), FLOAT(-0.19999998807907104), FLOAT(-18.718994140625), FLOAT(180.0)])

    Label("Loc_90")

    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(176), '<#E_0#M_0#B_0>', INT(11), INT(40962), 'Olá, e meus parabéns.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(62990), '#L[3,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_0#B_0>', INT(11), INT(40963), '<C1>E aí, chat? Faz pouco tempo, hein! ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.8599998950958252), FLOAT(-0.19999998807907104), FLOAT(-28.307998657226562), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-1.4099998474121094), FLOAT(-0.19999998807907104), FLOAT(-25.4949951171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(0.171999990940094), FLOAT(-0.19999998807907104), FLOAT(-26.332000732421875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.7730000019073486), FLOAT(-0.19999998807907104), FLOAT(-24.48199462890625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-0.29600000381469727), FLOAT(-0.19999998807907104), FLOAT(-24.483993530273438), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-2.5669994354248047), FLOAT(-0.19999998807907104), FLOAT(-25.044998168945312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(-3.0769996643066406), FLOAT(-0.19999998807907104), FLOAT(-26.30500030517578), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(1.6979999542236328), FLOAT(-0.19999998807907104), FLOAT(-24.479995727539062), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-1.9099998474121094), FLOAT(-0.19999998807907104), FLOAT(-27.063995361328125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(-2.8389997482299805), FLOAT(-0.19999998807907104), FLOAT(-28.492996215820312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(17), FLOAT(4.400999069213867), FLOAT(-0.19999998807907104), FLOAT(-26.857994079589844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(3.1919994354248047), FLOAT(-0.19999998807907104), FLOAT(-25.55999755859375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(20), FLOAT(-4.448999404907227), FLOAT(-0.19999998807907104), FLOAT(-28.97699737548828), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-3.800999641418457), FLOAT(-0.19999998807907104), FLOAT(-27.279998779296875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-5.644998550415039), FLOAT(-0.19999998807907104), FLOAT(-27.662994384765625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(1.000999927520752), FLOAT(-0.19999998807907104), FLOAT(-27.607994079589844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(2.97499942779541), FLOAT(-0.19999998807907104), FLOAT(-27.717994689941406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(2.133999824523926), FLOAT(-0.19999998807907104), FLOAT(-25.974998474121094), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(-4.938999176025391), FLOAT(-0.19999998807907104), FLOAT(-26.169998168945312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(-4.025999069213867), FLOAT(-0.19999998807907104), FLOAT(-24.98699951171875), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(3.9499998092651367), FLOAT(-0.19999998807907104), FLOAT(-24.969993591308594), FLOAT(1.0), INT(1), INT(67108864)])
    JumpWhenFalse("Loc_91", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(151), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(152), INT(176), INT(0)])
    CallFunction("chr_move_to", [INT(151), FLOAT(-0.7749998569488525), FLOAT(-0.19999998807907104), FLOAT(-23.290000915527344), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(152), FLOAT(-1.7549996376037598), FLOAT(-0.19999998807907104), FLOAT(-22.89299774169922), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_set_move_easing", [INT(151), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(152), INT(0), FLOAT(0.19999998807907104)])

    Label("Loc_91")

    CallFunction("chr_set_move_easing", [INT(0), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(2), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(3), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(4), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(5), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(6), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(8), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(10), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(11), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(12), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(17), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(18), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(20), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(21), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(22), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(23), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(24), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(62), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(63), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(169), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_set_move_easing", [INT(173), INT(0), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_chr", [INT(176), INT(0), INT(0)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_161"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(0), LoadResult(0)])

    Label("Loc_161")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_162"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(2), LoadResult(0)])

    Label("Loc_162")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_163"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(3), LoadResult(0)])

    Label("Loc_163")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_164"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(4), LoadResult(0)])

    Label("Loc_164")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_165"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(5), LoadResult(0)])

    Label("Loc_165")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_166"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(6), LoadResult(0)])

    Label("Loc_166")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_167"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(8), LoadResult(0)])

    Label("Loc_167")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_168"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(10), LoadResult(0)])

    Label("Loc_168")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_169"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(11), LoadResult(0)])

    Label("Loc_169")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_170"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(12), LoadResult(0)])

    Label("Loc_170")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_171"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(17), LoadResult(0)])

    Label("Loc_171")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_172"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(18), LoadResult(0)])

    Label("Loc_172")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_173"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(20), LoadResult(0)])

    Label("Loc_173")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_174"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(21), LoadResult(0)])

    Label("Loc_174")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_175"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(22), LoadResult(0)])

    Label("Loc_175")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_176"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(23), LoadResult(0)])

    Label("Loc_176")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_177"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(24), LoadResult(0)])

    Label("Loc_177")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_178"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(62), LoadResult(0)])

    Label("Loc_178")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_179"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(63), LoadResult(0)])

    Label("Loc_179")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_180"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(169), LoadResult(0)])

    Label("Loc_180")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_181"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(173), LoadResult(0)])

    Label("Loc_181")

    JumpWhenFalse("Loc_92", isfalse(LoadVar("VAR_0")))
    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_182"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(151), LoadResult(0)])

    Label("Loc_182")

    AssignVar("VAR_1", CallerID())
    AssignVar("VAR_2", ReturnAddress("Loc_92"))
    AssignVar("VAR_3", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_4"), INT(152), LoadResult(0)])

    Label("Loc_92")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8469998836517334), FLOAT(1.376999855041504), FLOAT(-28.347999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.322998046875), FLOAT(8.012996673583984), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9639999866485596), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7919998168945312), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("chr_face", [INT(0), '#E[7]#M_2#B_0'])
    CallFunction("chr_wait_move", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M[2]#B_0>', INT(11), INT(40964), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#L[10]#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E[110]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(2), '<#L_0#G[2]#M[2]#B_0>', INT(11), INT(40965), '(Van...)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_8#M[2]#B_0>', INT(11), INT(40966), '(Droga... Ele já passou e muito de estar puto.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.375), FLOAT(0.8939998149871826), FLOAT(-36.108001708984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.5289993286132812), FLOAT(177.68096923828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.84499740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.2149999737739563), FLOAT(1.001999855041504), FLOAT(-36.09999084472656), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.964999198913574), FLOAT(176.77099609375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.63399887084961), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("SOUND_PLAY_BGM", [INT(5020), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("Cmd_text_06", [INT(176), '<#E[3]#M_0#B_0>', INT(11), INT(40967), 'Finalmente, vocês se aproximam do domínio final do Garten:', INT(10), 'o local, arrisco dizer, do que servirá substancialmente como', INT(10), 'o confronto clímax.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E_0#M_0#B_0>', INT(11), INT(40968), 'Embora pareça que o spriggan aqui está longe de', INT(10), 'estar feliz com isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#L_0#G[0]#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#L_0#G[0]#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#L_0#G[0]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#L_0#G[0]#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(0), FLOAT(0.5)])
    JumpWhenFalse("Loc_93", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_chr", [INT(151), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(152), INT(0), FLOAT(0.5)])

    Label("Loc_93")

    CallFunction("chr_face", [INT(62990), '#L[0,]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(62990), FLOAT(341.7559814453125), multiply(FLOAT(120.0), FLOAT(0.25)), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_2#B_0>', INT(11), INT(40969), '<C1>Pera, sério mesmo? Qual é a boa, OnlyVans?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8329999446868896), FLOAT(1.372999668121338), FLOAT(-28.43499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.13700008392334), FLOAT(-74.01699829101562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9289999008178711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8659999370574951), FLOAT(1.3739995956420898), FLOAT(-28.410995483398438), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.136999130249023), FLOAT(-66.97698974609375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9670000076293945), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#L[10#200w114]#G[44#200w1]#M_2#B_0>', INT(11), INT(40970), 'Chega desses apelidos estranhos. E não', INT(10), 'se faça de besta comigo, Imaginator.'])
    CallFunction("wait", [FLOAT(2.1999998092651367)])
    CallFunction("chr_look_chr", [INT(0), INT(176), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8329999446868896), FLOAT(1.370999813079834), FLOAT(-28.3489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.542999267578125), FLOAT(19.342994689941406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9459998607635498), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0229997634887695), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_look_dir", [INT(0), INT(-10), INT(0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[7#300w6[autoE6]]#M_2#B_0>', INT(11), INT(40971), 'Não peguei a história toda, mas... Você foi lá e', INT(10), 'recriou o Grendel Zolga, não foi?'])
    CallFunction("wait", [INT(3)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosiEnd'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(6), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(12), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("EMO_BIKHATE", [INT(10), INT(0), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(3), INT(0), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("EMO_BIKHATE", [INT(5), FLOAT(0.09999999403953552), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.27699995040893555), FLOAT(1.0329999923706055), FLOAT(-24.737998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.9829998016357422), FLOAT(62.342987060546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.064999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(2), '<#L_7#G[1]#M_2#B_0>', INT(11), INT(40972), 'E-Espera, isso aconteceu?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(40973), 'V-Você tá dizendo que ele clonou aquilo ou algo assim?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(4.178998947143555), FLOAT(1.1689996719360352), FLOAT(-26.33599853515625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.542999267578125), FLOAT(-3.13700008392334), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5819997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.281000137329102), FLOAT(1.1679997444152832), FLOAT(-26.33099365234375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("CHR_HEAD_YES", [INT(173), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(173), INT(176), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(173), '<#E[33333332[autoE2]]#M_2#B_0>', INT(11), INT(40974), 'Sim, algo desse tipo. Exceto que a cor era de', INT(10), 'pura noite, em vez disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(176), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(17), '<#E[3#230w2[autoE2]]#M_2#B_0>', INT(11), INT(40975), 'Copiou a maioria das habilidades do original... Embora', INT(10), 'tenha falhado em capturar sua aura avassaladora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.560999870300293), FLOAT(0.873999834060669), FLOAT(-36.12699890136719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.177000045776367), FLOAT(1.1929998397827148), FLOAT(-24.560997009277344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.007999997586011887), FLOAT(0.8539998531341553), FLOAT(-35.983001708984375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0>', INT(11), INT(40976), 'Mesmo assim, aquela coisa me deu um nojo absurdo.', INT(10), 'Provavelmente porque esse cara não teve nem um', INT(10), 'pingo de emoção ao fazer isso.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(176), INT(18), FLOAT(0.5)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(176), '#E[9]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(176), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvYareyare'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(176), '<#E[9]#M_0#B_0>', INT(11), INT(40977), 'Não tenho o que replicar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8320000171661377), FLOAT(1.1640000343322754), FLOAT(-25.65599822998047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.806999921798706), FLOAT(1.4659996032714844), FLOAT(-27.20800018310547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.9800000190734863), FLOAT(1.2269997596740723), FLOAT(-25.82799530029297), INT(20), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.7559998035430908), FLOAT(1.4759998321533203), FLOAT(-27.149993896484375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2'])
    Command("Cmd_text_06", [INT(3), '<#L_4#G[1]#M_2#B_0>', INT(11), INT(40978), 'Psh. Escuta só esse cara, falando na maior frieza.', INT(10), 'Só faz dele um babaca ainda maior.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0>', INT(11), INT(40979), 'Se o que dizem é verdade, então não podemos ignorar isso', INT(10), 'de forma alguma.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.40599989891052246), FLOAT(1.0169997215270996), FLOAT(-25.49799346923828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.342998504638672), FLOAT(40.02299499511719), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.241999626159668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.18699997663497925), FLOAT(1.053999900817871), FLOAT(-25.370994567871094), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.46299934387207), FLOAT(41.222991943359375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.241999626159668), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', INT(11), INT(40980), 'Concordo. O ato em si pisoteia nos corações daqueles', INT(10), 'que estiveram envolvidos naquele incidente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_6#M_2#B_0>', INT(11), INT(40981), 'E o Van tem todo o direito de estar furioso com isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.86299991607666), FLOAT(1.0869998931884766), FLOAT(-26.968994140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.280999183654785), FLOAT(1.247999668121338), FLOAT(-28.535995483398438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.979999542236328), FLOAT(1.121999740600586), FLOAT(-27.016998291015625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B_0>', INT(11), INT(40982), 'Você está... falando sobre o que aconteceu com o Dingo,', INT(10), 'não está?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_2#M_2#B_0>', INT(11), INT(40983), 'Dingo Brad... Seria aquele jornalista que estava', INT(10), 'investigando a Almata.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(63), INT(21), FLOAT(0.5)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(63), '<#E[3]#M_2#B_0>', INT(11), INT(40984), 'É... Ele foi bem gente boa comigo também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-4.904998779296875), FLOAT(1.3309998512268066), FLOAT(-28.51599884033203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.5349998474121094), FLOAT(1.434000015258789), FLOAT(-29.557998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.986000061035156), FLOAT(1.299999713897705), FLOAT(-28.631996154785156), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(22), '<#E[2#270w3]#M_2#B_0>', INT(11), INT(40985), 'O cara tinha fama, até nas cidades livres. Sempre', INT(10), 'quis tomar uma com ele, só uma vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E[3]#M_0#B_0>', INT(11), INT(40986), 'Só ouvi falar no nome... Mas de qualquer forma, o que', INT(10), 'você fez é hediondo, na melhor das hipóteses.'])
    CallFunction("wait", [INT(2)])
    CallFunction("chr_face", [INT(20), '#E[332[autoE2]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(20), INT(176), FLOAT(0.5999999046325684)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.985999584197998), FLOAT(1.7719998359680176), FLOAT(-37.21199035644531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.856998443603516), FLOAT(122.822998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.177000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.934999942779541), FLOAT(1.7729997634887695), FLOAT(-37.29100036621094), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62990), '#L[6,]#M_0#B_0'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvHuanEnd'])
    CallFunction("chr_look_chr", [INT(20), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(21), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(22), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(62), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(63), INT(176), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(169), INT(176), FLOAT(0.3999999761581421)])
    JumpWhenFalse("Loc_94", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_chr", [INT(151), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(152), INT(0), FLOAT(0.5)])

    Label("Loc_94")

    CallFunction("chr_turn_to", [INT(62990), FLOAT(286.35595703125), multiply(FLOAT(120.0), FLOAT(0.75)), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_2#B_0>', INT(11), INT(40987), '<C1>Ééé, isso FOI meio sem noção. Tem certos limites', INT(10), 'que não devem ser cruzados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_N#M_2#B_0>', INT(11), INT(40988), '<C1>Tipo, papo reto? NÃO pegou bem pra você, Simu-lator.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.12999999523162842), FLOAT(1.3550000190734863), FLOAT(-35.37199401855469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.9029998779296875), FLOAT(-8.416999816894531), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8259997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvRyoteSiriEnd'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvUdegumiEnd'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvTekosiEnd', FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2End'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    JumpWhenFalse("Loc_95", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_pos", [INT(151), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(152), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])

    Label("Loc_95")

    CallFunction("chr_face", [INT(176), '#E_8#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(176), FLOAT(2.0759992599487305), FLOAT(1.9769997596740723), FLOAT(-36.93699645996094), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    JumpWhenFalse("Loc_96", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_8#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(151), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])

    Label("Loc_96")

    CallFunction("EMO_MOYA_LOOP", [INT(176), FLOAT(0.04999999701976776), FLOAT(-0.0299999937415123), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(5), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(23), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(18), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_HIYAASE", [INT(62), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_stop_emotion", [INT(176)])
    Command("Cmd_text_06", [INT(176), '<#E_8#M_0#B_0>', INT(11), INT(40989), 'Até tu, Ulrika? Saiba que isso me deixou com', INT(10), 'uma pequena dose de culpa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(176), '#E[9]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(176), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.040999993681907654), FLOAT(1.434999942779541), FLOAT(-36.27899169921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.45699691772461), FLOAT(-152.57696533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9559998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.03899998962879181), FLOAT(1.419999599456787), FLOAT(-36.28399658203125), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.256999969482422), FLOAT(-154.4169921875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2039999961853027), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    JumpWhenFalse("Loc_97", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(151), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(152), INT(176), INT(0)])

    Label("Loc_97")

    CallFunction("chr_look_chr", [INT(0), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(176), INT(0)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(176), '<#E_8#M_0#B_0>', INT(11), INT(40990), 'No entanto, dificilmente se espera que um agente de uma', INT(10), 'organização criminosa seja um exemplo de ética.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[1#330w8[autoE8]]#M_0#B_0>', INT(11), INT(40991), 'Veja, vocês têm sua conduta, e nós temos a nossa:', INT(10), 'ou seja, usar todos os meios necessários para cumprir', INT(10), 'nossos objetivos.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.9529998302459717), FLOAT(1.4179997444152832), FLOAT(-27.714996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.86299991607666), FLOAT(-67.21697998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.057999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9739999771118164), FLOAT(1.4179997444152832), FLOAT(-27.665000915527344), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(23), '<#E[3]#M_2#B_0>', INT(11), INT(40992), 'Você entendeu errado, Imaginator. Não é com isso que', INT(10), 'o Arkride tá tão mordido.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[#40sK]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(176), INT(23), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(0.9849998950958252), FLOAT(1.440000057220459), FLOAT(-27.618995666503906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.176998138427734), FLOAT(-17.777000427246094), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9509999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(23), '<#E_K#M_2#B_0>', INT(11), INT(40993), 'É porque você se deu ao trabalho de criar aquele', INT(10), 'impostor, mesmo não PRECISANDO.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.02499999850988388), FLOAT(1.4429998397827148), FLOAT(-36.269989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.583000183105469), FLOAT(-152.0169677734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7669999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(176), '<#E[#30sJ]#M[#30s2]#B_0>', INT(11), INT(40994), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.8879995346069336), FLOAT(1.2669997215270996), FLOAT(-28.38800048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.462997436523438), FLOAT(-25.61699676513672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9549999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.1829986572265625), FLOAT(-36.17698669433594), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvUdegumiF', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(12), '<#E_8#M_0#B_0>', INT(11), INT(40995), 'É por isso que eu disse pra cortar essa falsa modéstia.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(176), INT(12), FLOAT(0.5)])
    CallFunction("chr_face", [INT(12), '#E[3]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(12), INT(-13), INT(0), FLOAT(1.0999999046325684)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    Command("Cmd_text_06", [INT(12), '<#E[3#450w2[autoE2]]#M_0#B_0>', INT(11), INT(40996), 'Você é mais poderoso que um dragão lendário OU', INT(10), 'aquela fera carmesim. Sem falar que você bate de', INT(10), 'frente com o Demônio Flamejante—o mais forte de todos.'])
    CallFunction("wait", [FLOAT(4.299999237060547)])
    CallFunction("chr_look_dir", [INT(12), INT(0), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.007999997586011887), FLOAT(1.3959999084472656), FLOAT(-36.27099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.102998733520508), FLOAT(166.782958984375), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5079998970031738), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.102998733520508), FLOAT(166.782958984375), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6970000267028809), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.399993896484375), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.870999813079834), FLOAT(-0.19999998807907104), FLOAT(-28.341995239257812), FLOAT(172.96099853515625)])
    CallFunction("chr_face", [INT(2), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#L_7#G[1]#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0>', INT(11), INT(40997), 'Isso... seria força suficiente para repelir todo o', INT(10), 'bando de combatentes reunidos aqui.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.3169999122619629), FLOAT(0.7839999198913574), FLOAT(-28.409996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.1829986572265625), FLOAT(-0.8569998741149902), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.75), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7009999752044678), FLOAT(0.9210000038146973), FLOAT(-28.412994384765625), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.542999267578125), FLOAT(-3.13700008392334), FLOAT(-0.0), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(0), '<#E[1#140w2[autoE2]]#M_2#B_0>', INT(11), INT(40998), 'Na mosca. Então para de gastar neurônio', INT(10), 'imaginando capangas e nos enfrente cara a cara.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvYaruki'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-0.8569998741149902), FLOAT(1.38100004196167), FLOAT(-28.375999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.502998352050781), FLOAT(-6.177000045776367), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8499999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7559998035430908), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', INT(11), INT(40999), 'Aí, depois de te dar uma surra daquelas,', INT(10), 'vamos seguir pro final desse castelo maldito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3#80w2[autoE2]]#M_0#B_0>', INT(11), INT(41000), 'Só queria que a Agnès e a Renne pudessem estar aqui pra ver.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.8909997940063477), FLOAT(1.2430000305175781), FLOAT(-24.847000122070312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.176998138427734), FLOAT(36.06298828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.924999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.8389999866485596), FLOAT(1.2430000305175781), FLOAT(-24.884994506835938), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-3.171999931335449), FLOAT(-0.19999998807907104), FLOAT(-26.214996337890625), FLOAT(163.42596435546875)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(2.1569995880126953), FLOAT(-0.19999998807907104), FLOAT(-25.839996337890625), FLOAT(191.3280029296875)])
    JumpWhenFalse("Loc_98", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_set_pos", [INT(151), FLOAT(-0.8209998607635498), FLOAT(-0.19999998807907104), FLOAT(-22.30999755859375), FLOAT(176.89398193359375)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-2.1009998321533203), FLOAT(-0.19999998807907104), FLOAT(-22.557998657226562), FLOAT(169.18896484375)])

    Label("Loc_98")

    CallFunction("chr_face", [INT(3), '#E_6#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(41001), 'Van...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_0#B_0>', INT(11), INT(41002), 'Bem dito, meu discípulo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.2189998626708984), FLOAT(1.425999641418457), FLOAT(-26.2969970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.457000732421875), FLOAT(-41.61698913574219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.2189998626708984), FLOAT(1.425999641418457), FLOAT(-26.2969970703125), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.97699737548828), FLOAT(-46.97698974609375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5479998588562012), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(8), '<#E_2#M_0#B_0>', INT(11), INT(41003), 'Heh. Parece um bom plano pra mim. Eu e meus punhos estamos', INT(10), 'com você nessa até o fim!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.219999313354492), FLOAT(1.1449999809265137), FLOAT(-25.867996215820312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.89699935913086), FLOAT(39.102996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3029999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.856998443603516), FLOAT(29.862998962402344), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvYarukiEnd'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvUdegumiFEnd'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(62), '<#E_6#M_2#B_0>', INT(11), INT(41004), 'Cada ajuda fará diferença contra alguém do', INT(10), 'nível da Conflagração!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    JumpWhenFalse("Loc_99", isfalse(LoadVar("VAR_0")))
    CallFunction("camera_lookat", [FLOAT(-1.441999912261963), FLOAT(1.184000015258789), FLOAT(-22.427993774414062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.416999816894531), FLOAT(-76.21697998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8459997177124023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.4449996948242188), FLOAT(1.1970000267028809), FLOAT(-22.44499969482422), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.3769989013671875), FLOAT(-79.4169921875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6319999694824219), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(152), '<#E[9#130w2[autoE2]]#M_0#B_0>', INT(11), INT(41005), 'Aidios do céu... Lá se vão as dúvidas que eu tinha sobre', INT(10), 'dar as caras por aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(151), '<#E_6#M_A#B_0>', INT(11), INT(41006), 'Sem chance da gente recuar depois de ouvir tudo isso!'])
    CallFunction("wait_prompt", [])

    Label("Loc_99")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(20)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(63)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("CHR_ERASE", [INT(8)])
    CallFunction("CHR_ERASE", [INT(62)])
    JumpWhenFalse("Loc_100", isfalse(LoadVar("VAR_0")))
    CallFunction("CHR_ERASE", [INT(151)])
    CallFunction("CHR_ERASE", [INT(152)])

    Label("Loc_100")

    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(23), INT(0)])
    CallFunction("chr_look_reset", [INT(176), INT(0)])
    CallFunction("chr_face", [INT(2), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("MayaEventsb_08g_01_00", [INT(0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.2059999704360962), FLOAT(1.2539997100830078), FLOAT(-26.363998413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.66299819946289), FLOAT(2.6229991912841797), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.3819999694824219), FLOAT(1.1989998817443848), FLOAT(-25.842994689941406), INT(15), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.822998046875), FLOAT(9.102996826171875), FLOAT(-3.0), INT(15), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8550000190734863), INT(15), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.599998474121094), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(20)])
    CallFunction("CHR_SHOW", [INT(22)])
    CallFunction("CHR_SHOW", [INT(21)])
    CallFunction("CHR_SHOW", [INT(63)])
    CallFunction("CHR_SHOW", [INT(169)])
    CallFunction("CHR_SHOW", [INT(8)])
    CallFunction("CHR_SHOW", [INT(62)])
    JumpWhenFalse("Loc_101", isfalse(LoadVar("VAR_0")))
    CallFunction("CHR_SHOW", [INT(151)])
    CallFunction("CHR_SHOW", [INT(152)])

    Label("Loc_101")

    CallFunction("chr_face", [INT(0), '#E_6#M_0#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(176), '#L_0#G[3]#M_0#B_0'])
    CallFunction("effect_play", [INT(65535), INT(3013), INT(500), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(500), INT(176), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(10), INT(10), INT(0), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), 'Left_eye', INT(256)])
    CallFunction("effect_play", [INT(65535), INT(3013), INT(501), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(501), INT(176), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(10), INT(-10), INT(0), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), 'Right_eye', INT(256)])
    CallFunction("effect_set_hsv", [INT(65535), INT(500), FLOAT(0.47699999809265137), FLOAT(0.875999927520752), FLOAT(0.995999813079834), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(501), FLOAT(0.47699999809265137), FLOAT(0.875999927520752), FLOAT(0.995999813079834), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), FLOAT(0.44999992847442627), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), FLOAT(0.44999992847442627), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3014), INT(502), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(502), INT(176), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_set_pos", [INT(176), FLOAT(-0.0), FLOAT(1.0999999046325684), FLOAT(-36.31599426269531), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.870999813079834), FLOAT(-0.19999998807907104), FLOAT(-28.341995239257812), FLOAT(172.47198486328125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.4679999351501465), FLOAT(-0.19999998807907104), FLOAT(-25.429000854492188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.13099998235702515), FLOAT(-0.19999998807907104), FLOAT(-26.40899658203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.7709999084472656), FLOAT(-0.19999998807907104), FLOAT(-24.467994689941406), FLOAT(180.010986328125)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.29600000381469727), FLOAT(-0.19999998807907104), FLOAT(-24.483993530273438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.51200008392334), FLOAT(-0.19999998807907104), FLOAT(-24.923995971679688), FLOAT(167.9119873046875)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-3.171999931335449), FLOAT(-0.19999998807907104), FLOAT(-26.214996337890625), FLOAT(163.42596435546875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.6979999542236328), FLOAT(-0.19999998807907104), FLOAT(-24.479995727539062), FLOAT(186.76995849609375)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.8559999465942383), FLOAT(-0.19999998807907104), FLOAT(-27.00299835205078), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-2.9029998779296875), FLOAT(-0.19999998807907104), FLOAT(-28.37999725341797), FLOAT(158.05096435546875)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(4.407999038696289), FLOAT(-0.19999998807907104), FLOAT(-26.867996215820312), FLOAT(206.031982421875)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.1529998779296875), FLOAT(-0.19999998807907104), FLOAT(-25.582000732421875), FLOAT(196.156005859375)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.4589996337890625), FLOAT(-0.19999998807907104), FLOAT(-29.02599334716797), FLOAT(147.3919677734375)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-3.8139991760253906), FLOAT(-0.19999998807907104), FLOAT(-27.256996154785156), FLOAT(155.99798583984375)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-5.717998504638672), FLOAT(-0.19999998807907104), FLOAT(-27.628997802734375), FLOAT(147.32196044921875)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(1.0269999504089355), FLOAT(-0.19999998807907104), FLOAT(-27.607994079589844), FLOAT(184.11297607421875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(3.053999900817871), FLOAT(-0.19999998807907104), FLOAT(-27.722999572753906), FLOAT(197.96197509765625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(2.1569995880126953), FLOAT(-0.19999998807907104), FLOAT(-25.839996337890625), FLOAT(191.3280029296875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-4.947999954223633), FLOAT(-0.19999998807907104), FLOAT(-26.104995727539062), FLOAT(154.73797607421875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.025999069213867), FLOAT(-0.19999998807907104), FLOAT(-24.98699951171875), FLOAT(161.7969970703125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.9389991760253906), FLOAT(-0.19999998807907104), FLOAT(-24.90899658203125), FLOAT(201.9849853515625)])
    JumpWhenFalse("Loc_102", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_set_pos", [INT(151), FLOAT(-0.8209998607635498), FLOAT(-0.19999998807907104), FLOAT(-22.30999755859375), FLOAT(176.89398193359375)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-2.1009998321533203), FLOAT(-0.19999998807907104), FLOAT(-22.557998657226562), FLOAT(169.18896484375)])

    Label("Loc_102")

    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), INT(1)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvBtlWait'])
    CallFunction("chr_look_chr", [INT(0), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(176), INT(0)])
    CallFunction("chr_look_dir", [INT(176), INT(-10), INT(0), INT(0)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(3), '<#L_0#G[3]#M_0#B_0>', INT(11), INT(41017), 'Heh! Caiam dentro, pivetes!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_6#M_2#B_0>', INT(11), INT(41018), 'Não tem obstáculo que minha análise não possa quebrar!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.471999168395996), FLOAT(1.2100000381469727), FLOAT(-28.665000915527344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.4569997787475586), FLOAT(-94.177001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4659996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.9639997482299805), FLOAT(1.2659997940063477), FLOAT(-28.41199493408203), INT(4), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.216999053955078), FLOAT(-88.69699096679688), FLOAT(-0.0), INT(12), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1579999923706055), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(1.0269999504089355), FLOAT(-0.19999998807907104), FLOAT(-27.607994079589844), FLOAT(184.94000244140625)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(20), '<#L[110]#G[3]#M_0#B[7]>', INT(11), INT(41019), 'Shizuna! Vamos nos unir nessa!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_2#M_0#B_0>', INT(11), INT(41020), 'Tirou as palavras da minha boca, Rean!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.3549998998641968), FLOAT(1.2890000343322754), FLOAT(-28.28899383544922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.782999038696289), FLOAT(55.58299255371094), FLOAT(-7.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.800999641418457), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.22499996423721313), FLOAT(1.3299999237060547), FLOAT(-28.08599853515625), INT(9), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.6630001068115234), FLOAT(60.38299560546875), FLOAT(-4.0), INT(9), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5939998626708984), INT(9), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_chr", [INT(23), '', INT(0), INT(0), INT(0), INT(1), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(23), INT(-24), INT(0), FLOAT(1.1999998092651367)])
    Command("Cmd_text_06", [INT(23), '<#E[#40s3]#M[2]#B_0>', INT(11), INT(41021), '(Esse aqui é o mesmo inimigo poderoso com quem a Rufina lidou', INT(10), 'além do Lorde das Lâminas por anos. E agora...)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(23), '#E[#60s6]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(23), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_set_look_ik_influence", [INT(23), FLOAT(0.19999998807907104), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEv31000'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41266), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(10554), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.8999998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0289998054504395), FLOAT(1.3629999160766602), FLOAT(-27.719993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0229997634887695), FLOAT(14.542999267578125), FLOAT(-4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.251999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.0959997177124023), FLOAT(1.310999870300293), FLOAT(-27.89299774169922), INT(1), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.7829999923706055), FLOAT(11.182998657226562), FLOAT(-14.0), INT(1), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6659998893737793), INT(1), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(1), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(23), '<#L_7#G[3]#M_6#B_0>', INT(11), INT(41022), 'A batalha começa de novo, Imaginator!'])
    CallFunction("wait", [FLOAT(1.8999996185302734)])
    CallFunction("camera_lookat", [FLOAT(-0.0009999996982514858), FLOAT(2.751999855041504), FLOAT(-36.332000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-26.696998596191406), FLOAT(179.14300537109375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2139997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.004999998956918716), FLOAT(2.667999267578125), FLOAT(-36.3699951171875), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.816993713378906), FLOAT(179.10296630859375), FLOAT(3.0), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0190000534057617), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x312cb
    set_current_function("SB_08G_01_00_END")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_SB_08G_01_00', UNDEF(0x0), 'btl_SB_08G_01_00', UNDEF(0x0)],
    )

#Instructions SB_08G_01_00_END

    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), INT(1)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_SB_08G_01_00', 'btl_SB_08G_01_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3131c
    set_current_function("SB_08G_01_01")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(2062), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.35799992084503174), UNDEF(0x0), FLOAT(0.5249998569488525), UNDEF(0x0), FLOAT(-38.20899963378906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5230000019073486), UNDEF(0x0), FLOAT(1.8339996337890625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.038997650146484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32315), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/evcetc_044', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(5004), UNDEF(0x0), 'battle/atk_chr0126_4', UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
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
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E[7]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#E[0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8799998760223389), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-35.98899841308594), UNDEF(0x0), FLOAT(170.031005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.447999954223633), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-32.4219970703125), UNDEF(0x0), FLOAT(169.0789794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.8299999237060547), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-34.44898986816406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.1850000023841858), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-31.685997009277344), UNDEF(0x0), FLOAT(179.59295654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.9709999561309814), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-33.42999267578125), UNDEF(0x0), FLOAT(165.66900634765625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.675999641418457), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-34.44898986816406), UNDEF(0x0), FLOAT(168.02197265625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(3.4809999465942383), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-32.511993408203125), UNDEF(0x0), FLOAT(201.86700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.7009997367858887), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-32.27899169921875), UNDEF(0x0), FLOAT(189.43096923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.078000068664551), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-35.15599060058594), UNDEF(0x0), FLOAT(193.4739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(5.052000045776367), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-36.72200012207031), UNDEF(0x0), FLOAT(218.56597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-5.48699951171875), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-36.36799621582031), UNDEF(0x0), FLOAT(155.39898681640625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-5.180999755859375), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-34.2919921875), UNDEF(0x0), FLOAT(157.2659912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(3.371999740600586), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-35.718994140625), UNDEF(0x0), FLOAT(201.4239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(7.284999847412109), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-34.0260009765625), UNDEF(0x0), FLOAT(211.94500732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(5.031999588012695), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-33.670989990234375), UNDEF(0x0), FLOAT(206.1829833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-3.180999755859375), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-36.45599365234375), UNDEF(0x0), FLOAT(161.69598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-4.298999786376953), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-35.696990966796875), UNDEF(0x0), FLOAT(161.4429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-7.447999954223633), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-34.86299133300781), UNDEF(0x0), FLOAT(149.80096435546875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(7.68699836730957), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-35.739990234375), UNDEF(0x0), FLOAT(214.89794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(6.732999801635742), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-31.573997497558594), UNDEF(0x0), FLOAT(199.25), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-6.657999038696289), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-33.44099426269531), UNDEF(0x0), FLOAT(153.949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-4.055999755859375), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-30.826995849609375), UNDEF(0x0), FLOAT(165.58697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-4.923999786376953), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-31.95599365234375), UNDEF(0x0), FLOAT(159.81500244140625), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-45.07899475097656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(3.8509998321533203), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-46.10099792480469), UNDEF(0x0), FLOAT(343.0279541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5799999237060547), UNDEF(0x0), FLOAT(1.4509997367858887), UNDEF(0x0), FLOAT(-43.58299255371094), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.09000000357627869), UNDEF(0x0), FLOAT(0.3219999074935913), UNDEF(0x0), FLOAT(-38.468994140625), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.562999963760376), UNDEF(0x0), FLOAT(3.0739994049072266), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.273998260498047), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35890), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.63700008392334), UNDEF(0x0), FLOAT(1.5429997444152832), UNDEF(0x0), FLOAT(-46.826995849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.842998504638672), UNDEF(0x0), FLOAT(118.43399047851562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.295999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.005998611450195), UNDEF(0x0), FLOAT(1.7089996337890625), UNDEF(0x0), FLOAT(-46.753997802734375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.362998962402344), UNDEF(0x0), FLOAT(116.99398803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.515998840332031), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41023), UNDEF(0x0), '<W500>Heh heh... Haha...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41024), UNDEF(0x0), '<C1>Sheeeesh...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.194999694824219), UNDEF(0x0), FLOAT(0.7630000114440918), UNDEF(0x0), FLOAT(-35.623992919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.196998596191406), UNDEF(0x0), FLOAT(-9.885997772216797), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.246999740600586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.289999008178711), UNDEF(0x0), FLOAT(0.7679998874664307), UNDEF(0x0), FLOAT(-35.63999938964844), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41025), UNDEF(0x0), "*pant* *pant* That was brutal... We should've just let", UNDEF(0x0), INT(10), UNDEF(0x0), 'him go easy on us...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41026), UNDEF(0x0), 'People talk up that Blazing Demon guy...', UNDEF(0x0), INT(10), UNDEF(0x0), 'But could he be even stronger...?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.964999198913574), UNDEF(0x0), FLOAT(1.1029996871948242), UNDEF(0x0), FLOAT(-32.64599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.476999282836914), UNDEF(0x0), FLOAT(0.9829998016357422), UNDEF(0x0), FLOAT(-35.03999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.788999557495117), UNDEF(0x0), FLOAT(1.1739997863769531), UNDEF(0x0), FLOAT(-32.7659912109375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41027), UNDEF(0x0), "Yeah... Might even be on the same level as McBurn's", UNDEF(0x0), INT(10), UNDEF(0x0), 'true form...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41028), UNDEF(0x0), 'Not a fan of his sick sense of humor, either, what', UNDEF(0x0), INT(10), UNDEF(0x0), 'with those magic golden swords he summoned...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0149993896484375), UNDEF(0x0), FLOAT(1.065000057220459), UNDEF(0x0), FLOAT(-36.375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.804998397827148), UNDEF(0x0), FLOAT(69.33499145507812), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.107999801635742), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9730000495910645), UNDEF(0x0), FLOAT(1.0939998626708984), UNDEF(0x0), FLOAT(-36.483001708984375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2849998474121094), UNDEF(0x0), FLOAT(70.29498291015625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41029), UNDEF(0x0), "They were dead ringers for the Bladelord's", UNDEF(0x0), INT(10), UNDEF(0x0), 'Kernviter... Renne mighta blown her top if she', UNDEF(0x0), INT(10), UNDEF(0x0), 'were here.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41030), UNDEF(0x0), "Hah... Then I guess it's a small blessing she ain't.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7019996643066406), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(-32.7919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.645000457763672), UNDEF(0x0), FLOAT(-38.22499084472656), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0149993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.175999641418457), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.599998474121094), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41031), UNDEF(0x0), 'In any event, the outcome has been decided.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41032), UNDEF(0x0), 'The breath of our flames blew out your illusions', UNDEF(0x0), INT(10), UNDEF(0x0), 'AND power words!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09000000357627869), UNDEF(0x0), FLOAT(0.6269998550415039), UNDEF(0x0), FLOAT(-45.01300048828125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.354999542236328), UNDEF(0x0), FLOAT(-8.46500015258789), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.032999038696289), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.717998504638672), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_0#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41033), UNDEF(0x0), 'Yes—victory in this bout goes to us!', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(151), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41034), UNDEF(0x0), 'Now, make like a good little Imaginator and give up', UNDEF(0x0), INT(10), UNDEF(0x0), 'already!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.015999995172023773), UNDEF(0x0), FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(-45.03498840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.43499755859375), UNDEF(0x0), FLOAT(162.2149658203125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4279999732971191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.43499755859375), UNDEF(0x0), FLOAT(162.2149658203125), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2129998207092285), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.599998474121094), UNDEF(0x0), INT(7), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41035), UNDEF(0x0), '<W700>Heh heh heh... Hahahahaha...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(1.4239997863769531), UNDEF(0x0), FLOAT(-45.06599426269531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.44499969482422), UNDEF(0x0), FLOAT(174.81500244140625), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8880000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(-45.055999755859375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.44499969482422), UNDEF(0x0), FLOAT(176.4549560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.179999351501465), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#L[3]#G[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41036), UNDEF(0x0), '<S5>Hahahahahahahahahahahaha!!!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3119999170303345), UNDEF(0x0), FLOAT(1.2059998512268066), UNDEF(0x0), FLOAT(-35.519989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.924999237060547), UNDEF(0x0), FLOAT(32.57499694824219), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0809993743896484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(283.7989501953125), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.689999580383301), UNDEF(0x0), FLOAT(1.5489997863769531), UNDEF(0x0), FLOAT(-46.042999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.554999351501465), UNDEF(0x0), FLOAT(115.135986328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.267999649047852), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[9]#M[2+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#E[9,]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0318', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv86040', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5032), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(1.436999797821045), UNDEF(0x0), FLOAT(-45.076995849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.26099967956543), UNDEF(0x0), FLOAT(151.51300048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.028999999165534973), UNDEF(0x0), FLOAT(1.435999870300293), UNDEF(0x0), FLOAT(-45.10499572753906), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.420999526977539), UNDEF(0x0), FLOAT(147.99298095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41037), UNDEF(0x0), 'Ahem... Pardon me. This is simply a tad different', UNDEF(0x0), INT(10), UNDEF(0x0), 'than I had envisioned.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41038), UNDEF(0x0), 'To be perfectly honest, I underestimated you. No', UNDEF(0x0), INT(10), UNDEF(0x0), 'matter their degree of enlightenment, a human is', UNDEF(0x0), INT(10), UNDEF(0x0), 'still just that.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41039), UNDEF(0x0), 'But, nevertheless, all of you, esteemed spriggan and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Divine Blades included, are most assuredly qualified', UNDEF(0x0), INT(10), UNDEF(0x0), 'to proceed.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41040), UNDEF(0x0), 'What?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv86042', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.009999997913837433), UNDEF(0x0), FLOAT(1.2109999656677246), UNDEF(0x0), FLOAT(-44.95599365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.395000457763672), UNDEF(0x0), FLOAT(-163.86395263671875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.065999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.016999997198581696), UNDEF(0x0), FLOAT(1.122999668121338), UNDEF(0x0), FLOAT(-44.97099304199219), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.660999298095703), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#E[0,]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5920000076293945), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(-46.47499084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.795000076293945), UNDEF(0x0), FLOAT(119.7760009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.7220001220703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6999998092651367), UNDEF(0x0), FLOAT(1.3279995918273926), UNDEF(0x0), FLOAT(-46.287994384765625), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(505), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.9639997482299805), UNDEF(0x0), FLOAT(1.2539997100830078), UNDEF(0x0), FLOAT(-35.451995849609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.364999771118164), UNDEF(0x0), FLOAT(71.29498291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.424999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0318', UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(336.7479248046875), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41041), UNDEF(0x0), 'Pfft... Just gonna say your piece and turn tail?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41042), UNDEF(0x0), 'A reward of some sort would be the baseline level of', UNDEF(0x0), INT(10), UNDEF(0x0), 'courtesy, I should think.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.05399999022483826), UNDEF(0x0), FLOAT(1.4239997863769531), UNDEF(0x0), FLOAT(-45.05400085449219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.914997100830078), UNDEF(0x0), FLOAT(137.7349853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.251999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41043), UNDEF(0x0), 'Why, that goes without saying.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv47065', UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41422), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06099998950958252), UNDEF(0x0), FLOAT(0.9149999618530273), UNDEF(0x0), FLOAT(-45.00498962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.46999990940093994), UNDEF(0x0), FLOAT(0.9269998073577881), UNDEF(0x0), FLOAT(-44.0369873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.18299996852874756), UNDEF(0x0), FLOAT(0.7909998893737793), UNDEF(0x0), FLOAT(-45.04899597167969), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41137), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.4259999990463257), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(-36.141998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.247999668121338), UNDEF(0x0), FLOAT(0.9189999103546143), UNDEF(0x0), FLOAT(-38.097991943359375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7539999485015869), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(-36.03399658203125), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv47070', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-45.07899475097656), UNDEF(0x0), FLOAT(354.06201171875), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41019), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[332[autoE2]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7909998893737793), UNDEF(0x0), FLOAT(1.0269999504089355), UNDEF(0x0), FLOAT(-36.44599914550781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(36.572998046875), UNDEF(0x0), FLOAT(145.3349609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-5.948999404907227), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), FLOAT(-33.24598693847656), UNDEF(0x0), FLOAT(153.949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40452), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(16), UNDEF(0x0), '<C1>Obtained <C2>Grim Key<C1>.', UNDEF(0x0)],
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
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41044), UNDEF(0x0), "Hell's this?", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.190999984741211), UNDEF(0x0), FLOAT(1.113999843597412), UNDEF(0x0), FLOAT(-34.31999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.73299789428711), UNDEF(0x0), FLOAT(-60.94499206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.876999855041504), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41045), UNDEF(0x0), 'Some sort of data component?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E_E#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41046), UNDEF(0x0), 'My goodness! Its internal data volume is enormous!', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.08199998736381531), UNDEF(0x0), FLOAT(1.4389996528625488), UNDEF(0x0), FLOAT(-45.0260009765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.612998962402344), UNDEF(0x0), FLOAT(-138.7449951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.00600004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.03299999237060547), UNDEF(0x0), FLOAT(1.4389996528625488), UNDEF(0x0), FLOAT(-45.069000244140625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41047), UNDEF(0x0), 'Even should you forge ahead into the Ninth Domain,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you will find that its innermost depths have already', UNDEF(0x0), INT(10), UNDEF(0x0), 'been sealed off.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41048), UNDEF(0x0), 'For Professor Novartis, you see, has sequestered', UNDEF(0x0), INT(10), UNDEF(0x0), 'himself within to conduct his final analyses on the', UNDEF(0x0), INT(10), UNDEF(0x0), "abyss' contents.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20399999618530273), UNDEF(0x0), FLOAT(1.245999813079834), UNDEF(0x0), FLOAT(-42.220001220703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.132999420166016), UNDEF(0x0), FLOAT(-8.744998931884766), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.828000068664551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.11100000143051147), UNDEF(0x0), FLOAT(1.24399995803833), UNDEF(0x0), FLOAT(-42.20599365234375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(176), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41049), UNDEF(0x0), 'That key, however, can be used to open the', UNDEF(0x0), INT(10), UNDEF(0x0), "'forbidden door.' Though doing so will like", UNDEF(0x0), INT(10), UNDEF(0x0), 'as not require the aid of the foundation.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41050), UNDEF(0x0), 'Should you wish to discard it instead, that, too, is', UNDEF(0x0), INT(10), UNDEF(0x0), 'your prerogative.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(1.1289997100830078), UNDEF(0x0), FLOAT(-34.39599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.6529998779296875), UNDEF(0x0), FLOAT(27.894996643066406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.045999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41051), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41052), UNDEF(0x0), 'Oh, sure, nothing fishy here... Why would you go', UNDEF(0x0), INT(10), UNDEF(0x0), 'against your boss to help us?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.8209998607635498), UNDEF(0x0), FLOAT(1.0489997863769531), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[2#130w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41053), UNDEF(0x0), "Could this be a trap? I'm not picking up on any", UNDEF(0x0), INT(10), UNDEF(0x0), 'viruses, though.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(152), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41054), UNDEF(0x0), 'The key does indeed seem to be spiritually attuned to', UNDEF(0x0), INT(10), UNDEF(0x0), 'the castle itself.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.05499999225139618), UNDEF(0x0), FLOAT(1.4129996299743652), UNDEF(0x0), FLOAT(-44.989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8229999542236328), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0), FLOAT(-44.18499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.008999999612569809), UNDEF(0x0), FLOAT(1.4109997749328613), UNDEF(0x0), FLOAT(-45.037994384765625), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[8#400w#60s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41055), UNDEF(0x0), "Oh, I've no such devious designs as you presuppose.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Rather, it is a mere matter of personal curiosity.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[#60s1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(1.4589996337890625), UNDEF(0x0), FLOAT(-45.037994384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5349998474121094), UNDEF(0x0), FLOAT(172.64300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8949999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6919999122619629), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41056), UNDEF(0x0), 'You see, something may well betide the world upon', UNDEF(0x0), INT(10), UNDEF(0x0), 'this day—the sort one could call fateful for Zemuria...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E[#60s2]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#60s2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41057), UNDEF(0x0), 'What, then, could the professor be seeking so', UNDEF(0x0), INT(10), UNDEF(0x0), 'desperately, to the extent of casting all which lies on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the surface aside?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1449999809265137), UNDEF(0x0), FLOAT(1.0079998970031738), UNDEF(0x0), FLOAT(-35.214996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5529999732971191), UNDEF(0x0), FLOAT(1.4459996223449707), UNDEF(0x0), FLOAT(-36.592987060546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2659997940063477), UNDEF(0x0), FLOAT(1.1419997215270996), UNDEF(0x0), FLOAT(-35.48199462890625), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.06999999284744263), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41058), UNDEF(0x0), 'W-Well...', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41059), UNDEF(0x0), "Can't say the topic hasn't come up over at Guild HQ.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41060), UNDEF(0x0), "Even the foundation's team arrived at the same query.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.016999997198581696), UNDEF(0x0), FLOAT(1.4119997024536133), UNDEF(0x0), FLOAT(-45.029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.146995544433594), UNDEF(0x0), FLOAT(147.375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9829998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02199999988079071), UNDEF(0x0), FLOAT(1.38100004196167), UNDEF(0x0), FLOAT(-45.03999328613281), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.146995544433594), UNDEF(0x0), FLOAT(152.77496337890625), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5409998893737793), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(-16), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41061), UNDEF(0x0), 'I suspect that if any are capable of gaining a modicum', UNDEF(0x0), INT(10), UNDEF(0x0), 'of insight, it is all of you. But bear this much in mind:', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#40sK]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41062), UNDEF(0x0), "'If one is to move forward, one must look back.'", UNDEF(0x0), INT(10), UNDEF(0x0), 'Who is it, however, that stands behind?', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#50s2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41063), UNDEF(0x0), 'Be forewarned that the truth is nigh undoubtedly the', UNDEF(0x0), INT(10), UNDEF(0x0), 'sort you will regret learning.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8339996337890625), UNDEF(0x0), FLOAT(1.9569997787475586), UNDEF(0x0), FLOAT(-46.12199401855469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.994998931884766), UNDEF(0x0), FLOAT(178.31597900390625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.633999824523926), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.754997253417969), UNDEF(0x0), FLOAT(172.5159912109375), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41064), UNDEF(0x0), '<C1>Not me getting even MORE curious. Ooh! ☆', UNDEF(0x0), INT(10), UNDEF(0x0), "File this under 'humanity's original sin,' too, I guess.", UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41065), UNDEF(0x0), "<C1>I even straight-up BEGGED Prof to spill, but it's the", UNDEF(0x0), INT(10), UNDEF(0x0), 'one thing he keeps airing me on.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00415', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.052000045776367), UNDEF(0x0), FLOAT(1.2939996719360352), UNDEF(0x0), FLOAT(-46.1619873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.38699722290039), UNDEF(0x0), FLOAT(143.65496826171875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.627998352050781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.329999923706055), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#E[5,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41066), UNDEF(0x0), '<C1>Newayz, that scrim was straight fire! ☆', UNDEF(0x0), INT(10), UNDEF(0x0), "Catch me hypin' you up offstage if you", UNDEF(0x0), INT(10), UNDEF(0x0), 'take on the final boss! ❤', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOzigi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41067), UNDEF(0x0), "'Every day is a good day,' as they say. May this one be", UNDEF(0x0), INT(10), UNDEF(0x0), 'no different.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(506), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(507), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.495999813079834), UNDEF(0x0), FLOAT(1.9659996032714844), UNDEF(0x0), FLOAT(-33.9639892578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.066997528076172), UNDEF(0x0), FLOAT(165.614990234375), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.417999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.356998443603516), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41068), UNDEF(0x0), '<C1>Guardians vanquished. Grim Garten, Eighth', UNDEF(0x0), INT(10), UNDEF(0x0), 'Domain: Liberation secured.', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32404), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0><K>', UNDEF(0x0), "(Did I just see the past as it could've been? Or was it", UNDEF(0x0), INT(10), UNDEF(0x0), 'some kind of small-scale rewrite?)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B[3]><K>', UNDEF(0x0), "(Don't think it's related to Garten getting all", UNDEF(0x0), INT(10), UNDEF(0x0), "grim-ified. Guess there really must be somethin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'hidden in here.)', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_08G_01_01

    CallFunction("EVENT_BEGIN", [INT(2062)])
    CallFunction("camera_lookat", [FLOAT(-0.35799992084503174), FLOAT(0.5249998569488525), FLOAT(-38.20899963378906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.5230000019073486), FLOAT(1.8339996337890625), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.038997650146484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("flag", [INT(32315)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_103")

    CallFunction("begin_async", [INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/evcetc_044', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/evcetc_045', INT(0)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    JumpWhenFalse("Loc_104", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])

    Label("Loc_104")

    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(176), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("effect_load", [INT(23), INT(5004), 'battle/atk_chr0126_4', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    JumpWhenFalse("Loc_105", isfalse(LoadVar("VAR_0")))
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])

    Label("Loc_105")

    CallFunction("event_entry_chr", [INT(176), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("PARTY_SETARM", [INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(169), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvBtlWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(169), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvBtlWait', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    JumpWhenFalse("Loc_106", isfalse(LoadVar("VAR_0")))
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])

    Label("Loc_106")

    Command("SetAnimation", [INT(176), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(0), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E[7]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    JumpWhenFalse("Loc_107", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])

    Label("Loc_107")

    CallFunction("chr_face", [INT(176), '#E[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(182), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#E[0]#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.8799998760223389), FLOAT(-0.19999998807907104), FLOAT(-35.98899841308594), FLOAT(170.031005859375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-2.447999954223633), FLOAT(-0.19999998807907104), FLOAT(-32.4219970703125), FLOAT(169.0789794921875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.8299999237060547), FLOAT(-0.19999998807907104), FLOAT(-34.44898986816406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.1850000023841858), FLOAT(-0.19999998807907104), FLOAT(-31.685997009277344), FLOAT(179.59295654296875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.9709999561309814), FLOAT(-0.19999998807907104), FLOAT(-33.42999267578125), FLOAT(165.66900634765625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-2.675999641418457), FLOAT(-0.19999998807907104), FLOAT(-34.44898986816406), FLOAT(168.02197265625)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(3.4809999465942383), FLOAT(-0.19999998807907104), FLOAT(-32.511993408203125), FLOAT(201.86700439453125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.7009997367858887), FLOAT(-0.19999998807907104), FLOAT(-32.27899169921875), FLOAT(189.43096923828125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.078000068664551), FLOAT(-0.19999998807907104), FLOAT(-35.15599060058594), FLOAT(193.4739990234375)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(5.052000045776367), FLOAT(-0.19999998807907104), FLOAT(-36.72200012207031), FLOAT(218.56597900390625)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-5.48699951171875), FLOAT(-0.19999998807907104), FLOAT(-36.36799621582031), FLOAT(155.39898681640625)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-5.180999755859375), FLOAT(-0.19999998807907104), FLOAT(-34.2919921875), FLOAT(157.2659912109375)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(3.371999740600586), FLOAT(-0.19999998807907104), FLOAT(-35.718994140625), FLOAT(201.4239501953125)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(7.284999847412109), FLOAT(-0.19999998807907104), FLOAT(-34.0260009765625), FLOAT(211.94500732421875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(5.031999588012695), FLOAT(-0.19999998807907104), FLOAT(-33.670989990234375), FLOAT(206.1829833984375)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-3.180999755859375), FLOAT(-0.19999998807907104), FLOAT(-36.45599365234375), FLOAT(161.69598388671875)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-4.298999786376953), FLOAT(-0.19999998807907104), FLOAT(-35.696990966796875), FLOAT(161.4429931640625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(-7.447999954223633), FLOAT(-0.19999998807907104), FLOAT(-34.86299133300781), FLOAT(149.80096435546875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(7.68699836730957), FLOAT(-0.19999998807907104), FLOAT(-35.739990234375), FLOAT(214.89794921875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(6.732999801635742), FLOAT(-0.19999998807907104), FLOAT(-31.573997497558594), FLOAT(199.25)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-6.657999038696289), FLOAT(-0.19999998807907104), FLOAT(-33.44099426269531), FLOAT(153.949951171875)])
    JumpWhenFalse("Loc_108", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_set_pos", [INT(151), FLOAT(-4.055999755859375), FLOAT(-0.19999998807907104), FLOAT(-30.826995849609375), FLOAT(165.58697509765625)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-4.923999786376953), FLOAT(-0.19999998807907104), FLOAT(-31.95599365234375), FLOAT(159.81500244140625)])

    Label("Loc_108")

    CallFunction("chr_set_pos", [INT(176), FLOAT(0.0), FLOAT(-0.19999998807907104), FLOAT(-45.07899475097656), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(3.8509998321533203), FLOAT(-0.19999998807907104), FLOAT(-46.10099792480469), FLOAT(343.0279541015625)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(12), INT(176), INT(0)])
    JumpWhenFalse("Loc_109", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_chr", [INT(151), INT(176), INT(0)])
    CallFunction("chr_look_chr", [INT(152), INT(176), INT(0)])

    Label("Loc_109")

    CallFunction("chr_look_dir", [INT(176), INT(-20), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(0.5799999237060547), FLOAT(1.4509997367858887), FLOAT(-43.58299255371094), INT(4), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.09000000357627869), FLOAT(0.3219999074935913), FLOAT(-38.468994140625), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.562999963760376), FLOAT(3.0739994049072266), FLOAT(2.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.273998260498047), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35890)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(0), '#L_0#G[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(176), FLOAT(0.8999998569488525)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.63700008392334), FLOAT(1.5429997444152832), FLOAT(-46.826995849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.842998504638672), FLOAT(118.43399047851562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.295999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.005998611450195), FLOAT(1.7089996337890625), FLOAT(-46.753997802734375), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.362998962402344), FLOAT(116.99398803710938), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.515998840332031), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(176), '<#E[3]#M_0#B_0>', INT(11), INT(41023), '<W500>Heh heh... Haha...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_E#M_2#B_0>', INT(11), INT(41024), '<C1>Nossaaa...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-5.194999694824219), FLOAT(0.7630000114440918), FLOAT(-35.623992919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.196998596191406), FLOAT(-9.885997772216797), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.246999740600586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.289999008178711), FLOAT(0.7679998874664307), FLOAT(-35.63999938964844), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0>', INT(11), INT(41025), '*uf* *uf* Isso foi brutal... Devíamos ter deixado', INT(10), 'ele pegar leve com a gente...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(17), INT(176), FLOAT(0.8999998569488525)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0>', INT(11), INT(41026), 'O pessoal fala muito daquele tal Demônio Flamejante...', INT(10), 'Mas será que ele é ainda mais forte...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.964999198913574), FLOAT(1.1029996871948242), FLOAT(-32.64599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.476999282836914), FLOAT(0.9829998016357422), FLOAT(-35.03999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.788999557495117), FLOAT(1.1739997863769531), FLOAT(-32.7659912109375), INT(15), INT(2), INT(-1)])
    CallFunction("chr_look_chr", [INT(22), INT(176), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(22), '<#E_6#M_2#B_0>', INT(11), INT(41027), 'É... Pode até estar no mesmo nível da', INT(10), 'forma verdadeira do McBurn...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(41028), 'Também não sou fã desse senso de humor doentio dele,', INT(10), 'com aquelas espadas mágicas douradas que ele invocou...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.0149993896484375), FLOAT(1.065000057220459), FLOAT(-36.375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.804998397827148), FLOAT(69.33499145507812), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.107999801635742), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.9730000495910645), FLOAT(1.0939998626708984), FLOAT(-36.483001708984375), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2849998474121094), FLOAT(70.29498291015625), FLOAT(-3.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_2#B_0>', INT(11), INT(41029), 'Eram a cara da Kernviter do Lorde das Lâminas...', INT(10), 'A Renne poderia ter surtado se estivesse aqui.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', INT(11), INT(41030), 'Hah... Então acho que é uma pequena bênção ela não estar.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(0), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(5), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    JumpWhenFalse("Loc_110", isfalse(LoadVar("VAR_0")))
    Command("SetAnimation", [INT(151), INT(2), 'AniBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(151), INT(3), INT(0)])

    Label("Loc_110")

    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-1.7019996643066406), FLOAT(1.0239996910095215), FLOAT(-32.7919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.645000457763672), FLOAT(-38.22499084472656), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0149993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.175999641418457), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.599998474121094), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(2), INT(3), INT(0)])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(176), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', INT(11), INT(41031), 'De qualquer forma, o resultado foi decidido.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(41032), 'O sopro das nossas chamas apagou suas ilusões', INT(10), 'E suas palavras de poder!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.09000000357627869), FLOAT(0.6269998550415039), FLOAT(-45.01300048828125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.354999542236328), FLOAT(-8.46500015258789), FLOAT(-6.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.032999038696289), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.717998504638672), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(176), FLOAT(0.5)])
    JumpWhenFalse("Loc_111", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(151), INT(176), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(152), INT(176), FLOAT(0.5)])

    Label("Loc_111")

    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(11), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(11), '<#L_0#G[3]#M_2#B_0>', INT(11), INT(41033), 'Sim—a vitória nesta luta vai para nós!'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(3), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(4), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(6), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(8), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(10), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(12), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(17), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(18), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    JumpWhenFalse("Loc_112", isfalse(LoadVar("VAR_0")))
    Command("SetAnimation", [INT(152), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(152), INT(3), INT(0)])

    Label("Loc_112")

    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(62), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(63), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(20), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(22), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(21), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(23), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(24), INT(3), INT(0)])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_113", isfalse(LoadVar("VAR_0")))
    Command("Cmd_text_06", [INT(151), '<#E_6#M_2#B_0>', INT(11), INT(41034), 'Agora, seja um bom Imaginator e desista', INT(10), 'de uma vez!'])
    CallFunction("wait_prompt", [])

    Label("Loc_113")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.015999995172023773), FLOAT(1.4059996604919434), FLOAT(-45.03498840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.43499755859375), FLOAT(162.2149658203125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4279999732971191), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.43499755859375), FLOAT(162.2149658203125), FLOAT(7.0), INT(7), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2129998207092285), INT(7), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.599998474121094), INT(7), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_dir", [INT(176), INT(-25), INT(0), FLOAT(2.5)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvBtlWait', FLOAT(1.299999713897705)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(176), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(176), '<#E[3]#M_4#B_0>', INT(11), INT(41035), '<W700>Heh heh heh... Hahahahaha...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.008999999612569809), FLOAT(1.4239997863769531), FLOAT(-45.06599426269531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(24.44499969482422), FLOAT(174.81500244140625), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8880000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.003999998793005943), FLOAT(1.4059996604919434), FLOAT(-45.055999755859375), INT(2), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(27.44499969482422), FLOAT(176.4549560546875), FLOAT(-0.0), INT(2), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.179999351501465), INT(2), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(4.0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(176), INT(50), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_vibrate", [FLOAT(0.019999995827674866), FLOAT(0.019999995827674866), INT(0), INT(0), FLOAT(0.19999998807907104), FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(176), '<#L[3]#G[3]#M_4#B_0>', INT(11), INT(41036), '<S5>Hahahahahahahahahahahaha!!!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.3119999170303345), FLOAT(1.2059998512268066), FLOAT(-35.519989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.924999237060547), FLOAT(32.57499694824219), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0809993743896484), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_6#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(283.7989501953125), FLOAT(170.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("camera_lookat", [FLOAT(2.689999580383301), FLOAT(1.5489997863769531), FLOAT(-46.042999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.554999351501465), FLOAT(115.135986328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.267999649047852), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(182), INT(-12), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(182), '#E[9]#M[2+5]#B_0'])
    CallFunction("chr_face", [INT(191), '#E[9,]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.5)])
    CallFunction("chr_face", [INT(176), '#E[3]#M_0#B_0'])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvDisarm', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(182), '#E[9]#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_dir", [INT(182), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(182), '#E_8#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(176), INT(3), 'AniAttachEqu0318'])
    Command("SetAnimation", [INT(176), INT(2), 'AniEv86040'])
    CallFunction("chr_wait_animeclip_frame", [INT(176), INT(26), INT(0)])
    CallFunction("SOUND_PLAY_BGM", [INT(5032), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(0.07999998331069946), FLOAT(1.436999797821045), FLOAT(-45.076995849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.26099967956543), FLOAT(151.51300048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.028999999165534973), FLOAT(1.435999870300293), FLOAT(-45.10499572753906), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.420999526977539), FLOAT(147.99298095703125), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(176), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(176), '<#E_8#M_0#B_0>', INT(11), INT(41037), 'Ahem... Perdoem-me. Isso é simplesmente um pouco diferente', INT(10), 'do que eu tinha imaginado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41038), 'Para ser perfeitamente honesto, subestimei vocês. Não', INT(10), 'importa seu grau de iluminação, um humano ainda', INT(10), 'é apenas isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E_2#M_0#B_0>', INT(11), INT(41039), 'Mas, no entanto, todos vocês, estimado spriggan e', INT(10), 'Lâminas Divinas inclusos, estão certamente qualificados', INT(10), 'para prosseguir.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(41040), 'O quê?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.5)])
    CallFunction("chr_face", [INT(176), '#E[1]#M_0#B_0'])
    Command("SetAnimation", [INT(176), INT(2), 'AniEv86042'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.009999997913837433), FLOAT(1.2109999656677246), FLOAT(-44.95599365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.395000457763672), FLOAT(-163.86395263671875), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.065999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.016999997198581696), FLOAT(1.122999668121338), FLOAT(-44.97099304199219), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.660999298095703), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#E[0,]#M_2#B_0'])
    CallFunction("sound_play_se", [INT(41032), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42038), FLOAT(-7.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(504), INT(176), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(504), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(504), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(3.5920000076293945), FLOAT(1.3329997062683105), FLOAT(-46.47499084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.795000076293945), FLOAT(119.7760009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.7220001220703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.6999998092651367), FLOAT(1.3279995918273926), FLOAT(-46.287994384765625), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(182), '#E_E#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("sound_play_se", [INT(41032), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(505), INT(191), INT(0), FLOAT(0.7999999523162842), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(505), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(505), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("camera_lookat", [FLOAT(-2.9639997482299805), FLOAT(1.2539997100830078), FLOAT(-35.451995849609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.364999771118164), FLOAT(71.29498291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.424999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(176), INT(3), 'AniDetachEqu0318'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(336.7479248046875), FLOAT(170.0), INT(2), INT(3)])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    JumpWhenFalse("Loc_114", isfalse(LoadVar("VAR_0")))
    Command("SetAnimation", [INT(151), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_114")

    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    JumpWhenFalse("Loc_115", isfalse(LoadVar("VAR_0")))
    Command("SetAnimation", [INT(152), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_115")

    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoEnd', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_0#B_0>', INT(11), INT(41041), 'Pfft... Vai só falar o que quer e fugir com o rabo entre as pernas?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_0#M_0#B_0>', INT(11), INT(41042), 'Uma recompensa de algum tipo seria o nível básico de', INT(10), 'cortesia, eu diria.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(0.05399999022483826), FLOAT(1.4239997863769531), FLOAT(-45.05400085449219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.914997100830078), FLOAT(137.7349853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.251999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(176), INT(24), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(176), '<#E_0#M_0#B_0>', INT(11), INT(41043), 'Ora, isso nem precisa ser dito.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(176), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(176), INT(3), 'AniAttachEqu0466'])
    Command("SetAnimation", [INT(176), INT(2), 'AniEv47065'])
    CallFunction("sound_play_se", [INT(41422), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.06099998950958252), FLOAT(0.9149999618530273), FLOAT(-45.00498962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.46999990940093994), FLOAT(0.9269998073577881), FLOAT(-44.0369873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.18299996852874756), FLOAT(0.7909998893737793), FLOAT(-45.04899597167969), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41137), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(-0.4259999990463257), FLOAT(1.0130000114440918), FLOAT(-36.141998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.247999668121338), FLOAT(0.9189999103546143), FLOAT(-38.097991943359375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7539999485015869), FLOAT(1.4719996452331543), FLOAT(-36.03399658203125), FLOAT(1.299999713897705), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(3), 'AniAttachEqu0466'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv47070'])
    CallFunction("chr_set_pos", [INT(176), FLOAT(0.0), FLOAT(-0.19999998807907104), FLOAT(-45.07899475097656), FLOAT(354.06201171875)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("sound_play_se", [INT(41019), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(0), '#E[332[autoE2]]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.7909998893737793), FLOAT(1.0269999504089355), FLOAT(-36.44599914550781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(36.572998046875), FLOAT(145.3349609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3299999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(173), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-5.948999404907227), FLOAT(-0.19999998807907104), FLOAT(-33.24598693847656), FLOAT(153.949951171875)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    JumpWhenFalse("Loc_116", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_pos", [INT(151), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(152), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.5)])

    Label("Loc_116")

    CallFunction("wait", [INT(1)])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(40452), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(-1), INT(-1), INT(-1)])
    Command("Cmd_text_08", [INT(65535), INT(16), '<C1>Obteve <C2>Chave Grim<C1>.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(41044), 'Que diabo é isso?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.190999984741211), FLOAT(1.113999843597412), FLOAT(-34.31999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.73299789428711), FLOAT(-60.94499206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.876999855041504), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', INT(11), INT(41045), 'Algum tipo de componente de dados?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(173), '<#E_E#M_6#B_0>', INT(11), INT(41046), 'Minha nossa! O volume de dados interno é enorme!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.08199998736381531), FLOAT(1.4389996528625488), FLOAT(-45.0260009765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.612998962402344), FLOAT(-138.7449951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.00600004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.03299999237060547), FLOAT(1.4389996528625488), FLOAT(-45.069000244140625), INT(15), INT(2), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41047), 'Mesmo que avancem para o Nono Domínio,', INT(10), 'descobrirão que suas profundezas já foram', INT(10), 'seladas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E_0#M_0#B_0>', INT(11), INT(41048), 'Pois o Professor Novartis, veja bem, se trancou', INT(10), 'lá dentro para conduzir suas análises finais sobre o', INT(10), 'conteúdo do abismo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.20399999618530273), FLOAT(1.245999813079834), FLOAT(-42.220001220703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.132999420166016), FLOAT(-8.744998931884766), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.828000068664551), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.11100000143051147), FLOAT(1.24399995803833), FLOAT(-42.20599365234375), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    CallFunction("chr_look_dir", [INT(0), INT(10), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(0), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(2), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(6), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(10), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(20), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(22), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(21), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(63), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(169), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(23), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(24), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(17), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(18), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(173), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(12), INT(176), FLOAT(0.2999999523162842)])
    JumpWhenFalse("Loc_117", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_chr", [INT(151), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(152), INT(176), FLOAT(0.2999999523162842)])
    CallFunction("EMO_BIKKURI", [INT(151), INT(0), INT(0), INT(0), FLOAT(1.0)])

    Label("Loc_117")

    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosiTeburi'])
    Command("Cmd_text_06", [INT(176), '<#E_0#M_0#B_0>', INT(11), INT(41049), 'Essa chave, no entanto, pode ser usada para abrir a', INT(10), "'porta proibida'. Embora fazer isso muito provavelmente", INT(10), 'exigirá a ajuda da fundação.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41050), 'Se desejarem descartá-la em vez disso, isso também é', INT(10), 'prerrogativa de vocês.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.06099998950958252), FLOAT(1.1289997100830078), FLOAT(-34.39599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.6529998779296875), FLOAT(27.894996643066406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.045999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', INT(11), INT(41051), '...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', INT(11), INT(41052), 'Ah, claro, nada suspeito aqui... Por que você iria', INT(10), 'contra seu chefe pra nos ajudar?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.8209998607635498), FLOAT(1.0489997863769531), FLOAT(-36.43299865722656), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(4), '<#E[2#130w8[autoE8]]#M_2#B_0>', INT(11), INT(41053), 'Será que é uma cilada? Mas não tô detectando nenhum', INT(10), 'vírus não.'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_118", isfalse(LoadVar("VAR_0")))
    Command("Cmd_text_06", [INT(152), '<#E_2#M_2#B_0>', INT(11), INT(41054), 'A chave realmente parece estar sintonizada espiritualmente', INT(10), 'com o castelo.'])
    CallFunction("wait_prompt", [])

    Label("Loc_118")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.05499999225139618), FLOAT(1.4129996299743652), FLOAT(-44.989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.8229999542236328), FLOAT(1.309999942779541), FLOAT(-44.18499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.008999999612569809), FLOAT(1.4109997749328613), FLOAT(-45.037994384765625), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(176), INT(4), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvYareyare', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(176), '<#E[8#400w#60s1]#M_0#B_0>', INT(11), INT(41055), 'Ah, eu não tenho esses planos malvados que você imagina.', INT(10), 'É só uma questão de curiosidade pessoal mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(176), '#E[#60s1]#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.8999998569488525)])
    CallFunction("chr_look_chr", [INT(176), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("chr_look_dir", [INT(176), INT(-12), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0299999937415123), FLOAT(1.4589996337890625), FLOAT(-45.037994384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.5349998474121094), FLOAT(172.64300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8949999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6919999122619629), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41056), 'Sabe, algo pode muito bem rolar no mundo hoje — algo', INT(10), 'que chamariam de fatídico pra Zemuria...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(176), '#E[#60s2]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(176), INT(0), INT(0), FLOAT(1.0999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(176), '<#E[#60s2]#M_0#B_0>', INT(11), INT(41057), 'O que o professor estaria buscando tão desesperadamente,', INT(10), 'a ponto de largar tudo na superfície de lado?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.1449999809265137), FLOAT(1.0079998970031738), FLOAT(-35.214996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.5529999732971191), FLOAT(1.4459996223449707), FLOAT(-36.592987060546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.2659997940063477), FLOAT(1.1419997215270996), FLOAT(-35.48199462890625), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(3.0)])
    CallFunction("chr_face", [INT(12), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_E#M_2#B_0'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiRyoteEnd'])
    CallFunction("EMO_WBIKKURI", [INT(0), INT(0), FLOAT(-0.06999999284744263), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(20), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(22), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(169), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(169), '<#E_8#M_2#B_0>', INT(11), INT(41058), 'B-Bem...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(63), '<#E_2#M_2#B_0>', INT(11), INT(41059), 'Não dá pra dizer que o assunto não surgiu lá no QG da Guilda.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_2#B_0>', INT(11), INT(41060), 'Até o pessoal da fundação chegou na mesma dúvida.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.016999997198581696), FLOAT(1.4119997024536133), FLOAT(-45.029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.146995544433594), FLOAT(147.375), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9829998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.02199999988079071), FLOAT(1.38100004196167), FLOAT(-45.03999328613281), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.146995544433594), FLOAT(152.77496337890625), FLOAT(5.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5409998893737793), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42038), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_look_dir", [INT(176), INT(-16), INT(0), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41061), 'Suspeito que se alguém for capaz de sacar alguma coisa,', INT(10), 'são vocês. Mas guardem isso na cabeça:'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(176), INT(0), INT(0), FLOAT(1.0999999046325684)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(176), '<#E[#40sK]#M_0#B_0>', INT(11), INT(41062), '"Se quiser seguir em frente, é preciso olhar pra trás."', INT(10), 'Mas quem é que está lá atrás?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[#50s2]#M_0#B_0>', INT(11), INT(41063), 'Já vou avisando que a verdade é, sem dúvida, do tipo', INT(10), 'que vocês vão se arrepender de descobrir.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.8339996337890625), FLOAT(1.9569997787475586), FLOAT(-46.12199401855469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.994998931884766), FLOAT(178.31597900390625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.633999824523926), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.754997253417969), FLOAT(172.5159912109375), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvYareyare'])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_0#B_0>', INT(11), INT(41064), '<C1>E eu ficando ainda MAIS curiosa. Uhu! ☆ Acho que dá pra', INT(10), 'arquivar isso em "pecado original da humanidade" também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[9]#M_0#B_0>', INT(11), INT(41065), '<C1>Eu até IMPLOREI pro Prof abrir o bico, mas é a única', INT(10), 'coisa que ele me deixa no vácuo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00415'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.052000045776367), FLOAT(1.2939996719360352), FLOAT(-46.1619873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.38699722290039), FLOAT(143.65496826171875), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.627998352050781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.329999923706055), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvUdegumiFEnd'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvSianEnd'])
    CallFunction("chr_face", [INT(191), '#E[5,]#M_0#B_0'])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_0#B_0>', INT(11), INT(41066), '<C1>Enfim, esse treino foi sinistro! ☆ Vou estar lá torcendo por', INT(10), 'vocês se encararem o boss final! ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvOzigi', INT(-1), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(176), '<#E[1]#M_0#B_0>', INT(11), INT(41067), '"Todo dia é um bom dia", como dizem. Que hoje não seja diferente.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunction("sound_stop_se", [INT(42038), INT(1)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(506), INT(176), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.7999999523162842), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(506), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(506), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_alpha", [INT(176), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(507), INT(191), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.7999999523162842), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(507), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(507), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-1.495999813079834), FLOAT(1.9659996032714844), FLOAT(-33.9639892578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.066997528076172), FLOAT(165.614990234375), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.417999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.356998443603516), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(505), INT(0), FLOAT(0.0)])
    CallFunction("chr_set_display_name", [INT(191), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(191), '<#E_0#M_0#B_0>', INT(11), INT(41068), '<C1>Guardiões derrotados. Grim Garten, Oitavo Domínio:', INT(10), 'Liberação concluída.'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(8), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(17), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(62), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(63), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(20), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(21), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(23), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(173), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(169), FLOAT(0.5)])
    JumpWhenFalse("Loc_119", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_reset", [INT(151), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(152), FLOAT(0.5)])

    Label("Loc_119")

    CallFunction("chr_look_dir", [INT(0), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(8), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(12), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(17), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(18), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(62), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(63), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(20), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(22), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(21), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(23), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(24), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(173), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(169), INT(40), INT(0), FLOAT(0.5)])
    JumpWhenFalse("Loc_120", isfalse(LoadVar("VAR_0")))
    CallFunction("chr_look_dir", [INT(151), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(152), INT(40), INT(0), FLOAT(0.5)])

    Label("Loc_120")

    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(191), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("flag", [INT(32270)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("flag", [INT(32404)])
    AssignVar("VAR_1", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_121", or2(TopVar("VAR_1"), isfalse(LoadResult(0))))
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0><K>', '(Será que acabei de ver o passado como poderia ter sido? Ou foi', INT(10), 'algum tipo de reescrita em pequena escala?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B[3]><K>', '(Não acho que tenha a ver com o Garten ficando todo', INT(10), 'macabro. Acho que deve ter mesmo alguma coisa', INT(10), 'escondida aqui.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_121")

    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x3936a
    set_current_function("SB_08G_01_01_END")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5013), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = ['rob0012_20s', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(32404), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The last event in each domain of the Grim Garden', UNDEF(0x0), INT(10), UNDEF(0x0), 'will trigger according to your progress in the main', UNDEF(0x0), INT(10), UNDEF(0x0), 'story.', UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Even if they didn't occur in this timeline, in the Grim", UNDEF(0x0), INT(10), UNDEF(0x0), 'Garten, Van and company can <C2>experience alternate', UNDEF(0x0), INT(10), UNDEF(0x0), 'pasts <C1>like the one just seen.', UNDEF(0x0)],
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
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_08G_01_01_END

    CallFunction("event_reset_allskip", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5013), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("set_flag", [INT(620)])
    CallFunction("btl_unlock_enemy_note_flag", ['rob0012_20s'])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(1)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("flag", [INT(32270)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32331)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(32404)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_122", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("set_flag", [INT(34960)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), INT(-1), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>O último evento em cada domínio do Grim Garten', INT(10), 'será acionado de acordo com seu progresso na história', INT(10), 'principal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Mesmo se não ocorreram nesta linha do tempo, no Grim', INT(10), 'Garten, Van e companhia podem <C2>vivenciar passados', INT(10), 'alternativos <C1>como o que acabaram de ver.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])

    Label("Loc_122")

    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39636
    set_current_function("FD_BOSS_IN_08")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6098), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_08

    CallFunction("EVENT_BEGIN", [INT(6098)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39663
    set_current_function("FD_BOSS_IN_08_END")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(33556), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(33558), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(33560), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(33563), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(42.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_08_END

    CallFunction("flag", [INT(33556)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33558)])
    AssignVar("VAR_0", or3(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(33560)])
    AssignVar("VAR_0", or3(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(33563)])
    JumpWhenFalse("Loc_123", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(1.5), FLOAT(42.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])
    JUMP('Loc_124')

    Label("Loc_123")

    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(1.5), FLOAT(42.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])

    Label("Loc_124")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x397b4
    set_current_function("FD_BTL_08_00")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6016), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_08_00

    CallFunction("EVENT_BEGIN", [INT(6016)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x397e1
    set_current_function("FD_BTL_08_00_END")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_08_00', UNDEF(0x0)],
    )

#Instructions FD_BTL_08_00_END

    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_08_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39811
    set_current_function("FD_BTL_08_01")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(6017), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_08_01

    CallFunction("EVENT_BEGIN", [INT(6017)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3985f
    set_current_function("FD_BTL_08_01_END")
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

#Instructions FD_BTL_08_01_END

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39886
    set_current_function("MayaEventsb_08g_01_00")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(9066), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0127', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0126', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5123', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0012', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3hl_08g_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3hl_08g_01_00_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3hl_08g_01_00_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/ev3hl_08g_01_00_01b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), 'event/ev3hl_08g_01_00_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), 'event/ev3ryu_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), 'event/ev3ryu_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), 'event/ev3vis_23', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), 'event/ev3vis_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/cr0306_20_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/sc0000_00_19', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'event/ev3ryu_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_01', UNDEF(0x0), 'ev_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_02', UNDEF(0x0), 'ev_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_03', UNDEF(0x0), 'ev_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_04', UNDEF(0x0), 'ev_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_05', UNDEF(0x0), 'ev_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_06', UNDEF(0x0), 'ev_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_07', UNDEF(0x0), 'ev_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_08', UNDEF(0x0), 'ev_sb_08g_01_00_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_09', UNDEF(0x0), 'ev_sb_08g_01_00_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_10', UNDEF(0x0), 'ev_sb_08g_01_00_10', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_11', UNDEF(0x0), 'ev_sb_08g_01_00_11', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'DroneEffectOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point4', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(257.097900390625), UNDEF(0x0), FLOAT(360.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'LoadDefaultEffect', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(520), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.6999998092651367), UNDEF(0x0), INT(-37), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), FLOAT(0.5499999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41007), UNDEF(0x0), 'Good gracious. Me, on equal footing with McBurn?', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(189), UNDEF(0x0), INT(219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(98), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7799997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41008), UNDEF(0x0), 'The rote response would be to rebuff such facetious', UNDEF(0x0), INT(10), UNDEF(0x0), 'notions.', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.7619998455047607), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(287.097900390625), UNDEF(0x0), FLOAT(360.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41123), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.2799999713897705), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(7), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.399999618530273), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOff', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(241), UNDEF(0x0), INT(226), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(570), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Left_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Right_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41009), UNDEF(0x0), 'But if it is truly what you so desire, I shall bring all', UNDEF(0x0), INT(10), UNDEF(0x0), 'the might I can muster under these circumstances', UNDEF(0x0), INT(10), UNDEF(0x0), 'to bear!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(68), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(521), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(522), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), INT(524), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), FLOAT(0.27799999713897705), UNDEF(0x0), FLOAT(0.2399999499320984), UNDEF(0x0), FLOAT(0.8369998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.45899999141693115), UNDEF(0x0), FLOAT(0.45899999141693115), UNDEF(0x0), FLOAT(0.5619997978210449), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(523), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41130), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSusoDinamicJointSmallOn2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(7), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmedOnlyEff', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.7619998455047607), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(145), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(195), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(237.49298095703125), UNDEF(0x0), FLOAT(130.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DynamicJointOn', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_03', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41010), UNDEF(0x0), '<C1>Yooo, my man Simmie-lator doing the MOST', UNDEF(0x0), INT(10), UNDEF(0x0), 'right now!', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.929999828338623), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41011), UNDEF(0x0), '<C1>Can this system even take the heat, tho?!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0318', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41012), UNDEF(0x0), "If it breaks, then that is the professor's issue", UNDEF(0x0), INT(10), UNDEF(0x0), 'to resolve.', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41123), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41130), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41013), UNDEF(0x0), 'Ulrika...', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41307), UNDEF(0x0), 'May I ask that you make a serious effort as well?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_06', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Monitor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41014), UNDEF(0x0), '<C1>...Bet! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41087), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41308), UNDEF(0x0), "<C1>'Boutta crank these vibes up to <C5>turbo speed</C>! ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41015), UNDEF(0x0), "<C1>I can't go ham while I'm on stream...", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41016), UNDEF(0x0), '<C1>...but all you <C6>Ulrikaholics</C> out there are here for', UNDEF(0x0), INT(10), UNDEF(0x0), "content, so hold on, cuz we're goin' <C5>sky-high</C>!", UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOff', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(9066), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0127', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0126', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5123', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0012', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3hl_08g_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3hl_08g_01_00_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/ev3hl_08g_01_00_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/ev3hl_08g_01_00_01b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), 'event/ev3hl_08g_01_00_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), 'event/ev3ryu_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), 'event/ev3ryu_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), 'event/ev3vis_23', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), 'event/ev3vis_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), 'battle/cr0306_20_2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), 'battle/sc0000_00_19', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), 'event/ev3ryu_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_01', UNDEF(0x0), 'ev_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_02', UNDEF(0x0), 'ev_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_03', UNDEF(0x0), 'ev_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_04', UNDEF(0x0), 'ev_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_05', UNDEF(0x0), 'ev_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_06', UNDEF(0x0), 'ev_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_07', UNDEF(0x0), 'ev_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_08', UNDEF(0x0), 'ev_sb_08g_01_00_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_09', UNDEF(0x0), 'ev_sb_08g_01_00_09', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_10', UNDEF(0x0), 'ev_sb_08g_01_00_10', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_sb_08g_01_00_11', UNDEF(0x0), 'ev_sb_08g_01_00_11', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'DroneEffectOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point4', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-30), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(257.097900390625), UNDEF(0x0), FLOAT(360.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'LoadDefaultEffect', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(520), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.6999998092651367), UNDEF(0x0), INT(-37), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), FLOAT(0.5499999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_01', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41007), UNDEF(0x0), 'Good gracious. Me, on equal footing with McBurn?', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(189), UNDEF(0x0), INT(219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(98), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7799997329711914), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41008), UNDEF(0x0), 'The rote response would be to rebuff such facetious', UNDEF(0x0), INT(10), UNDEF(0x0), 'notions.', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.7619998455047607), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(287.097900390625), UNDEF(0x0), FLOAT(360.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41123), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(571), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.2799999713897705), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(7), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.399999618530273), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOff', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_02', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(241), UNDEF(0x0), INT(226), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(25), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(570), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Left_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0009999996982514858), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), 'Right_eye', UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.47699999809265137), UNDEF(0x0), FLOAT(0.875999927520752), UNDEF(0x0), FLOAT(0.995999813079834), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(570), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), FLOAT(0.44999992847442627), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41009), UNDEF(0x0), 'But if it is truly what you so desire, I shall bring all', UNDEF(0x0), INT(10), UNDEF(0x0), 'the might I can muster under these circumstances', UNDEF(0x0), INT(10), UNDEF(0x0), 'to bear!', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(68), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(521), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(522), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), INT(524), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), FLOAT(0.27799999713897705), UNDEF(0x0), FLOAT(0.2399999499320984), UNDEF(0x0), FLOAT(0.8369998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(571), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.45899999141693115), UNDEF(0x0), FLOAT(0.45899999141693115), UNDEF(0x0), FLOAT(0.5619997978210449), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(523), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41130), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSusoDinamicJointSmallOn2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(7), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#M[#1c[autoM4]]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmedOnlyEff', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.6589999198913574), UNDEF(0x0), FLOAT(0.7619998455047607), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(145), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(195), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(237.49298095703125), UNDEF(0x0), FLOAT(130.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOn', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DynamicJointOn', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_03', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41010), UNDEF(0x0), '<C1>Yooo, my man Simmie-lator doing the MOST', UNDEF(0x0), INT(10), UNDEF(0x0), 'right now!', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.929999828338623), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41011), UNDEF(0x0), '<C1>Can this system even take the heat, tho?!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_04', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachEqu0318DLC01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0318', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41012), UNDEF(0x0), "If it breaks, then that is the professor's issue", UNDEF(0x0), INT(10), UNDEF(0x0), 'to resolve.', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41123), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41130), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_05', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41013), UNDEF(0x0), 'Ulrika...', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41307), UNDEF(0x0), 'May I ask that you make a serious effort as well?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_06', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Monitor', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3073), UNDEF(0x0), INT(572), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41014), UNDEF(0x0), '<C1>...Bet! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(572), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41087), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41308), UNDEF(0x0), "<C1>'Boutta crank these vibes up to <C5>turbo speed</C>! ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41015), UNDEF(0x0), "<C1>I can't go ham while I'm on stream...", UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(75), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = ['ev_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv_sb_08g_01_00_07', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), INT(11), UNDEF(0x0), INT(41016), UNDEF(0x0), '<C1>...but all you <C6>Ulrikaholics</C> out there are here for', UNDEF(0x0), INT(10), UNDEF(0x0), "content, so hold on, cuz we're goin' <C5>sky-high</C>!", UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'UlricaMonitorOff', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3071), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3072), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv_sb_08g_01_00_07', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'DefaultFace', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEventsb_08g_01_00

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(176))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(23))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(182))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(62990))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_125", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9066)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_7", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_7")
    AssignVar("VAR_7", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_7")
    AssignVar("VAR_7", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    AssignVar("VAR_7", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", add(INT(40000), INT(104)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0127', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0000_c15', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0126', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'chr5123', '', INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_6"), 'rob0012', '', INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_2"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_4"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_5"), INT(0), INT(0)])
    CallFunction("event_entry_chr", [LoadVar("VAR_6"), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])

    Label("Loc_125")

    JumpWhenFalse("Loc_126", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_5"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_03'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_05'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_06'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3hl_08g_01_00_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3hl_08g_01_00_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/ev3hl_08g_01_00_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/ev3hl_08g_01_00_01b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3021), 'event/ev3hl_08g_01_00_20', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3022), 'event/ev3ryu_06', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3023), 'event/ev3ryu_15', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3024), 'event/ev3vis_23', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3025), 'event/ev3vis_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3071), 'battle/cr0306_20_2', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3072), 'battle/sc0000_00_19', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3073), 'event/ev3ryu_06', INT(1)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_01', 'ev_sb_08g_01_00_01', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_02', 'ev_sb_08g_01_00_02', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_03', 'ev_sb_08g_01_00_03', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_04', 'ev_sb_08g_01_00_04', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_05', 'ev_sb_08g_01_00_05', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_06', 'ev_sb_08g_01_00_06', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_07', 'ev_sb_08g_01_00_07', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_08', 'ev_sb_08g_01_00_08', INT(1)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_09', 'ev_sb_08g_01_00_09', INT(2)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_10', 'ev_sb_08g_01_00_10', INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_sb_08g_01_00_11', 'ev_sb_08g_01_00_11', INT(4)])
    CallFunction("end_async", [])

    Label("Loc_126")

    JumpWhenFalse("Loc_127", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_127")

    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_5"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_face", [LoadVar("VAR_6"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_3"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_4"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_5"), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [LoadVar("VAR_6"), or1(or1(INT(4), INT(8)), INT(16))])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(3), 'DroneEffectOn', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(3), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_3"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_4"), 'Game_Point2', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_5"), 'Game_Point3', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_6"), 'Game_Point4', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(-30), INT(180), INT(0)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(4.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(2), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_light_rot", [FLOAT(257.097900390625), FLOAT(360.0), FLOAT(0.0), INT(0), INT(-1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniDetachEqu0318DLC01', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniAttachEqu0318DLC01', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'LoadDefaultEffect', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("map_set_atomosphere_param", [FLOAT(5.0), FLOAT(20.0), INT(0), INT(0), INT(0), INT(3)])
    CallFunction("screen_blur_set_camera", [INT(200), FLOAT(1.0), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(100.0), FLOAT(2.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3021), INT(520), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(520), INT(0), FLOAT(-0.6999998092651367), INT(-37), INT(0), INT(90), INT(0), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525)])
    CallFunction("effect_set_speed", [INT(65535), INT(520), FLOAT(0.5499999523162842), INT(0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    AssignVar("VAR_7", 'カット01_……やれやれ')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(1), INT(1), INT(1), INT(0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_01', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_sb_08g_01_00_01', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_sb_08g_01_00_01', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_sb_08g_01_00_01', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41007), 'Nossa Senhora. Eu, no mesmo nível que o McBurn?'])
    CallFunction("chr_set_light_rot", [INT(189), INT(219), FLOAT(0.0), INT(2), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(70), INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#M[#1c[autoM4]]'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(98), INT(0)])
    CallFunction("event_maya_scene_set_animeclip_frame", [INT(100), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("VAR_2"), INT(100), INT(0)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("CHR_SHOW", [INT(24)])
    CallFunction("CHR_SHOW", [INT(17)])
    CallFunction("CHR_SHOW", [INT(18)])
    CallFunction("CHR_SHOW", [INT(173)])
    CallFunction("CHR_SHOW", [INT(20)])
    CallFunction("CHR_SHOW", [INT(22)])
    CallFunction("CHR_SHOW", [INT(21)])
    CallFunction("CHR_SHOW", [INT(63)])
    CallFunction("CHR_SHOW", [INT(169)])
    CallFunction("CHR_SHOW", [INT(8)])
    CallFunction("CHR_SHOW", [INT(62)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(2.7799997329711914), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(2), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_3"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(175), INT(0)])
    CallFunction("set_game_speed", [FLOAT(0.75), FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41008), 'A resposta padrão seria ignorar esse tipo de ideia sem noção.'])
    CallFunction("effect_play", [INT(65535), INT(3002), INT(501), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(501), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_speed", [INT(65535), INT(501), FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(501), FLOAT(0.8999998569488525), INT(4), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3004), INT(503), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(503), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_speed", [INT(65535), INT(503), FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(503), FLOAT(0.8999998569488525), INT(4), INT(0)])
    CallFunction("map_set_color", [FLOAT(0.6589999198913574), FLOAT(0.6589999198913574), FLOAT(0.7619998455047607), INT(1), FLOAT(4.0), INT(0)])
    CallFunction("chr_set_light_rot", [FLOAT(287.097900390625), FLOAT(360.0), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42011), FLOAT(-15.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41123), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3072), INT(571), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_color", [INT(65535), INT(571), divide(INT(255), FLOAT(255.0)), divide(INT(185), FLOAT(255.0)), divide(INT(255), FLOAT(255.0)), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(571), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(571), FLOAT(0.2799999713897705), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("chr_set_specular", [LoadVar("VAR_2"), INT(2), INT(1), INT(2), FLOAT(1.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_rim_power", [LoadVar("VAR_2"), INT(7), FLOAT(1.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(190), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(5.399999618530273), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_2"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'UlricaMonitorOff', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'UlricaMonitorOn', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("CHR_ERASE", [INT(24)])
    CallFunction("CHR_ERASE", [INT(17)])
    CallFunction("CHR_ERASE", [INT(18)])
    CallFunction("CHR_ERASE", [INT(173)])
    CallFunction("CHR_ERASE", [INT(20)])
    CallFunction("CHR_ERASE", [INT(22)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(63)])
    CallFunction("CHR_ERASE", [INT(169)])
    CallFunction("CHR_ERASE", [INT(8)])
    CallFunction("CHR_ERASE", [INT(62)])
    AssignVar("VAR_7", 'カット02_そこまで望まれているとあれば')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(1), INT(1), INT(1), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_02', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_sb_08g_01_00_02', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_sb_08g_01_00_02', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_sb_08g_01_00_02', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv_sb_08g_01_00_02', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_6"), INT(1), INT(1)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_light_rot", [INT(241), INT(226), FLOAT(0.0), INT(2), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(3.0), FLOAT(0.5)])
    CallFunction("sound_play_battle_bgmset", [INT(25), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(6.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), FLOAT(1.799999713897705), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_2"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3071), INT(570), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(570), LoadVar("VAR_2"), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(10), INT(10), INT(0), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), 'Left_eye', INT(256)])
    CallFunction("effect_play", [INT(65535), INT(3071), INT(572), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(572), LoadVar("VAR_2"), INT(0), INT(0), FLOAT(0.0009999996982514858), INT(10), INT(-10), INT(0), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), FLOAT(0.6499998569488525), 'Right_eye', INT(256)])
    CallFunction("effect_set_hsv", [INT(65535), INT(570), FLOAT(0.47699999809265137), FLOAT(0.875999927520752), FLOAT(0.995999813079834), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(572), FLOAT(0.47699999809265137), FLOAT(0.875999927520752), FLOAT(0.995999813079834), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(570), FLOAT(0.44999992847442627), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(572), FLOAT(0.44999992847442627), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41009), 'Mas se é mesmo o que vocês querem, vou usar toda a', INT(10), 'força que eu conseguir reunir nestas condições!'])
    CallFunction("wait_f", [INT(68)])
    CallFunction("effect_play", [INT(65535), INT(3022), INT(521), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(521), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.3999996185302734), FLOAT(1.3999996185302734), FLOAT(1.3999996185302734)])
    CallFunction("effect_play", [INT(65535), INT(3023), INT(522), INT(128), FLOAT(1.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(522), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525), FLOAT(0.8999998569488525)])
    CallFunction("effect_set_speed", [INT(65535), INT(521), FLOAT(1.1999998092651367), INT(1), INT(1)])
    CallFunction("effect_set_speed", [INT(65535), INT(522), FLOAT(1.1999998092651367), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3025), INT(524), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_color", [INT(65535), INT(524), FLOAT(0.27799999713897705), FLOAT(0.2399999499320984), FLOAT(0.8369998931884766), INT(0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(524), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(571), FLOAT(0.18000000715255737), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait_f", [INT(4)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(3.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), FLOAT(0.0), FLOAT(0.25), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(500), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("map_set_color", [FLOAT(0.45899999141693115), FLOAT(0.45899999141693115), FLOAT(0.5619997978210449), INT(1), FLOAT(0.1499999761581421), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3024), INT(523), INT(128), FLOAT(0.009999997913837433), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(523), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41130), FLOAT(-2.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41173), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [LoadVar("VAR_2"), INT(3), INT(2), INT(3), FLOAT(0.2999999523162842), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_rim_power", [LoadVar("VAR_2"), INT(1), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniSusoDinamicJointSmallOn2', INT(0)])
    CallFunction("wait_f", [INT(2)])
    CallFunction("effect_set_speed", [INT(65535), INT(500), FLOAT(0.19999998807907104), FLOAT(1.5), INT(1)])
    CallFunction("chr_set_rim_power", [LoadVar("VAR_2"), INT(7), FLOAT(0.2999999523162842), INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(7)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#M[#1c[autoM4]]'])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniBtlArmedOnlyEff', INT(1)])
    CallFunction("map_set_color", [FLOAT(0.6589999198913574), FLOAT(0.6589999198913574), FLOAT(0.7619998455047607), INT(1), FLOAT(1.0), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), FLOAT(0.0), FLOAT(0.25), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(522), FLOAT(0.0), FLOAT(0.25), INT(2)])
    CallFunction("effect_set_alpha", [INT(65535), INT(523), FLOAT(0.0), FLOAT(0.25), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(145), INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#0c]#M[#0c]#B[#0c]#G[#0c]#L[#0c]#e[#0c]#l[#0c]#g[#0c]#S[#0c]#P[#0c]'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(195), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(8.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_2"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("chr_set_light_rot", [FLOAT(237.49298095703125), FLOAT(130.0), FLOAT(0.19999998807907104), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(503), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(521), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(523), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(522), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(524), INT(0), FLOAT(0.0)])
    CallFunction("effect_stop", [INT(65535), INT(500), INT(0), FLOAT(0.0)])
    CallFunction("map_set_color", [INT(1), INT(1), INT(1), INT(1), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'UlricaMonitorOn', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'DynamicJointOn', INT(0)])
    AssignVar("VAR_7", 'カット03_うわ、シメっちパイセン')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(0), INT(0), INT(0), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_03', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv_sb_08g_01_00_03', INT(0), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_6"), INT(1), INT(1)])
    CallFunction("set_game_speed", [FLOAT(1.1999998092651367), FLOAT(0.0), INT(1), INT(0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("sound_set_se_volume", [INT(42011), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.2999999523162842), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41010), '<C1>Caraca, o meu mano Simu-lador tá dando o SANGUE', INT(10), 'agora!'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_6"), INT(15), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_6"), INT(175), INT(0)])
    CallFunction("set_game_speed", [FLOAT(0.929999828338623), FLOAT(0.19999998807907104), INT(1), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41011), '<C1>Mas será que o sistema aguenta o tranco?!'])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_7", 'カット04_壊れたら壊れたで博士が何とかするさ')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(1), INT(1), INT(1), INT(0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_04', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_sb_08g_01_00_04', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_sb_08g_01_00_04', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_sb_08g_01_00_04', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniDetachEqu0318DLC01', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(3), 'AniAttachEqu0318', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(1), INT(0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(6.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_2"), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.19999998807907104), INT(3)])
    CallFunction("sound_set_se_volume", [INT(42011), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(10), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41012), 'Se quebrar, aí é problema do professor pra resolver.'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(72), INT(0)])
    CallFunction("chr_attach_set_alpha", [LoadVar("VAR_2"), INT(2), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3003), INT(502), INT(128), FLOAT(0.009999997913837433), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(502), LoadVar("VAR_2"), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41123), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41130), FLOAT(-2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    AssignVar("VAR_7", 'カット05_ウルリカ──')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(1), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_05', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_sb_08g_01_00_05', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("VAR_2"), FLOAT(0.0), INT(0), '', INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41013), 'Ulrika...'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_2"), INT(60), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_2"), INT(14), INT(15), INT(11), INT(41307), 'Posso pedir que você também se esforce de verdade?'])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [LoadVar("VAR_2"), FLOAT(1.0), INT(0), '', INT(0)])
    CallFunction("sound_stop_se", [INT(42011), FLOAT(0.19999998807907104)])
    AssignVar("VAR_7", 'カット06_ッ……おけまるー！☆')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(0), INT(0), INT(0), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_06', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv_sb_08g_01_00_06', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_6"), INT(1), INT(1)])
    CallFunction("set_game_speed", [FLOAT(1.0999999046325684), FLOAT(0.0), INT(1), INT(0)])
    CallFunction("screen_dof_set_focus_chr", [LoadVar("VAR_6"), 'Monitor', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(2), FLOAT(0.0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3073), INT(572), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.2999999523162842), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41014), '<C1>...Pode crer! ☆'])
    CallFunction("wait_f", [INT(40)])
    CallFunction("effect_stop", [INT(65535), INT(572), INT(0), FLOAT(0.0)])
    CallFunction("wait_f", [INT(60)])
    CallFunction("sound_play_se", [INT(41087), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_f", [INT(15)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(1), INT(0)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41308), '<C1>Bora levar essa vibe pro <C5>modo turbo</C>! ❤'])
    CallFunction("wait_f", [INT(90)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41015), '<C1>Não posso apelar muito enquanto tô em live...'])
    CallFunction("wait_f", [INT(75)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_7", 'カット07_あたしが見込んだ推しのみんな、')
    POP2(1)
    CallFunction("MayaEventsb_08g_01_00ChrDisp", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), LoadVar("VAR_6"), INT(1), INT(1), INT(1), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_sb_08g_01_00_07', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv_sb_08g_01_00_07', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv_sb_08g_01_00_07', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv_sb_08g_01_00_07', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv_sb_08g_01_00_07', INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_2"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_3"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_4"), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("VAR_6"), INT(1), INT(1)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(2.09999942779541), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [LoadVar("VAR_5"), INT(14), INT(15), INT(11), INT(41016), '<C1>...mas todos os <C6>Ulrikaholics</C> aí querem conteúdo, então', INT(10), 'segura, que a gente vai <C5>pras alturas</C>!'])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_6"), INT(29), INT(0)])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.19999998807907104), FLOAT(0.09999999403953552), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'UlricaMonitorOff', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_specular", [LoadVar("VAR_2"), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_rim_power", [LoadVar("VAR_2"), INT(2), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(1), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(2), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(3), INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(4), INT(0)])
    CallFunction("event_maya_scene_set_camera", [INT(-1), INT(1)])
    CallFunction("event_maya_scene_set_camera", [INT(-1), INT(2)])
    CallFunction("event_maya_scene_set_camera", [INT(-1), INT(3)])
    CallFunction("event_maya_scene_set_camera", [INT(-1), INT(4)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(1)])
    CallFunction("event_maya_scene_release", [INT(2)])
    CallFunction("event_maya_scene_release", [INT(3)])
    CallFunction("event_maya_scene_release", [INT(4)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), or1(INT(16), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_3"), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_4"), or1(or1(INT(8), INT(16)), INT(2))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_6"), or1(INT(16), INT(2))])
    CallFunction("effect_release", [INT(65535), INT(3001), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3002), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3003), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3004), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3021), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3022), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3023), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3024), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3025), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3071), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3072), INT(0)])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_01'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_5"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_02'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_03'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_04'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_05'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_06'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_release_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv_sb_08g_01_00_07'])
    CallFunction("chr_face", [LoadVar("VAR_2"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_5"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [LoadVar("VAR_6"), '#E[#1c#1C]#M[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'DefaultFace', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'DefaultFace', INT(0)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("map_reset_atomosphere_param", [FLOAT(1.0), INT(3)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    JumpWhenFalse("Loc_128", LoadVar("PARAM_1"))
    CallFunction("debug_wait", [])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [LoadVar("VAR_4")])
    CallFunction("chr_release", [LoadVar("VAR_5")])
    CallFunction("chr_release", [LoadVar("VAR_6")])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])

    Label("Loc_128")

    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3d789
    set_current_function("MayaEventsb_08g_01_00ChrDisp")
    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEventsb_08g_01_00ChrDisp

    JumpWhenFalse("Loc_129", LoadVar("PARAM_4"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_9"), INT(2)])
    JUMP('Loc_130')

    Label("Loc_129")

    CallFunction("chr_set_flag", [LoadVar("PARAM_9"), INT(2)])

    Label("Loc_130")

    JumpWhenFalse("Loc_131", LoadVar("PARAM_3"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_8"), INT(2)])
    JUMP('Loc_132')

    Label("Loc_131")

    CallFunction("chr_set_flag", [LoadVar("PARAM_8"), INT(2)])

    Label("Loc_132")

    JumpWhenFalse("Loc_133", LoadVar("PARAM_2"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_7"), INT(2)])
    JUMP('Loc_134')

    Label("Loc_133")

    CallFunction("chr_set_flag", [LoadVar("PARAM_7"), INT(2)])

    Label("Loc_134")

    JumpWhenFalse("Loc_135", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_6"), INT(2)])
    JUMP('Loc_136')

    Label("Loc_135")

    CallFunction("chr_set_flag", [LoadVar("PARAM_6"), INT(2)])

    Label("Loc_136")

    JumpWhenFalse("Loc_137", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_5"), INT(2)])
    JUMP('Loc_138')

    Label("Loc_137")

    CallFunction("chr_set_flag", [LoadVar("PARAM_5"), INT(2)])

    Label("Loc_138")

    AssignVar("VAR_10", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()