from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5590",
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
	name= "FD_BOSS_IN_05",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BOSS_IN_05_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_05_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_05_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_05_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_05_01_END",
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
	name= "QSM103_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM103_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM103_00_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM103_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSM103_00_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QuestBattleResult",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "QuestEnd",
	input_args  = [UNDEF(0x1)],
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
	name= "SB_05G_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_05G_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_05G_02_00_ULRICA_KOTODAMA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_05G_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_05G_02_01_END",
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
	name= "camera_lookat_chr",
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
	name= "chr_get_monitor_offscreen_id",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_look_roll",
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
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_register_monitor_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_set_monitor",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "global_work",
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
	name= "party_change",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_copy",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_separate",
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
	name= "sound_get_voice_language",
	input_args  = [],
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
#original file addr: 0x1c9cc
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
#original file addr: 0x1c9de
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
#original file addr: 0x1c9f4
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
#original file addr: 0x1ca0a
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
#original file addr: 0x1ca25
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
#original file addr: 0x1ca3b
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
#original file addr: 0x1ca51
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
#original file addr: 0x1ca7b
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
#original file addr: 0x1ca96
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
#original file addr: 0x1cab1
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
#original file addr: 0x1cad6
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
#original file addr: 0x1caf6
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
#original file addr: 0x1cb20
    set_current_function("chr_look_roll")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_roll

    Command("Cmd_characters_07", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cb40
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
#original file addr: 0x1cb5b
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
#original file addr: 0x1cb8f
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
#original file addr: 0x1cba5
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
#original file addr: 0x1cbc0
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
#original file addr: 0x1cbe0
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
#original file addr: 0x1cc0a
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
#original file addr: 0x1cc3e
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
#original file addr: 0x1cc63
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
#original file addr: 0x1cc9c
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
#original file addr: 0x1ccc6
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
#original file addr: 0x1ccf5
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
#original file addr: 0x1cd24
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
#original file addr: 0x1cd53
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
#original file addr: 0x1cd78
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
#original file addr: 0x1cd9d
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
#original file addr: 0x1cdb8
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
#original file addr: 0x1cdce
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
#original file addr: 0x1cdf3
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
#original file addr: 0x1ce18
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
#original file addr: 0x1ce2e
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
#original file addr: 0x1ce49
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
#original file addr: 0x1ce56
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
#original file addr: 0x1ce76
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
#original file addr: 0x1ceaf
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
#original file addr: 0x1ceca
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
#original file addr: 0x1cedc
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
#original file addr: 0x1cef7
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
#original file addr: 0x1cf0d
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
#original file addr: 0x1cf1a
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
#original file addr: 0x1cf31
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
#original file addr: 0x1cf47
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
#original file addr: 0x1cf5d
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
#original file addr: 0x1cf82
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
#original file addr: 0x1cf9d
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
#original file addr: 0x1cfc2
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
#original file addr: 0x1cfe2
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
#original file addr: 0x1d002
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
#original file addr: 0x1d022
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
#original file addr: 0x1d03d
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
#original file addr: 0x1d05d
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
#original file addr: 0x1d078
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
#original file addr: 0x1d0ac
    set_current_function("EMO_PA")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d0eb
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d12a
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d169
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d1a8
    set_current_function("EMO_AOZAME")
    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_AOZAME

    CallFunction("chr_show_emotion", [INT(28), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d1e7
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
#original file addr: 0x1d1f9
    set_current_function("chr_set_monitor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(216), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_monitor

    Command("Cmd_Auto_Fix_1_216", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d223
    set_current_function("chr_get_monitor_offscreen_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(218), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_get_monitor_offscreen_id

    Command("Cmd_Auto_Fix_1_218", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d23a
    set_current_function("chr_register_monitor_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_register_monitor_chr

    Command("Cmd_Auto_Fix_1_219", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d25a
    set_current_function("party_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_join

    Command("Cmd_party_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d27a
    set_current_function("party_separate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_separate

    Command("Cmd_party_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d295
    set_current_function("party_change")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_change

    Command("Cmd_party_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d2ab
    set_current_function("party_copy")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_copy

    Command("Cmd_party_1A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d2c6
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
#original file addr: 0x1d2e1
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
#original file addr: 0x1d31a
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
#original file addr: 0x1d34e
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
#original file addr: 0x1d36e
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
#original file addr: 0x1d38d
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
#original file addr: 0x1d3b4
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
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
#original file addr: 0x1d415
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
#original file addr: 0x1d42d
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
#original file addr: 0x1d451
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
#original file addr: 0x1d45e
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
#original file addr: 0x1d46b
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
#original file addr: 0x1d48b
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
#original file addr: 0x1d4a6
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
#original file addr: 0x1d4b3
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
#original file addr: 0x1d4c9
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
#original file addr: 0x1d4df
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
#original file addr: 0x1d504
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
#original file addr: 0x1d51a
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
#original file addr: 0x1d53f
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
#original file addr: 0x1d55f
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
#original file addr: 0x1d589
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
#original file addr: 0x1d59f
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
#original file addr: 0x1d5b1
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
#original file addr: 0x1d5c3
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
#original file addr: 0x1d5e8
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
#original file addr: 0x1d617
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
#original file addr: 0x1d63c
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
#original file addr: 0x1d693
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
#original file addr: 0x1d6ea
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
#original file addr: 0x1d71e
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
#original file addr: 0x1d748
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
#original file addr: 0x1d77c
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
#original file addr: 0x1d797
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
#original file addr: 0x1d7bc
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
#original file addr: 0x1d7fc
    set_current_function("sound_get_voice_language")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

#Instructions sound_get_voice_language

    Command("Cmd_unknown_06_2D", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d805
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
#original file addr: 0x1d839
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
#original file addr: 0x1d84f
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
#original file addr: 0x1d874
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
#original file addr: 0x1d89e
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
#original file addr: 0x1d8b4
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
#original file addr: 0x1d8d4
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
#original file addr: 0x1d8f9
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
#original file addr: 0x1d923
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
#original file addr: 0x1d939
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
#original file addr: 0x1d946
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
#original file addr: 0x1d95c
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
#original file addr: 0x1d972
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
#original file addr: 0x1d97f
    set_current_function("CROSS_FADE")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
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
#original file addr: 0x1d9bf
    set_current_function("DOF_ON")
    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 132,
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
#original file addr: 0x1da6d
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
#original file addr: 0x1daa3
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
#original file addr: 0x1dad9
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
#original file addr: 0x1ea62
    set_current_function("CHR_SHOW")
    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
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
#original file addr: 0x1eaa1
    set_current_function("CHR_ERASE")
    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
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
#original file addr: 0x1eae0
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1eb22
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 144,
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
	id = 125,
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
#original file addr: 0x1ec33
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
#original file addr: 0x1ecc2
    set_current_function("QuestEnd")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnQuestEnd', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestEnd

    CallFunctionFromAnotherScript("system", "OnQuestEnd", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ece1
    set_current_function("QuestBattleResult")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.BattleQuestResult', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QuestBattleResult

    CallFunctionFromAnotherScript("system", "BattleQuestResult", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ed00
    set_current_function("Init")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5590_0', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d5590', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_45", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5590_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)

    Label("Loc_45")

    CallFunction("map_load_npc_table", ['t_npc_d5590'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ed5e
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(101), UNDEF(0x0), INT(2884), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("map_set_heal_obj", ['HealObj00', INT(101), INT(2884), INT(0)])

    Label("Loc_46")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1edb9
    set_current_function("SB_05G_02_00_ULRICA_KOTODAMA")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5499999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5499999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(-3), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5499999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5499999523162842), UNDEF(0x0)],
    )

#Instructions SB_05G_02_00_ULRICA_KOTODAMA


    Label("Loc_48")

    JumpWhenFalse("Loc_47", INT(1))
    CallFunction("chr_look_dir", [INT(182), INT(-4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_roll", [INT(182), INT(3), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5499999523162842)])
    CallFunction("chr_look_dir", [INT(182), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_roll", [INT(182), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5499999523162842)])
    CallFunction("chr_look_dir", [INT(182), INT(-4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_roll", [INT(182), INT(-3), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5499999523162842)])
    CallFunction("chr_look_dir", [INT(182), INT(0), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_roll", [INT(182), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.5499999523162842)])
    JUMP('Loc_48')

    Label("Loc_47")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ef46
    set_current_function("SB_05G_02_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2042), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(0.7039999961853027), UNDEF(0x0), FLOAT(-24.93499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5199995040893555), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.631999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__050', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/ev3chapter03c__62', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/ev3grim__040', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[1,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62998), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62998), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(62999), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62999), UNDEF(0x0), FLOAT(10000.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-12.167999267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.027999877929688), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.952999114990234), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.342998504638672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-7.576000213623047), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-7.375999450683594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-8.967998504638672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-9.42599868774414), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.440998077392578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.579998016357422), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.74899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-8.966999053955078), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-9.092998504638672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-7.472999572753906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-11.514999389648438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.459999084472656), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.453998565673828), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.187000274658203), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.447998046875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.642000198364258), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.677999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-8.54800033569336), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-9.29800033569336), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1939992904663086), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-7.690999984741211), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), FLOAT(1.4549999237060547), UNDEF(0x0), FLOAT(8.765998840332031), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(19.833999633789062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-36.308990478515625), UNDEF(0x0), FLOAT(204.97900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(19), UNDEF(0x0)],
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
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.756999969482422), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35590), UNDEF(0x0)],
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
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(510), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M[2]#B_0><K>', UNDEF(0x0), "(Huh...? What's this I'm picking up on...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0><K>', UNDEF(0x0), '(Did the Genesis do a rewind...?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Nah. If I had to guess...)', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41295), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-14.062000274658203), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-12.467998504638672), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-13.345996856689453), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-13.397998809814453), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.687999725341797), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.20199966430664), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-11.669998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-12.189998626708984), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.161998748779297), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.04800033569336), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.74899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.111000061035156), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-12.291000366210938), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-10.731998443603516), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-13.626998901367188), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-13.09499740600586), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-12.895000457763672), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-13.702999114990234), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-13.302997589111328), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.729000091552734), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.677999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-11.762996673583984), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-13.361000061035156), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-11.898998260498047), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1939992904663086), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-11.104000091552734), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.040999993681907654), UNDEF(0x0), FLOAT(1.2189998626708984), UNDEF(0x0), FLOAT(-14.027999877929688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.279998779296875), UNDEF(0x0), FLOAT(20.959999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5639991760253906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0269994735717773), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35590), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35590), UNDEF(0x0)],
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
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.04500000178813934), UNDEF(0x0), FLOAT(1.2960000038146973), UNDEF(0x0), FLOAT(-30.029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.520000457763672), UNDEF(0x0), FLOAT(156.91998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6539993286132812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0><K>', UNDEF(0x0), 'A broadcast drone?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_0#B_0><KR>', UNDEF(0x0), 'Hah. We know what that means!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.251998901367188), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.304000854492188), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.593994140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.107994079589844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.57599639892578), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.09600067138672), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.06800079345703), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.953994750976562), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.74899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.016998291015625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.196998596191406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.63800048828125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.532997131347656), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.000999450683594), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.592994689941406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.608993530273438), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.208999633789062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.634994506835938), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.677999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.66899871826172), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.495994567871094), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.80500030517578), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1939992904663086), UNDEF(0x0), FLOAT(0.07499998807907104), UNDEF(0x0), FLOAT(-19.009994506835938), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07699999213218689), UNDEF(0x0), FLOAT(1.3469996452331543), UNDEF(0x0), FLOAT(-29.85399627685547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.559999465942383), UNDEF(0x0), FLOAT(7.399999618530273), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.109999656677246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.3259999752044678), UNDEF(0x0), FLOAT(1.3429999351501465), UNDEF(0x0), FLOAT(-29.821998596191406), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40849), UNDEF(0x0), '<C1>Hmm... How to play this...?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'Hey, you.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(230.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(1.365999698638916), UNDEF(0x0), FLOAT(-29.917999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.879997253417969), UNDEF(0x0), FLOAT(154.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.251998901367188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.304000854492188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.593994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.107994079589844), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.57599639892578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.09600067138672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.06800079345703), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.953994750976562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.74899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.016998291015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.196998596191406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.63800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.532997131347656), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.000999450683594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.592994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.608993530273438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.208999633789062), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.634994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.677999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.66899871826172), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.495994567871094), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.80500030517578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1939992904663086), UNDEF(0x0), FLOAT(0.07499998807907104), UNDEF(0x0), FLOAT(-19.009994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40850), UNDEF(0x0), "<C1>Whoa, you're here already. Wait, is your squad even", UNDEF(0x0), INT(10), UNDEF(0x0), 'bigger now?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.028999999165534973), UNDEF(0x0), FLOAT(2.0239992141723633), UNDEF(0x0), FLOAT(-29.988998413085938), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.079998016357422), UNDEF(0x0), FLOAT(166.8800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.054999351501465), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41521), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'TestMonitorEffectMekakushi_B', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait2', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.15799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.251998901367188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.304000854492188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.593994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.107994079589844), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.57599639892578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.09600067138672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.06800079345703), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.953994750976562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(2.74899959564209), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.016998291015625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(3.9589996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.196998596191406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.63800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.532997131347656), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.000999450683594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.592994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.608993530273438), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.208999633789062), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.634994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.677999496459961), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.66899871826172), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.495994567871094), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.80500030517578), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(3.1939992904663086), UNDEF(0x0), FLOAT(0.07499998807907104), UNDEF(0x0), FLOAT(-19.009994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.1259994506835938), UNDEF(0x0), FLOAT(1.613999843597412), UNDEF(0x0), FLOAT(-20.772994995117188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0799999237060547), UNDEF(0x0), FLOAT(5.239999771118164), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9800000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.2209997177124023), UNDEF(0x0), FLOAT(1.610999584197998), UNDEF(0x0), FLOAT(-20.764999389648438), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(4.119998931884766), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Mystery Gal', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_E#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40851), UNDEF(0x0), '<C1>A heroic, fist-slinging zaddy bear, plus the GOATed', UNDEF(0x0), INT(10), UNDEF(0x0), 'soldier everyone gasses up?! I. Am. Shooketh!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.59999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.599998474121094), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8480000495910645), UNDEF(0x0), FLOAT(1.372999668121338), UNDEF(0x0), FLOAT(-18.68199920654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.239999771118164), UNDEF(0x0), FLOAT(-12.319999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1609997749328613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.799999237060547), UNDEF(0x0), FLOAT(-18.759994506835938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40852), UNDEF(0x0), "<C1>And OMG, is that Yin?! I've been waiting", UNDEF(0x0), INT(10), UNDEF(0x0), "five-EVER for this! You're just TOO precious for", UNDEF(0x0), INT(10), UNDEF(0x0), 'this world!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.19999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.09999942779541), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.602999687194824), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(-18.735000610351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3199996948242188), UNDEF(0x0), FLOAT(50.31999206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.169999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6389999389648438), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(-18.691993713378906), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_7#G[4]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40853), UNDEF(0x0), "<C1>And if it isn't my never-was colleague, the Angel of", UNDEF(0x0), INT(10), UNDEF(0x0), "Slaughter! Or 'Slay-ngel'? Like, no hate, but doesn't it", UNDEF(0x0), INT(10), UNDEF(0x0), 'blow being such a goody-goody all the time?!', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), "Dial down the energy a bit, greenhorn. And don't", UNDEF(0x0), INT(10), UNDEF(0x0), 'ever call me that again, if you please.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2539997100830078), UNDEF(0x0), FLOAT(1.169999599456787), UNDEF(0x0), FLOAT(-19.121994018554688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.479999542236328), UNDEF(0x0), FLOAT(31.040000915527344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.381999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(5), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "I'm...at a loss for words.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "Don't stress your brain over it, Rixia. She's one", UNDEF(0x0), INT(10), UNDEF(0x0), 'cultural divide AND generation gap away.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.434999465942383), UNDEF(0x0), FLOAT(1.6299996376037598), UNDEF(0x0), FLOAT(-19.93999481201172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.319999694824219), UNDEF(0x0), FLOAT(-59.59999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.690999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "A 'zaddy' bear...? Is that supposed to be like 'daddy", UNDEF(0x0), INT(10), UNDEF(0x0), "bear'? 'Daddy,' huh...", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E[998[autoE8]]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E[998[autoE8]]#M_A#B_0>', UNDEF(0x0), "That's what you're hung up on?", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_8#M_0#B_0><K>', UNDEF(0x0), "Guess Zin's finally hit that midlife crisis age.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.328000068664551), UNDEF(0x0), FLOAT(1.6069998741149902), UNDEF(0x0), FLOAT(-21.52899932861328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.079998016357422), UNDEF(0x0), FLOAT(14.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.120999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(149), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "By 'GOATed soldier'...does she refer to me?", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(149), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(165), UNDEF(0x0), '<#E_8#M_0#B_0><KR>', UNDEF(0x0), '<C1>Seems that way. Though her netspeak does make it a', UNDEF(0x0), INT(10), UNDEF(0x0), "li'l feather rufflin'.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_0#B_0><K>', UNDEF(0x0), "Yeah, I get'cha. From my experience, modern slang", UNDEF(0x0), INT(10), UNDEF(0x0), 'can really hit certain people the wrong way.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4989995956420898), UNDEF(0x0), FLOAT(1.3220000267028809), UNDEF(0x0), FLOAT(-21.169998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.0), UNDEF(0x0), FLOAT(-62.03999328613281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8739995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M[2]#B_0>', UNDEF(0x0), "Hmm?<w550> Anyway, don't change the subject, mystery", UNDEF(0x0), INT(10), UNDEF(0x0), 'gal!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_0#G[77771]#M[2222[autoM2]]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), 'Your actual colleagues were posted in the Fourth', UNDEF(0x0), INT(10), UNDEF(0x0), 'Domain. That make this the one where you finally', UNDEF(0x0), INT(10), UNDEF(0x0), 'introduce yourself?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0059999991208314896), UNDEF(0x0), FLOAT(2.1419992446899414), UNDEF(0x0), FLOAT(-30.02899932861328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.479999542236328), UNDEF(0x0), FLOAT(-169.0799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.863999366760254), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.759998321533203), UNDEF(0x0), FLOAT(-163.8800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(2.2109994888305664), UNDEF(0x0), FLOAT(-29.999000549316406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40854), UNDEF(0x0), '<C1>Oh, yeah. I really am almost up, huh? Like, when I', UNDEF(0x0), INT(10), UNDEF(0x0), "tell you my body's been ready—oh, but not, like, in a", UNDEF(0x0), INT(10), UNDEF(0x0), 'sussy way or anything.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianFTeburi', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40855), UNDEF(0x0), "<C1>Didn't have much choice, tho. TBH, when Unc pings", UNDEF(0x0), INT(10), UNDEF(0x0), 'me up for a solid, I gotta roll with it, YKWIM?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9599997997283936), UNDEF(0x0), FLOAT(1.3680000305175781), UNDEF(0x0), FLOAT(-19.990997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5999999046325684), UNDEF(0x0), FLOAT(61.67999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.365999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(19), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), "'Unc'...?!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "I-If she's not referring to Van this time, then...", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.15199995040893555), UNDEF(0x0), FLOAT(1.6629996299743652), UNDEF(0x0), FLOAT(-18.203994750976562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.15999984741211), UNDEF(0x0), FLOAT(16.479995727539062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9079999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0739998817443848), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'Could it be...the Thousand Oathbreaker?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniHamakiSmokeEff', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), 'Smoky Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40856), UNDEF(0x0), 'Give the man a prize. ❤', UNDEF(0x0), INT(10), UNDEF(0x0), "Couldn't let you miss me for too long, now could I? ♪", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7799997329711914), UNDEF(0x0), FLOAT(0.7889997959136963), UNDEF(0x0), FLOAT(-20.90599822998047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7599999904632568), UNDEF(0x0), FLOAT(-42.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.008995056152344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.40899658203125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(17.30199432373047), UNDEF(0x0), FLOAT(1.4019999504089355), UNDEF(0x0), FLOAT(-35.933990478515625), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(15.73699951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-36.149993896484375), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.645000457763672), UNDEF(0x0), FLOAT(0.6779999732971191), UNDEF(0x0), FLOAT(-33.54998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.679999828338623), UNDEF(0x0), FLOAT(125.79998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.356998443603516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.777000427246094), UNDEF(0x0), FLOAT(1.6640000343322754), UNDEF(0x0), FLOAT(-31.98999786376953), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.279998779296875), UNDEF(0x0), FLOAT(120.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5789999961853027), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(12.288997650146484), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-34.53399658203125), UNDEF(0x0), FLOAT(314.8519287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(9.76199722290039), UNDEF(0x0), FLOAT(0.08799999952316284), UNDEF(0x0), FLOAT(-32.019989013671875), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.73699951171875), UNDEF(0x0), FLOAT(1.75600004196167), UNDEF(0x0), FLOAT(-32.037994384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.639999389648438), UNDEF(0x0), FLOAT(158.15997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0520000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.71099853515625), UNDEF(0x0), FLOAT(1.7549996376037598), UNDEF(0x0), FLOAT(-32.04899597167969), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c0118', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20999997854232788), UNDEF(0x0), FLOAT(1.5109996795654297), UNDEF(0x0), FLOAT(-21.68799591064453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.119998931884766), UNDEF(0x0), FLOAT(-48.87998962402344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.495999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Harwood... So it IS you.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "I'd been wondering why you didn't show your face", UNDEF(0x0), INT(10), UNDEF(0x0), "during Campanella's declaration...", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(537), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0599999874830246), UNDEF(0x0), FLOAT(1.5850000381469727), UNDEF(0x0), FLOAT(-30.194000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.920000076293945), UNDEF(0x0), FLOAT(101.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.428999900817871), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.046999990940093994), UNDEF(0x0), FLOAT(1.5839996337890625), UNDEF(0x0), FLOAT(-30.285995483398438), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.840000152587891), UNDEF(0x0), FLOAT(97.67999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(-2.3339996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-33.082000732421875), UNDEF(0x0), FLOAT(39.9429931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(2.2729997634887695), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-30.487998962402344), UNDEF(0x0), FLOAT(274.7799072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-30.297996520996094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40857), UNDEF(0x0), 'Heh heh. Circumstances this time around let me shift', UNDEF(0x0), INT(10), UNDEF(0x0), 'operations to a different front from the get-go.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40858), UNDEF(0x0), 'Campanella handles matters on the surface, Novartis', UNDEF(0x0), INT(10), UNDEF(0x0), 'behind the scenes, and me? I was planning to piss on', UNDEF(0x0), INT(10), UNDEF(0x0), 'off out of the picture.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.06499999761581421), UNDEF(0x0), FLOAT(1.6440000534057617), UNDEF(0x0), FLOAT(-30.272994995117188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.680000305175781), UNDEF(0x0), FLOAT(-151.91998291015625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.054999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.05399999022483826), UNDEF(0x0), FLOAT(1.6289997100830078), UNDEF(0x0), FLOAT(-30.281997680664062), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.759998321533203), UNDEF(0x0), FLOAT(-154.79998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2339997291564941), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(5), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0599999874830246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.0889997482299805), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.251998901367188), UNDEF(0x0), FLOAT(175.82000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.937999963760376), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.304000854492188), UNDEF(0x0), FLOAT(185.9949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.6529998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.593994140625), UNDEF(0x0), FLOAT(172.82098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.107994079589844), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.8669998645782471), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.57599639892578), UNDEF(0x0), FLOAT(175.16094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.9270000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.09600067138672), UNDEF(0x0), FLOAT(168.4969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.06800079345703), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.419999599456787), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.953994750976562), UNDEF(0x0), FLOAT(187.125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(3.0190000534057617), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0989990234375), UNDEF(0x0), FLOAT(196.93499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(4.395999908447266), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.355995178222656), UNDEF(0x0), FLOAT(200.04296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.689999580383301), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.63800048828125), UNDEF(0x0), FLOAT(167.468994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-4.163000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.532997131347656), UNDEF(0x0), FLOAT(155.4949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-5.125999450683594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.000999450683594), UNDEF(0x0), FLOAT(149.72998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-3.109999656677246), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.592994689941406), UNDEF(0x0), FLOAT(167.01300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(3.380000114440918), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.608993530273438), UNDEF(0x0), FLOAT(198.66497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.208999633789062), UNDEF(0x0), FLOAT(190.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(1.8420000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.634994506835938), UNDEF(0x0), FLOAT(187.50994873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-3.8319997787475586), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.7239990234375), UNDEF(0x0), FLOAT(160.14599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3940000534057617), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.495994567871094), UNDEF(0x0), FLOAT(164.02294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-4.659999847412109), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.80500030517578), UNDEF(0x0), FLOAT(155.0050048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(2.739999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.938995361328125), UNDEF(0x0), FLOAT(189.97796630859375), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#L_7#G[0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40859), UNDEF(0x0), 'But then what turns up? Some cheap knockoff of the', UNDEF(0x0), INT(10), UNDEF(0x0), "D∴G cult, replicas of a certain professor's legacy...", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#L_7#G[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40860), UNDEF(0x0), '...and the cherry on top: some hotshot masked', UNDEF(0x0), INT(10), UNDEF(0x0), 'menaces who managed to wrap Ixs around their little', UNDEF(0x0), INT(10), UNDEF(0x0), 'fingers.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.940999984741211), UNDEF(0x0), FLOAT(1.36899995803833), UNDEF(0x0), FLOAT(-21.05699920654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.0), UNDEF(0x0), FLOAT(3.59999942779541), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.677000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.108999252319336), UNDEF(0x0), FLOAT(1.363999843597412), UNDEF(0x0), FLOAT(-21.066993713378906), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40861), UNDEF(0x0), 'Since matters elsewhere are just as utterly eventful,', UNDEF(0x0), INT(10), UNDEF(0x0), "I figured I'd get in on the action and start meddling", UNDEF(0x0), INT(10), UNDEF(0x0), 'here.', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.7309999465942383), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-21.166000366210938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.479999542236328), UNDEF(0x0), FLOAT(32.239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.989999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.807999610900879), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-21.11699676513672), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), 'Oh, great... So this is the asswipe McBurn', UNDEF(0x0), INT(10), UNDEF(0x0), 'mentioned.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "Ouroboros' Fourth Anguis: the Oathbreaker... They", UNDEF(0x0), INT(10), UNDEF(0x0), "say he's as wicked as he is troublesome, but by the", UNDEF(0x0), INT(10), UNDEF(0x0), "looks of it, that's putting it lightly.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3169994354248047), UNDEF(0x0), FLOAT(1.5969996452331543), UNDEF(0x0), FLOAT(-21.613998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.386999130249023), UNDEF(0x0), FLOAT(-8.288997650146484), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0419998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.746999740600586), UNDEF(0x0), FLOAT(-1.6089997291564941), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "The guy's the lowest of the low, sure. But still, how", UNDEF(0x0), INT(10), UNDEF(0x0), "tough of a 'guardian' can he really make against our", UNDEF(0x0), INT(10), UNDEF(0x0), 'lineup?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40862), UNDEF(0x0), "Feels like forever since you and I last met, doesn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[P]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40863), UNDEF(0x0), 'These aging bones have never been much for', UNDEF(0x0), INT(10), UNDEF(0x0), 'fighting. Gonna have to lean on my home-court', UNDEF(0x0), INT(10), UNDEF(0x0), 'advantage and cheat a bit. ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.17100000381469727), UNDEF(0x0), FLOAT(1.6419997215270996), UNDEF(0x0), FLOAT(-30.313995361328125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.572999954223633), UNDEF(0x0), FLOAT(-144.40899658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.120999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.22599995136260986), UNDEF(0x0), FLOAT(1.6429996490478516), UNDEF(0x0), FLOAT(-30.27399444580078), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#L_0#G[2]#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40864), UNDEF(0x0), "The floor's all yours, Ulrika. ❤", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[5,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L[7#200w1]#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40865), UNDEF(0x0), '<C1>Uh, way to jack my name reveal! Oh, whatevs!', UNDEF(0x0), INT(10), UNDEF(0x0), "I'll give you a pass, just this once!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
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
	array2 = [INT(191), UNDEF(0x0), '#L[1,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(8.892997741699219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3379993438720703), UNDEF(0x0), FLOAT(2.0979995727539062), UNDEF(0x0), FLOAT(-33.114990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.73299789428711), UNDEF(0x0), FLOAT(160.470947265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.187999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.73299789428711), UNDEF(0x0), FLOAT(169.59100341796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), 'SB_05G_02_00_ULRICA_KOTODAMA', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40866), UNDEF(0x0), '<C1>Girls and boys, <C5>come out</C> to play ♪', UNDEF(0x0), INT(10), UNDEF(0x0), 'The <C5>moon</C> doth shine as bright as day ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.346999168395996), UNDEF(0x0), FLOAT(2.168999671936035), UNDEF(0x0), FLOAT(-33.10398864746094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.652999877929688), UNDEF(0x0), FLOAT(-169.68896484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.815999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.594999313354492), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40867), UNDEF(0x0), "<C1>A-<C5>one</C>, <w650>and a-<C5>two</C>, <w650>and a-<C5>three</C> times' the charm! ♪", UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00430', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L_0#G[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.385000228881836), UNDEF(0x0), FLOAT(1.751999855041504), UNDEF(0x0), FLOAT(-20.432998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4419994354248047), UNDEF(0x0), FLOAT(1.5039997100830078), UNDEF(0x0), FLOAT(-21.341995239257812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.3769989013671875), UNDEF(0x0), FLOAT(1.369999885559082), UNDEF(0x0), FLOAT(-20.42499542236328), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(4.031000137329102), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-25.30199432373047), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.203000068664551), UNDEF(0x0), FLOAT(2.096999168395996), UNDEF(0x0), FLOAT(-21.225997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6399993896484375), UNDEF(0x0), FLOAT(1.1989998817443848), UNDEF(0x0), FLOAT(-22.64899444580078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1989994049072266), UNDEF(0x0), FLOAT(1.61899995803833), UNDEF(0x0), FLOAT(-21.22699737548828), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(24), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#L_7#G[1]#M_2#B_0>', UNDEF(0x0), 'What...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(1.1710000038146973), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-26.47899627685547), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.108999252319336), UNDEF(0x0), FLOAT(1.9439997673034668), UNDEF(0x0), FLOAT(-20.624000549316406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.8319997787475586), UNDEF(0x0), FLOAT(1.2719998359680176), UNDEF(0x0), FLOAT(-22.003997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.0909996032714844), UNDEF(0x0), FLOAT(1.5969996452331543), UNDEF(0x0), FLOAT(-20.633995056152344), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Wha...!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-2.6469993591308594), UNDEF(0x0), FLOAT(0.0949999988079071), UNDEF(0x0), FLOAT(-26.207000732421875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.097999572753906), UNDEF(0x0), FLOAT(1.682999610900879), UNDEF(0x0), FLOAT(-21.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.104999542236328), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0), FLOAT(-21.849998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.111000061035156), UNDEF(0x0), FLOAT(1.309000015258789), UNDEF(0x0), FLOAT(-21.01599884033203), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-3.7100000381469727), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-25.333999633789062), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0599999874830246), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0), FLOAT(-20.402000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.937999963760376), UNDEF(0x0), FLOAT(1.4539999961853027), UNDEF(0x0), FLOAT(-21.350997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07199999690055847), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), FLOAT(-20.415000915527344), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), 'Huh...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.2669997215270996), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-24.45599365234375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9670000076293945), UNDEF(0x0), FLOAT(1.941999912261963), UNDEF(0x0), FLOAT(-21.320999145507812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7649998664855957), UNDEF(0x0), FLOAT(1.1889996528625488), UNDEF(0x0), FLOAT(-22.449996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9659998416900635), UNDEF(0x0), FLOAT(1.5260000228881836), UNDEF(0x0), FLOAT(-21.321998596191406), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'What the—?!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.6269998550415039), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-24.268997192382812), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5949997901916504), UNDEF(0x0), FLOAT(1.7879996299743652), UNDEF(0x0), FLOAT(-18.62799835205078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.1999998092651367), UNDEF(0x0), FLOAT(1.5309996604919434), UNDEF(0x0), FLOAT(-19.792999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5969996452331543), UNDEF(0x0), FLOAT(1.4059996604919434), UNDEF(0x0), FLOAT(-18.626998901367188), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), 'Huh?!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-1.0829997062683105), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-23.815994262695312), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.625), UNDEF(0x0), FLOAT(1.810999870300293), UNDEF(0x0), FLOAT(-19.071998596191406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0179996490478516), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(-20.388999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6059999465942383), UNDEF(0x0), FLOAT(1.4229998588562012), UNDEF(0x0), FLOAT(-19.076995849609375), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), "You've gotta be kid—", UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5659999847412109), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-23.977996826171875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4079999923706055), UNDEF(0x0), FLOAT(1.8789997100830078), UNDEF(0x0), FLOAT(-20.016998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4950000047683716), UNDEF(0x0), FLOAT(1.182999610900879), UNDEF(0x0), FLOAT(-21.02399444580078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(1.4670000076293945), UNDEF(0x0), FLOAT(-20.009994506835938), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'I let my guard do—', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(1.6079998016357422), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-22.412994384765625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.6649999618530273), UNDEF(0x0), FLOAT(1.7539997100830078), UNDEF(0x0), FLOAT(-18.694000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.7769999504089355), UNDEF(0x0), FLOAT(1.2109999656677246), UNDEF(0x0), FLOAT(-19.768997192382812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.678999900817871), UNDEF(0x0), FLOAT(1.3919997215270996), UNDEF(0x0), FLOAT(-18.704994201660156), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41576), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Head', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), 'Rats...!', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E[#50sA]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.9130001068115234), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-23.88599395751953), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(4194304), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12899994850158691), UNDEF(0x0), FLOAT(1.2829999923706055), UNDEF(0x0), FLOAT(-29.467994689941406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.892997741699219), UNDEF(0x0), FLOAT(167.71099853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.98799991607666), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.664999008178711), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#L_7#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#L_7#G[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#L_0#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[A]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[A]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.0029997825622559), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-29.35199737548828), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.8689999580383301), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-29.225997924804688), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0><KR>', UNDEF(0x0), 'Nadia?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0><KR>', UNDEF(0x0), 'Rufus!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><K>', UNDEF(0x0), 'Crow...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><K>', UNDEF(0x0), 'Altina...!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0><KR>', UNDEF(0x0), 'Agnès?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0><KR>', UNDEF(0x0), 'Agnès?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0><KR>', UNDEF(0x0), 'Aaron?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><KR>', UNDEF(0x0), 'Mr. Salision...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#L_7#G[3]#M_6#B_0><KR>', UNDEF(0x0), 'Judith?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><KR>', UNDEF(0x0), 'Elaine?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><K>', UNDEF(0x0), 'And Elaine, too...!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0><KR>', UNDEF(0x0), 'Renne?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0><KR>', UNDEF(0x0), 'And Renne, too...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3799996376037598), UNDEF(0x0), FLOAT(1.5299997329711914), UNDEF(0x0), FLOAT(-20.104995727539062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.106998443603516), UNDEF(0x0), FLOAT(27.791000366210938), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7100000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9069995880126953), UNDEF(0x0), FLOAT(1.5319995880126953), UNDEF(0x0), FLOAT(-20.56299591064453), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.906999588012695), UNDEF(0x0), FLOAT(21.15099334716797), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.121999740600586), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_7#G[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40868), UNDEF(0x0), 'How careless of us... To think her ability is capable of', UNDEF(0x0), INT(10), UNDEF(0x0), 'such a feat!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.356999397277832), UNDEF(0x0), FLOAT(2.2039995193481445), UNDEF(0x0), FLOAT(-33.08399963378906), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(149), UNDEF(0x0), '<#L[114]#G[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40869), UNDEF(0x0), "That's cause enough to revise our evaluation of her.", UNDEF(0x0), INT(10), UNDEF(0x0), "No. XVIII's threat level is hereby upgraded to SS.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[5,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(1.0209999084472656), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40870), UNDEF(0x0), "<C1>Wait, Marduk's putting me on blast?! Certified", UNDEF(0x0), INT(10), UNDEF(0x0), 'pleading emoji moment, and not even in the funny', UNDEF(0x0), INT(10), UNDEF(0x0), 'way!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.33199989795684814), UNDEF(0x0), FLOAT(1.5869998931884766), UNDEF(0x0), FLOAT(-30.37299346923828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.252998352050781), UNDEF(0x0), FLOAT(-159.24896240234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8379998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.24199998378753662), UNDEF(0x0), FLOAT(1.5899996757507324), UNDEF(0x0), FLOAT(-30.406997680664062), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.682999610900879), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-28.919998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.6469998359680176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.902000427246094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[P#200w0]#M_0#B[0#200w7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40871), UNDEF(0x0), 'Haha. Nothing more lucrative than boosting your', UNDEF(0x0), INT(10), UNDEF(0x0), 'engagement with the flames of controversy, no? ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[6,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(38.97099304199219), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[I]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40872), UNDEF(0x0), '<C1>Bruh. I am NOT rage-baiting here!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniHamakiSmokeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.007999997586011887), UNDEF(0x0), FLOAT(1.2239999771118164), UNDEF(0x0), FLOAT(-30.243995666503906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.252998352050781), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.201000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.011999998241662979), UNDEF(0x0), FLOAT(1.0980000495910645), UNDEF(0x0), FLOAT(-30.25499725341797), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.092998504638672), UNDEF(0x0), FLOAT(179.79998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.974998474121094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6429998874664307), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4789996147155762), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.936996459960938), UNDEF(0x0), FLOAT(175.82000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.5819997787475586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.253997802734375), UNDEF(0x0), FLOAT(185.9949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-2.0099992752075195), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.11199951171875), UNDEF(0x0), FLOAT(172.82098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.08399999141693115), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-17.41699981689453), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.9619998931884766), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.18999481201172), UNDEF(0x0), FLOAT(175.16094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-2.7880001068115234), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.95299530029297), UNDEF(0x0), FLOAT(168.4969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.3249998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.27899932861328), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.370999336242676), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.237998962402344), UNDEF(0x0), FLOAT(187.125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(5.160999298095703), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-19.388999938964844), UNDEF(0x0), FLOAT(196.93499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(7.236000061035156), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.03399658203125), UNDEF(0x0), FLOAT(200.04296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-4.004999160766602), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.37299346923828), UNDEF(0x0), FLOAT(167.468994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.422998428344727), UNDEF(0x0), FLOAT(0.06899997591972351), UNDEF(0x0), FLOAT(-22.43199920654297), UNDEF(0x0), FLOAT(155.4949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-8.143997192382812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-22.05500030517578), UNDEF(0x0), FLOAT(149.72998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-4.977998733520508), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.798995971679688), UNDEF(0x0), FLOAT(167.01300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(5.649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.718994140625), UNDEF(0x0), FLOAT(198.66497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(4.065999984741211), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.643997192382812), UNDEF(0x0), FLOAT(190.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(3.5769996643066406), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-18.416000366210938), UNDEF(0x0), FLOAT(191.24896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-6.361000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.95800018310547), UNDEF(0x0), FLOAT(160.14599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-3.7129993438720703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.850997924804688), UNDEF(0x0), FLOAT(164.02294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-8.027000427246094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.063995361328125), UNDEF(0x0), FLOAT(155.0050048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(4.618999481201172), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-17.62299346923828), UNDEF(0x0), FLOAT(189.97796630859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-1.682999610900879), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-28.919998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.6469998359680176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-28.902000427246094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40873), UNDEF(0x0), 'With that, we have our guardians of the Grim', UNDEF(0x0), INT(10), UNDEF(0x0), "Garten's Fifth Domain. The time has come to", UNDEF(0x0), INT(10), UNDEF(0x0), 'let the games begin!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.6579999923706055), UNDEF(0x0), FLOAT(-30.305999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0669994354248047), UNDEF(0x0), FLOAT(-179.8800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9240000247955322), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.146999359130859), UNDEF(0x0), FLOAT(-179.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7849998474121094), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.199996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[7#340w#50sM]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40874), UNDEF(0x0), 'The good professor went out of his way to build this', UNDEF(0x0), INT(10), UNDEF(0x0), 'playpen. What say we have some fun running it into', UNDEF(0x0), INT(10), UNDEF(0x0), 'the ground?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.14099997282028198), UNDEF(0x0), FLOAT(1.1279997825622559), UNDEF(0x0), FLOAT(-22.14299774169922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8929996490478516), UNDEF(0x0), FLOAT(-4.048999786376953), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.035999298095703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.8929996490478516), UNDEF(0x0), FLOAT(-4.048999786376953), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.773998260498047), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(5), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_6#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_6#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[A]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[A]#M_2#B_0#P[1]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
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
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40875), UNDEF(0x0), 'Save your breath, asshole!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40876), UNDEF(0x0), "There's gotta be a limit to her hypnosis!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_6#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40877), UNDEF(0x0), 'Those two are still in there somewhere! We just have', UNDEF(0x0), INT(10), UNDEF(0x0), 'to shake them out of it!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_05G_02_00

    CallFunction("EVENT_BEGIN", [INT(2042)])
    CallFunction("reset_flag", [INT(34950)])
    CallFunction("reset_flag", [INT(34951)])
    CallFunction("reset_flag", [INT(34952)])
    CallFunction("reset_flag", [INT(34953)])
    CallFunction("reset_flag", [INT(34954)])
    CallFunction("reset_flag", [INT(34955)])
    CallFunction("reset_flag", [INT(34956)])
    CallFunction("reset_flag", [INT(34957)])
    CallFunction("reset_flag", [INT(34958)])
    CallFunction("reset_flag", [INT(34959)])
    CallFunction("party_copy", [INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_separate", [LoadVar("VAR_0"), INT(3)])
    AssignVar("VAR_1", UNDEF(0x0))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))

    Label("Loc_51")

    JumpWhenFalse("Loc_49", INT(1))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_50", nonequal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    JUMP('Loc_49')

    Label("Loc_50")

    JUMP('Loc_51')

    Label("Loc_49")

    CallFunction("party_separate", [LoadVar("VAR_1"), INT(3)])
    JumpWhenFalse("Loc_52", or3(equal(LoadVar("VAR_0"), INT(18)), equal(LoadVar("VAR_1"), INT(18))))
    CallFunction("set_flag", [INT(34950)])

    Label("Loc_52")

    JumpWhenFalse("Loc_53", or3(equal(LoadVar("VAR_0"), INT(24)), equal(LoadVar("VAR_1"), INT(24))))
    CallFunction("set_flag", [INT(34951)])

    Label("Loc_53")

    JumpWhenFalse("Loc_54", or3(equal(LoadVar("VAR_0"), INT(22)), equal(LoadVar("VAR_1"), INT(22))))
    CallFunction("set_flag", [INT(34952)])

    Label("Loc_54")

    JumpWhenFalse("Loc_55", or3(equal(LoadVar("VAR_0"), INT(21)), equal(LoadVar("VAR_1"), INT(21))))
    CallFunction("set_flag", [INT(34953)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", or3(equal(LoadVar("VAR_0"), INT(1)), equal(LoadVar("VAR_1"), INT(1))))
    CallFunction("set_flag", [INT(34954)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", or3(equal(LoadVar("VAR_0"), INT(3)), equal(LoadVar("VAR_1"), INT(3))))
    CallFunction("set_flag", [INT(34955)])

    Label("Loc_57")

    JumpWhenFalse("Loc_58", or3(equal(LoadVar("VAR_0"), INT(4)), equal(LoadVar("VAR_1"), INT(4))))
    CallFunction("set_flag", [INT(34956)])

    Label("Loc_58")

    JumpWhenFalse("Loc_59", or3(equal(LoadVar("VAR_0"), INT(10)), equal(LoadVar("VAR_1"), INT(10))))
    CallFunction("set_flag", [INT(34957)])

    Label("Loc_59")

    JumpWhenFalse("Loc_60", or3(equal(LoadVar("VAR_0"), INT(11)), equal(LoadVar("VAR_1"), INT(11))))
    CallFunction("set_flag", [INT(34958)])

    Label("Loc_60")

    JumpWhenFalse("Loc_61", or3(equal(LoadVar("VAR_0"), INT(19)), equal(LoadVar("VAR_1"), INT(19))))
    CallFunction("set_flag", [INT(34959)])

    Label("Loc_61")

    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(0.7039999961853027), FLOAT(-24.93499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.5199995040893555), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.631999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__050', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/ev3chapter03c__62', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/ev3grim__040', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(104), '', '', INT(0)])
    CallFunction("chr_create", [INT(149), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(165), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(149), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(165), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(104), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(165)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#L[1,]#M_0#B_0'])
    CallFunction("CHR_SETARM", [INT(104), INT(0), FLOAT(1.0)])
    CallFunction("chr_is_exist", [INT(62990)])
    JumpWhenFalse("Loc_62", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62990), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_62")

    CallFunction("chr_is_exist", [INT(62991)])
    JumpWhenFalse("Loc_63", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62991), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_63")

    CallFunction("chr_is_exist", [INT(62992)])
    JumpWhenFalse("Loc_64", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62992), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_64")

    CallFunction("chr_is_exist", [INT(62993)])
    JumpWhenFalse("Loc_65", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62993), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_65")

    CallFunction("chr_is_exist", [INT(62994)])
    JumpWhenFalse("Loc_66", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62994), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_66")

    CallFunction("chr_is_exist", [INT(62995)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62995), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_67")

    CallFunction("chr_is_exist", [INT(62996)])
    JumpWhenFalse("Loc_68", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62996), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_68")

    CallFunction("chr_is_exist", [INT(62997)])
    JumpWhenFalse("Loc_69", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62997), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_69")

    CallFunction("chr_is_exist", [INT(62998)])
    JumpWhenFalse("Loc_70", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62998), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_70")

    CallFunction("chr_is_exist", [INT(62999)])
    JumpWhenFalse("Loc_71", LoadResult(0))
    CallFunction("chr_set_pos", [INT(62999), FLOAT(10000.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])

    Label("Loc_71")

    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-12.167999267578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-0.15799999237060547), FLOAT(-0.0), FLOAT(-10.027999877929688), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-10.952999114990234), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-11.342998504638672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-7.576000213623047), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-7.375999450683594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-8.967998504638672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-9.42599868774414), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-8.440998077392578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-9.579998016357422), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(2.74899959564209), FLOAT(0.0), FLOAT(-8.966999053955078), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.9589996337890625), FLOAT(0.0), FLOAT(-9.092998504638672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-7.472999572753906), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-11.514999389648438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-10.459999084472656), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-10.453998565673828), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-11.187000274658203), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-10.447998046875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-7.642000198364258), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-3.677999496459961), FLOAT(-0.0), FLOAT(-8.54800033569336), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-2.3940000534057617), FLOAT(0.0), subtract(FLOAT(-10.301998138427734), INT(1)), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-9.29800033569336), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.1939992904663086), FLOAT(0.0), FLOAT(-7.690999984741211), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(165), FLOAT(-1.5), FLOAT(1.4549999237060547), FLOAT(8.765998840332031), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(104), FLOAT(19.833999633789062), FLOAT(0.0), FLOAT(-36.308990478515625), FLOAT(204.97900390625)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(0.0), FLOAT(0.0), FLOAT(-30.0), FLOAT(180.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(191), INT(0)])
    CallFunction("chr_look_chr", [INT(149), INT(191), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("flag", [INT(32240)])
    JumpWhenFalse("Loc_72", LoadResult(0))
    CallFunction("CHR_ERASE", [INT(0)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("CHR_ERASE", [INT(2)])
    CallFunction("CHR_ERASE", [INT(3)])
    CallFunction("CHR_ERASE", [INT(6)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("CHR_ERASE", [INT(10)])
    CallFunction("CHR_ERASE", [INT(5)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("CHR_ERASE", [INT(19)])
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
    CallFunction("CHR_ERASE", [INT(149)])
    CallFunction("CHR_ERASE", [INT(104)])
    CallFunction("CHR_ERASE", [INT(191)])
    CallFunction("camera_distance", [FLOAT(6.756999969482422), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35590)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(510), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_73", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(0), '<#E_E#M[2]#B_0><K>', '(Hã...? O que é isso que estou captando...?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0><K>', '(O Genesis fez um rewind...?', INT(10), 'Não. Se eu tivesse que chutar...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_73")

    CallFunction("sound_play_se", [INT(41295), FLOAT(-4.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3012), INT(511), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.5), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(511), INT(0), FLOAT(0.0)])
    CallFunction("CHR_SHOW", [INT(0)])
    CallFunction("CHR_SHOW", [INT(1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(19)])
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
    CallFunction("CHR_SHOW", [INT(149)])
    CallFunction("CHR_SHOW", [INT(104)])
    CallFunction("CHR_SHOW", [INT(191)])
    CallFunction("wait", [INT(1)])

    Label("Loc_72")

    CallFunction("chr_move_to", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-14.062000274658203), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-0.15799999237060547), FLOAT(-0.0), FLOAT(-12.467998504638672), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-13.345996856689453), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-13.397998809814453), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-10.687999725341797), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-10.20199966430664), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-11.669998168945312), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-12.189998626708984), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-11.161998748779297), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-12.04800033569336), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(17), FLOAT(2.74899959564209), FLOAT(0.0), FLOAT(-12.111000061035156), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(3.9589996337890625), FLOAT(0.0), FLOAT(-12.291000366210938), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-10.731998443603516), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-13.626998901367188), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-13.09499740600586), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-12.895000457763672), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-13.702999114990234), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-13.302997589111328), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-10.729000091552734), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(-3.677999496459961), FLOAT(-0.0), FLOAT(-11.762996673583984), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(149), FLOAT(-2.3940000534057617), FLOAT(0.0), FLOAT(-13.361000061035156), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-11.898998260498047), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(3.1939992904663086), FLOAT(0.0), FLOAT(-11.104000091552734), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_192"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(0), LoadResult(0)])

    Label("Loc_192")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_193"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(1), LoadResult(0)])

    Label("Loc_193")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_194"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(2), LoadResult(0)])

    Label("Loc_194")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_195"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(3), LoadResult(0)])

    Label("Loc_195")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_196"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(4), LoadResult(0)])

    Label("Loc_196")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_197"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(5), LoadResult(0)])

    Label("Loc_197")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_198"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(6), LoadResult(0)])

    Label("Loc_198")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_199"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(8), LoadResult(0)])

    Label("Loc_199")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_200"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(10), LoadResult(0)])

    Label("Loc_200")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_201"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(11), LoadResult(0)])

    Label("Loc_201")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_202"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(17), LoadResult(0)])

    Label("Loc_202")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_203"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(18), LoadResult(0)])

    Label("Loc_203")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_204"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(19), LoadResult(0)])

    Label("Loc_204")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_205"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(20), LoadResult(0)])

    Label("Loc_205")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_206"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(21), LoadResult(0)])

    Label("Loc_206")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_207"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(22), LoadResult(0)])

    Label("Loc_207")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_208"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(23), LoadResult(0)])

    Label("Loc_208")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_209"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(24), LoadResult(0)])

    Label("Loc_209")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_210"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(62), LoadResult(0)])

    Label("Loc_210")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_211"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(63), LoadResult(0)])

    Label("Loc_211")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_212"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(149), LoadResult(0)])

    Label("Loc_212")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_213"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(169), LoadResult(0)])

    Label("Loc_213")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_214"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(173), LoadResult(0)])

    Label("Loc_214")

    CallFunction("camera_lookat", [FLOAT(-0.040999993681907654), FLOAT(1.2189998626708984), FLOAT(-14.027999877929688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.279998779296875), FLOAT(20.959999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5639991760253906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0269994735717773), INT(5), INT(0), INT(-1)])
    CallFunction("flag", [INT(32240)])
    JumpWhenFalse("Loc_74", LoadResult(0))
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35590)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_75')

    Label("Loc_74")

    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35590)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_75")

    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(24), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.04500000178813934), FLOAT(1.2960000038146973), FLOAT(-30.029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.520000457763672), FLOAT(156.91998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6539993286132812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[1]#M_2#B_0><K>', 'Um drone de transmissão?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_0#B_0><KR>', 'Hah. A gente sabe o que isso significa!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(-0.15799999237060547), FLOAT(-0.0), FLOAT(-20.374000549316406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-21.251998901367188), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-21.304000854492188), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-18.593994140625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-18.107994079589844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-19.57599639892578), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-20.09600067138672), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-19.06800079345703), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-19.953994750976562), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(17), FLOAT(2.74899959564209), FLOAT(0.0), FLOAT(-20.016998291015625), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(3.9589996337890625), FLOAT(0.0), FLOAT(-20.196998596191406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-18.63800048828125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-21.532997131347656), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-21.000999450683594), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-20.592994689941406), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-21.608993530273438), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-21.208999633789062), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-18.634994506835938), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(-3.677999496459961), FLOAT(-0.0), FLOAT(-19.66899871826172), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(149), FLOAT(-2.3940000534057617), FLOAT(-0.0), FLOAT(-21.495994567871094), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-19.80500030517578), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(3.1939992904663086), FLOAT(0.07499998807907104), FLOAT(-19.009994506835938), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_215"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(0), LoadResult(0)])

    Label("Loc_215")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_216"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(1), LoadResult(0)])

    Label("Loc_216")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_217"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(2), LoadResult(0)])

    Label("Loc_217")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_218"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(3), LoadResult(0)])

    Label("Loc_218")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_219"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(4), LoadResult(0)])

    Label("Loc_219")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_220"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(5), LoadResult(0)])

    Label("Loc_220")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_221"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(6), LoadResult(0)])

    Label("Loc_221")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_222"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(8), LoadResult(0)])

    Label("Loc_222")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_223"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(10), LoadResult(0)])

    Label("Loc_223")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_224"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(11), LoadResult(0)])

    Label("Loc_224")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_225"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(17), LoadResult(0)])

    Label("Loc_225")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_226"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(18), LoadResult(0)])

    Label("Loc_226")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_227"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(19), LoadResult(0)])

    Label("Loc_227")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_228"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(20), LoadResult(0)])

    Label("Loc_228")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_229"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(21), LoadResult(0)])

    Label("Loc_229")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_230"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(22), LoadResult(0)])

    Label("Loc_230")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_231"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(23), LoadResult(0)])

    Label("Loc_231")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_232"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(24), LoadResult(0)])

    Label("Loc_232")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_233"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(62), LoadResult(0)])

    Label("Loc_233")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_234"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(63), LoadResult(0)])

    Label("Loc_234")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_235"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(149), LoadResult(0)])

    Label("Loc_235")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_236"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(169), LoadResult(0)])

    Label("Loc_236")

    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_237"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(173), LoadResult(0)])

    Label("Loc_237")

    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-0.07699999213218689), FLOAT(1.3469996452331543), FLOAT(-29.85399627685547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.559999465942383), FLOAT(7.399999618530273), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.109999656677246), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.3259999752044678), FLOAT(1.3429999351501465), FLOAT(-29.821998596191406), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(5.0)])
    CallFunction("chr_set_display_name", [INT(182), 'Voz'])
    Command("Cmd_text_06", [INT(182), '<#E[9]#M_2#B_0>', INT(11), INT(40849), '<C1>Hmm... Como vou jogar isso...?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><KR>', 'Ei, você.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("EMO_BIKKURI", [INT(191), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(191), FLOAT(0.0), FLOAT(230.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(0.0299999937415123), FLOAT(1.365999698638916), FLOAT(-29.917999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.879997253417969), FLOAT(154.3599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9499998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    CallFunction("chr_stop_move", [INT(0), INT(0)])
    CallFunction("chr_stop_move", [INT(1), INT(0)])
    CallFunction("chr_stop_move", [INT(2), INT(0)])
    CallFunction("chr_stop_move", [INT(3), INT(0)])
    CallFunction("chr_stop_move", [INT(6), INT(0)])
    CallFunction("chr_stop_move", [INT(4), INT(0)])
    CallFunction("chr_stop_move", [INT(10), INT(0)])
    CallFunction("chr_stop_move", [INT(5), INT(0)])
    CallFunction("chr_stop_move", [INT(11), INT(0)])
    CallFunction("chr_stop_move", [INT(19), INT(0)])
    CallFunction("chr_stop_move", [INT(20), INT(0)])
    CallFunction("chr_stop_move", [INT(22), INT(0)])
    CallFunction("chr_stop_move", [INT(21), INT(0)])
    CallFunction("chr_stop_move", [INT(63), INT(0)])
    CallFunction("chr_stop_move", [INT(169), INT(0)])
    CallFunction("chr_stop_move", [INT(23), INT(0)])
    CallFunction("chr_stop_move", [INT(17), INT(0)])
    CallFunction("chr_stop_move", [INT(18), INT(0)])
    CallFunction("chr_stop_move", [INT(24), INT(0)])
    CallFunction("chr_stop_move", [INT(173), INT(0)])
    CallFunction("chr_stop_move", [INT(8), INT(0)])
    CallFunction("chr_stop_move", [INT(62), INT(0)])
    CallFunction("chr_stop_move", [INT(149), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-0.15799999237060547), FLOAT(-0.0), FLOAT(-20.374000549316406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-21.251998901367188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-21.304000854492188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-18.593994140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-18.107994079589844), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-19.57599639892578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-20.09600067138672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-19.06800079345703), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-19.953994750976562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(2.74899959564209), FLOAT(0.0), FLOAT(-20.016998291015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.9589996337890625), FLOAT(0.0), FLOAT(-20.196998596191406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-18.63800048828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-21.532997131347656), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-21.000999450683594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-20.592994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-21.608993530273438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-21.208999633789062), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-18.634994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-3.677999496459961), FLOAT(-0.0), FLOAT(-19.66899871826172), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-2.3940000534057617), FLOAT(-0.0), FLOAT(-21.495994567871094), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-19.80500030517578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.1939992904663086), FLOAT(0.07499998807907104), FLOAT(-19.009994506835938), FLOAT(180.0)])
    Command("Cmd_text_06", [INT(182), '<#E_E#M_2#B_0>', INT(11), INT(40850), '<C1>Uou, já estão aqui. Pera, o bonde de vocês tá ainda', INT(10), 'maior agora?!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-0.028999999165534973), FLOAT(2.0239992141723633), FLOAT(-29.988998413085938), FLOAT(1.1999998092651367), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.079998016357422), FLOAT(166.8800048828125), FLOAT(-0.0), FLOAT(1.1999998092651367), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.054999351501465), FLOAT(1.1999998092651367), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41521), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(191), INT(3), 'TestMonitorEffectMekakushi_B'])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-0.15799999237060547), FLOAT(-0.0), FLOAT(-20.374000549316406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-21.251998901367188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-21.304000854492188), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-18.593994140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-18.107994079589844), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-19.57599639892578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-20.09600067138672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-19.06800079345703), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-19.953994750976562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(2.74899959564209), FLOAT(0.0), FLOAT(-20.016998291015625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(3.9589996337890625), FLOAT(0.0), FLOAT(-20.196998596191406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-18.63800048828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-21.532997131347656), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-21.000999450683594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-20.592994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-21.608993530273438), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-21.208999633789062), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-18.634994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-3.677999496459961), FLOAT(-0.0), FLOAT(-19.66899871826172), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-2.3940000534057617), FLOAT(-0.0), FLOAT(-21.495994567871094), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-19.80500030517578), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(3.1939992904663086), FLOAT(0.07499998807907104), FLOAT(-19.009994506835938), FLOAT(180.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(149), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(-2.1259994506835938), FLOAT(1.613999843597412), FLOAT(-20.772994995117188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0799999237060547), FLOAT(5.239999771118164), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9800000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.2209997177124023), FLOAT(1.610999584197998), FLOAT(-20.764999389648438), INT(12), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.0399999618530273), FLOAT(4.119998931884766), FLOAT(-0.0), INT(12), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(182), 'Garota Misteriosa'])
    Command("Cmd_text_06", [INT(182), '<#E_E#M_0#B_0>', INT(11), INT(40851), "<C1>Um ursão 'daddy' heroico porradeiro, mais o soldado", INT(10), 'LENDÁRIO que geral paga pau?! Eu. Tô. Passada!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_76", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(2.59999942779541)])
    JUMP('Loc_77')

    Label("Loc_76")

    CallFunction("wait", [INT(2)])

    Label("Loc_77")

    CallFunction("chr_face", [INT(8), '#E_8#M_2#B_0'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_78", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(5.599998474121094)])
    JUMP('Loc_79')

    Label("Loc_78")

    CallFunction("wait", [INT(3)])

    Label("Loc_79")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(1.8480000495910645), FLOAT(1.372999668121338), FLOAT(-18.68199920654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.239999771118164), FLOAT(-12.319999694824219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1609997749328613), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.799999237060547), FLOAT(-18.759994506835938), FLOAT(-0.0), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), '<#E[G]#M_0#B_0>', INT(11), INT(40852), '<C1>E MEU DEUS, é a Yin?! Eu esperei uma', INT(10), 'eternidade por isso! Você é preciosa DEMAIS pra', INT(10), 'esse mundo!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_80", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(2.299999237060547)])
    JUMP('Loc_81')

    Label("Loc_80")

    CallFunction("wait", [INT(1)])

    Label("Loc_81")

    CallFunction("chr_face", [INT(62), '#E_8#M_2#B_0'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_82", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(6.19999885559082)])
    JUMP('Loc_83')

    Label("Loc_82")

    CallFunction("wait", [FLOAT(3.09999942779541)])

    Label("Loc_83")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-2.602999687194824), FLOAT(1.3889999389648438), FLOAT(-18.735000610351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.3199996948242188), FLOAT(50.31999206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.169999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.6389999389648438), FLOAT(1.3889999389648438), FLOAT(-18.691993713378906), INT(12), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), '<#L_7#G[4]#M_4#B_0>', INT(11), INT(40853), '<C1>E se não é minha colega que nunca foi, o Anjo do', INT(10), "Massacre! Ou 'Arras-anjo'? Tipo, sem ofensa, mas não", INT(10), 'é um saco ser tão perfeitinha o tempo todo?!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_84", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(6.5)])
    JUMP('Loc_85')

    Label("Loc_84")

    CallFunction("wait", [INT(3)])

    Label("Loc_85")

    CallFunction("chr_face", [INT(19), '#E[9]#M_2#B_0'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_86", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(4.5)])
    JUMP('Loc_87')

    Label("Loc_86")

    CallFunction("wait", [FLOAT(3.5)])

    Label("Loc_87")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(19), '<#E_N#M_2#B_0>', 'Baixa um pouco a bola, novata. E não', INT(10), 'me chame disso nunca mais, por favor.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.2539997100830078), FLOAT(1.169999599456787), FLOAT(-19.121994018554688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.479999542236328), FLOAT(31.040000915527344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.381999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(0), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_8#M_2#B_0'])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(62), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(62), '<#E_8#M_A#B_0>', 'Estou... sem palavras.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(10), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_2#B_0>', 'Não esquenta a cabeça com isso, Rixia. Ela tá a uma', INT(10), 'barreira cultural E um conflito de gerações de distância.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.434999465942383), FLOAT(1.6299996376037598), FLOAT(-19.93999481201172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.319999694824219), FLOAT(-59.59999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.690999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(8), '<#E[9]#M_2#B_0>', "Um ursão 'daddy'...? Isso devia ser tipo 'papai", INT(10), "urso'? 'Papai', hã..."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(23), INT(8), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(8), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(8), FLOAT(0.5)])
    CallFunction("chr_face", [INT(169), '#E[998[autoE8]]#M_A#B_0'])
    Command("Cmd_text_06", [INT(63), '<#E[998[autoE8]]#M_A#B_0>', 'É nisso que você tá focado?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_8#M_0#B_0><K>', 'Acho que o Zin finalmente chegou na idade da crise da meia-idade.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.328000068664551), FLOAT(1.6069998741149902), FLOAT(-21.52899932861328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.079998016357422), FLOAT(14.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.120999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(149), '<#E_8#M_2#B_0>', "Por 'soldado lendário'... ela se refere a mim?"])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_0#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(149), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(165), '<#E_8#M_0#B_0><KR>', '<C1>Parece que sim. Embora o internetês dela dê uma', INT(10), 'leve arrepiada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_0#B_0><K>', 'É, te entendo. Pela minha experiência, gírias modernas', INT(10), 'podem pegar muito mal pra certas pessoas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.4989995956420898), FLOAT(1.3220000267028809), FLOAT(-21.169998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.0), FLOAT(-62.03999328613281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8739995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M[2]#B_0>', 'Hmm?<w550> Enfim, não mude de assunto, garota', INT(10), 'misteriosa!'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(2), '#L_0#G[77771]#M[2222[autoM2]]#B_0'])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.3999999761581421)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(22), '<#E_2#M_0#B_0>', 'Seus verdadeiros colegas estavam no Quarto', INT(10), 'Domínio. Isso faz deste aqui o lugar onde você finalmente', INT(10), 'vai se apresentar?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.0059999991208314896), FLOAT(2.1419992446899414), FLOAT(-30.02899932861328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.479999542236328), FLOAT(-169.0799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.863999366760254), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.759998321533203), FLOAT(-163.8800048828125), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_0#M_2#B_0'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvUdegumiEnd'])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(149), FLOAT(-0.007999997586011887), FLOAT(2.2109994888305664), FLOAT(-29.999000549316406), FLOAT(0.5)])
    CallFunction("chr_face", [INT(182), '#E_E#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvSianF'])
    Command("Cmd_text_06", [INT(182), '<#E[9]#M_2#B_0>', INT(11), INT(40854), '<C1>Ah, é. Chegou minha vez, né? Tipo, meu corpo', INT(10), 'tá prontinho—ah, mas não, tipo, de um jeito', INT(10), 'suspeito nem nada.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvSianFTeburi'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_0#B_0>', INT(11), INT(40855), '<C1>Não tive muita escolha, mas. Papo reto, quando o Tio', INT(10), 'me chama pra um favor, eu tenho que colar junto, tlgd?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.9599997997283936), FLOAT(1.3680000305175781), FLOAT(-19.990997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.5999999046325684), FLOAT(61.67999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.365999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_face", [INT(0), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("Cmd_text_06", [INT(11), '<#L_7#G[3]#M_2#B_0>', "'Tio' ...?!"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#L_7#G[4]#M_2#B_0>', 'S-Se ela não tá falando do Van dessa vez, então...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.15199995040893555), FLOAT(1.6629996299743652), FLOAT(-18.203994750976562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.15999984741211), FLOAT(16.479995727539062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9079999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0739998817443848), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_HEAD_AROUND_L", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(5), '<#L_7#G[3]#M_2#B_0>', 'Será que é... o Quebrador de Mil Juramentos?!'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(104), INT(3), 'AniHamakiSmokeEff'])
    CallFunction("chr_set_display_name", [INT(104), 'Voz Fumegante'])
    Command("Cmd_text_06", [INT(104), '<#E_2#M_0#B_0>', INT(11), INT(40856), 'Dê um prêmio pro homem. ❤', INT(10), 'Não podia deixar vocês com saudade por muito tempo, né? ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(104), ''])
    CallFunction("camera_lookat", [FLOAT(3.7799997329711914), FLOAT(0.7889997959136963), FLOAT(-20.90599822998047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7599999904632568), FLOAT(-42.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(22.008995056152344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(22.40899658203125), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(60.0), FLOAT(5.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(149), FLOAT(17.30199432373047), FLOAT(1.4019999504089355), FLOAT(-35.933990478515625), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(104), FLOAT(15.73699951171875), FLOAT(0.0), FLOAT(-36.149993896484375), multiply(FLOAT(1.0), FLOAT(0.9800000190734863)), INT(1), or1(INT(67108864), INT(4194304))])
    CallFunction("EMO_BIKHATE", [INT(0), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(3), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(19), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(20), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(22), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(149), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(63), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(8), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(24), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(11), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(23), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(17), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(18), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("EMO_BIKHATE", [INT(62), INT(0), INT(0), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(11.645000457763672), FLOAT(0.6779999732971191), FLOAT(-33.54998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.679999828338623), FLOAT(125.79998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.356998443603516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.777000427246094), FLOAT(1.6640000343322754), FLOAT(-31.98999786376953), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.279998779296875), FLOAT(120.55999755859375), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5789999961853027), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(104), FLOAT(12.288997650146484), FLOAT(0.0), FLOAT(-34.53399658203125), FLOAT(314.8519287109375)])
    CallFunction("chr_look_chr", [INT(104), INT(0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(104), INT(10), INT(1)])
    CallFunction("chr_look_chr", [INT(0), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(149), INT(104), INT(0)])
    CallFunction("chr_move_to", [INT(104), FLOAT(9.76199722290039), FLOAT(0.08799999952316284), FLOAT(-32.019989013671875), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(67108864)])
    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_238"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(104), LoadResult(0)])

    Label("Loc_238")

    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(9.73699951171875), FLOAT(1.75600004196167), FLOAT(-32.037994384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.639999389648438), FLOAT(158.15997314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0520000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.71099853515625), FLOAT(1.7549996376037598), FLOAT(-32.04899597167969), INT(7), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(182), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c0118', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.20999997854232788), FLOAT(1.5109996795654297), FLOAT(-21.68799591064453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.119998931884766), FLOAT(-48.87998962402344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.495999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Harwood... Então É você.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', 'Eu estava pensando por que você não mostrou as caras', INT(10), 'durante a declaração do Campanella...'])
    CallFunction("wait_prompt", [])
    CallFunction("game_unlock_timely_words", [INT(537)])
    CallFunction("chr_face", [INT(104), '#E[1]#M_0#B_0'])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.0599999874830246), FLOAT(1.5850000381469727), FLOAT(-30.194000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.920000076293945), FLOAT(101.3599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.428999900817871), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.046999990940093994), FLOAT(1.5839996337890625), FLOAT(-30.285995483398438), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.840000152587891), FLOAT(97.67999267578125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(-2.3339996337890625), FLOAT(-0.0), FLOAT(-33.082000732421875), FLOAT(39.9429931640625)])
    CallFunction("chr_set_pos", [INT(104), FLOAT(2.2729997634887695), FLOAT(0.0), FLOAT(-30.487998962402344), FLOAT(274.7799072265625)])
    CallFunction("chr_look_reset", [INT(104), INT(0)])
    CallFunction("chr_move_to", [INT(104), FLOAT(0.0), FLOAT(-0.0), FLOAT(-30.297996520996094), multiply(FLOAT(1.0), FLOAT(0.7999999523162842)), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(104), INT(0), FLOAT(0.19999998807907104)])
    Command("SetAnimation", [INT(104), INT(2), 'AniEvBtlWalk', INT(0)])
    AssignVar("VAR_2", CallerID())
    AssignVar("VAR_3", ReturnAddress("Loc_239"))
    AssignVar("VAR_4", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_5"), INT(104), LoadResult(0)])

    Label("Loc_239")

    CallFunction("chr_reset_dynamic_bone", [INT(104), INT(10), INT(1)])
    Command("Cmd_text_06", [INT(104), '<#E[3]#M_0#B_0>', INT(11), INT(40857), 'Heh heh. As circunstâncias desta vez me deixaram mudar', INT(10), 'as operações pra uma frente diferente desde o início.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#E[1]#M_0#B_0>', INT(11), INT(40858), 'Campanella cuida das coisas na superfície, Novartis', INT(10), 'nos bastidores, e eu? Eu planejava vazar e ficar', INT(10), 'fora de cena.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(104)])
    CallFunction("chr_turn_to", [INT(104), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.06499999761581421), FLOAT(1.6440000534057617), FLOAT(-30.272994995117188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.680000305175781), FLOAT(-151.91998291015625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.054999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.05399999022483826), FLOAT(1.6289997100830078), FLOAT(-30.281997680664062), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.759998321533203), FLOAT(-154.79998779296875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2339997291564941), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.0599999874830246), FLOAT(-0.0), FLOAT(-20.374000549316406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.0889997482299805), FLOAT(-0.0), FLOAT(-21.251998901367188), FLOAT(175.82000732421875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(0.937999963760376), FLOAT(0.0), FLOAT(-21.304000854492188), FLOAT(185.9949951171875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-1.6529998779296875), FLOAT(-0.0), FLOAT(-18.593994140625), FLOAT(172.82098388671875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-0.171999990940094), FLOAT(-0.0), FLOAT(-18.107994079589844), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.8669998645782471), FLOAT(-0.0), FLOAT(-19.57599639892578), FLOAT(175.16094970703125)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.9270000457763672), FLOAT(-0.0), FLOAT(-20.09600067138672), FLOAT(168.4969482421875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-19.06800079345703), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(1.419999599456787), FLOAT(0.0), FLOAT(-19.953994750976562), FLOAT(187.125)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(3.0190000534057617), FLOAT(0.0), FLOAT(-20.0989990234375), FLOAT(196.93499755859375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(4.395999908447266), FLOAT(0.0), FLOAT(-20.355995178222656), FLOAT(200.04296875)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-2.689999580383301), FLOAT(-0.0), FLOAT(-18.63800048828125), FLOAT(167.468994140625)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-4.163000106811523), FLOAT(-0.0), FLOAT(-21.532997131347656), FLOAT(155.4949951171875)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-5.125999450683594), FLOAT(-0.0), FLOAT(-21.000999450683594), FLOAT(149.72998046875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-3.109999656677246), FLOAT(-0.0), FLOAT(-20.592994689941406), FLOAT(167.01300048828125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(3.380000114440918), FLOAT(0.0), FLOAT(-21.608993530273438), FLOAT(198.66497802734375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(2.185999870300293), FLOAT(0.0), FLOAT(-21.208999633789062), FLOAT(190.9019775390625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(1.8420000076293945), FLOAT(0.0), FLOAT(-18.634994506835938), FLOAT(187.50994873046875)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-3.8319997787475586), FLOAT(-0.0), FLOAT(-19.7239990234375), FLOAT(160.14599609375)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-2.3940000534057617), FLOAT(-0.0), FLOAT(-21.495994567871094), FLOAT(164.02294921875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-4.659999847412109), FLOAT(-0.0), FLOAT(-19.80500030517578), FLOAT(155.0050048828125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(2.739999771118164), FLOAT(0.0), FLOAT(-18.938995361328125), FLOAT(189.97796630859375)])
    CallFunction("chr_look_chr", [INT(104), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(104), '<#L_7#G[0]#M_0#B_0>', INT(11), INT(40859), 'Mas aí o que aparece? Uma imitação barata do', INT(10), 'culto D∴G, réplicas do legado de um certo professor...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#L_7#G[1]#M_0#B_0>', INT(11), INT(40860), '...e a cereja do bolo: uns mascarados metidos', INT(10), 'a besta que conseguiram enrolar o Ixs no dedo', INT(10), 'mindinho.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(104), '#E_2#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(104), INT(23), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(2.940999984741211), FLOAT(1.36899995803833), FLOAT(-21.05699920654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.0), FLOAT(3.59999942779541), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.677000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.108999252319336), FLOAT(1.363999843597412), FLOAT(-21.066993713378906), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B_0>', INT(11), INT(40861), 'Como as coisas em outros lugares estão bem agitadas,', INT(10), 'pensei em entrar na ação e começar a me intrometer', INT(10), 'por aqui.'])
    CallFunction("wait", [FLOAT(5.0)])
    CallFunction("camera_lookat", [FLOAT(-3.7309999465942383), FLOAT(1.5359997749328613), FLOAT(-21.166000366210938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.479999542236328), FLOAT(32.239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.989999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.807999610900879), FLOAT(1.5359997749328613), FLOAT(-21.11699676513672), INT(10), INT(2), INT(-1)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(22), '<#E_A#M_2#B_0>', 'Ah, ótimo... Então esse é o babaca que o McBurn', INT(10), 'mencionou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0>', 'O Quarto Anguis da Ouroboros: o Quebrador de Juramentos... Dizem', INT(10), 'que ele é tão perverso quanto problemático, mas pelo', INT(10), 'jeito, isso é pouco.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.3169994354248047), FLOAT(1.5969996452331543), FLOAT(-21.613998413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.386999130249023), FLOAT(-8.288997650146484), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0419998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.746999740600586), FLOAT(-1.6089997291564941), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(23), '<#E_2#M_2#B_0>', 'O cara é o pior dos piores, com certeza. Mas ainda assim, quão', INT(10), "durão como 'guardião' ele pode ser contra o nosso", INT(10), 'time?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(104), INT(23), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B_0>', INT(11), INT(40862), 'Parece que faz uma eternidade desde que nos vimos, não é?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#E[P]#M_0#B_0>', INT(11), INT(40863), 'Estes ossos velhos nunca foram muito de', INT(10), 'briga. Vou ter que usar minha vantagem de jogar', INT(10), 'em casa e trapacear um pouco. ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.17100000381469727), FLOAT(1.6419997215270996), FLOAT(-30.313995361328125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.572999954223633), FLOAT(-144.40899658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.120999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.22599995136260986), FLOAT(1.6429996490478516), FLOAT(-30.27399444580078), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("chr_look_reset", [INT(104), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(104), '<#L_0#G[2]#M_0#B[7]>', INT(11), INT(40864), 'O palco é todo seu, Ulrika. ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[5,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#L[7#200w1]#G[4]#M_2#B_0>', INT(11), INT(40865), '<C1>Aff, estragou minha revelação de nome! Ah, tanto faz!', INT(10), 'Vou deixar passar, só dessa vez!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(191), '#L[1,]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(8.892997741699219), multiply(FLOAT(120.0), FLOAT(0.2999999523162842)), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(-2.3379993438720703), FLOAT(2.0979995727539062), FLOAT(-33.114990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.73299789428711), FLOAT(160.470947265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.187999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.73299789428711), FLOAT(169.59100341796875), FLOAT(-0.0), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvTekosiEnd', FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(182), INT(0), 'SB_05G_02_00_ULRICA_KOTODAMA'])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#E[1]#M_0#B_0>', INT(11), INT(40866), '<C1>Meninos e meninas, <C5>venham</C> brincar ♪', INT(10), 'A <C5>lua</C> brilha como a luz solar ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(-2.346999168395996), FLOAT(2.168999671936035), FLOAT(-33.10398864746094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.652999877929688), FLOAT(-169.68896484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.815999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.594999313354492), INT(3), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#E[1]#M_0#B_0>', INT(11), INT(40867), '<C1>É <C5>um</C>, <w650>é <C5>dois</C>, <w650>e na <C5>terceira</C> vez é que dá! ♪'])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("terminate", [INT(182), INT(0)])
    CallFunction("chr_look_reset", [INT(182), FLOAT(0.5)])
    CallFunction("chr_look_roll", [INT(182), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00430'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(182), '#L_0#G[3]#M_0#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("chr_face", [INT(182), '#E_8#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait'])
    CallFunction("chr_face", [INT(104), '#E_0#M_0#B_0'])
    CallFunction("flag", [INT(34950)])
    JumpWhenFalse("Loc_88", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.385000228881836), FLOAT(1.751999855041504), FLOAT(-20.432998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.4419994354248047), FLOAT(1.5039997100830078), FLOAT(-21.341995239257812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.3769989013671875), FLOAT(1.369999885559082), FLOAT(-20.42499542236328), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(18), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(18), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(28.111000061035156), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(18), '<#E_E#M_2#B_0>', 'Hã?'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(18), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(18), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(18), FLOAT(4.031000137329102), FLOAT(0.0), FLOAT(-25.30199432373047), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(18)])

    Label("Loc_88")

    CallFunction("flag", [INT(34951)])
    JumpWhenFalse("Loc_89", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.203000068664551), FLOAT(2.096999168395996), FLOAT(-21.225997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.6399993896484375), FLOAT(1.1989998817443848), FLOAT(-22.64899444580078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.1989994049072266), FLOAT(1.61899995803833), FLOAT(-21.22699737548828), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(24), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(24), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(17.95099639892578), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(24), '<#L_7#G[1]#M_2#B_0>', 'O quê...?!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(24), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(24), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(24), FLOAT(1.1710000038146973), FLOAT(0.0), FLOAT(-26.47899627685547), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(24)])

    Label("Loc_89")

    CallFunction("flag", [INT(34952)])
    JumpWhenFalse("Loc_90", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.108999252319336), FLOAT(1.9439997673034668), FLOAT(-20.624000549316406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-3.8319997787475586), FLOAT(1.2719998359680176), FLOAT(-22.003997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-3.0909996032714844), FLOAT(1.5969996452331543), FLOAT(-20.633995056152344), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(22), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(22), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(-7.408998489379883), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(22), '<#E_E#M_2#B_0>', 'O qu...!'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(22), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(22), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(22), FLOAT(-2.6469993591308594), FLOAT(0.0949999988079071), FLOAT(-26.207000732421875), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(22)])

    Label("Loc_90")

    CallFunction("flag", [INT(34953)])
    JumpWhenFalse("Loc_91", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.097999572753906), FLOAT(1.682999610900879), FLOAT(-21.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-4.104999542236328), FLOAT(1.4529995918273926), FLOAT(-21.849998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.111000061035156), FLOAT(1.309000015258789), FLOAT(-21.01599884033203), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(21), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(21), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(-18.249000549316406), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(21), '<#E_E#M_2#B_0>', 'Ah...'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(21), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(21), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(21), FLOAT(-3.7100000381469727), FLOAT(-0.0), FLOAT(-25.333999633789062), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(21)])

    Label("Loc_91")

    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_92", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.0599999874830246), FLOAT(1.799999713897705), FLOAT(-20.402000427246094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-0.937999963760376), FLOAT(1.4539999961853027), FLOAT(-21.350997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.07199999690055847), FLOAT(1.3839998245239258), FLOAT(-20.415000915527344), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(1), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(7.71099853515625), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_E#M_2#B_0>', 'Hã...?!'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(1), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(1), FLOAT(1.2669997215270996), FLOAT(0.0), FLOAT(-24.45599365234375), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(1)])

    Label("Loc_92")

    CallFunction("flag", [INT(34955)])
    JumpWhenFalse("Loc_93", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9670000076293945), FLOAT(1.941999912261963), FLOAT(-21.320999145507812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.7649998664855957), FLOAT(1.1889996528625488), FLOAT(-22.449996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9659998416900635), FLOAT(1.5260000228881836), FLOAT(-21.321998596191406), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(3), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(3), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(13.510997772216797), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#L_7#G[3]#M_2#B_0>', 'Mas que—?!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(3), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(3), FLOAT(0.6269998550415039), FLOAT(0.0), FLOAT(-24.268997192382812), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(3)])

    Label("Loc_93")

    CallFunction("flag", [INT(34956)])
    JumpWhenFalse("Loc_94", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.5949997901916504), FLOAT(1.7879996299743652), FLOAT(-18.62799835205078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-2.1999998092651367), FLOAT(1.5309996604919434), FLOAT(-19.792999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.5969996452331543), FLOAT(1.4059996604919434), FLOAT(-18.626998901367188), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(3), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(4), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(-0.04899999499320984), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0>', 'Hã?!'])
    CallFunction("wait", [INT(1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(4), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(4), FLOAT(-1.0829997062683105), FLOAT(-0.0), FLOAT(-23.815994262695312), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(4)])

    Label("Loc_94")

    CallFunction("flag", [INT(34957)])
    JumpWhenFalse("Loc_95", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.625), FLOAT(1.810999870300293), FLOAT(-19.071998596191406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(1.0179996490478516), FLOAT(1.5349998474121094), FLOAT(-20.388999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.6059999465942383), FLOAT(1.4229998588562012), FLOAT(-19.076995849609375), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(10), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(10), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(2.3509998321533203), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0>', 'Você tá de brincadei—'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(10), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(10), FLOAT(0.5659999847412109), FLOAT(0.0), FLOAT(-23.977996826171875), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(10)])

    Label("Loc_95")

    CallFunction("flag", [INT(34958)])
    JumpWhenFalse("Loc_96", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.4079999923706055), FLOAT(1.8789997100830078), FLOAT(-20.016998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(0.4950000047683716), FLOAT(1.182999610900879), FLOAT(-21.02399444580078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.3999996185302734), FLOAT(1.4670000076293945), FLOAT(-20.009994506835938), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(11), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(11), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(15.070999145507812), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(11), '<#L_7#G[3]#M_2#B_0>', 'Baixei minha guar—'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(11), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(11), FLOAT(1.6079998016357422), FLOAT(0.0), FLOAT(-22.412994384765625), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(11)])

    Label("Loc_96")

    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_97", LoadResult(0))
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.6649999618530273), FLOAT(1.7539997100830078), FLOAT(-18.694000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-1.7769999504089355), FLOAT(1.2109999656677246), FLOAT(-19.768997192382812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-2.678999900817871), FLOAT(1.3919997215270996), FLOAT(-18.704994201660156), FLOAT(1.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(19), INT(16)])
    CallFunction("sound_play_se", [INT(41576), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(-2), INT(19), INT(0), FLOAT(-0.09999999403953552), INT(0), INT(-90), add(FLOAT(-1.809000015258789), INT(180)), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Head', INT(2)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(19), '<#L_7#G[3]#M_2#B_0>', 'Droga...!'])
    CallFunction("wait", [FLOAT(1.0999999046325684)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(19), '#E[#50sA]#M_2#B_0#P[1]'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-2.9130001068115234), FLOAT(-0.0), FLOAT(-23.88599395751953), FLOAT(4.0), INT(2), INT(4194304)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("CHR_ERASE", [INT(19)])

    Label("Loc_97")

    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.12899994850158691), FLOAT(1.2829999923706055), FLOAT(-29.467994689941406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.892997741699219), FLOAT(167.71099853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.98799991607666), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.664999008178711), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("CHR_SHOW", [LoadVar("VAR_0")])
    CallFunction("CHR_SHOW", [LoadVar("VAR_1")])
    CallFunction("chr_face", [INT(0), '#L_7#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#L_7#G[1]#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#L_7#G[4]#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#L_7#G[3]#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#L_0#G[1]#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E[A]#M_2#B_0#P[1]'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E[A]#M_2#B_0#P[1]'])
    CallFunction("chr_stop_move", [LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_stop_move", [LoadVar("VAR_1"), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-1.0029997825622559), FLOAT(-0.0), FLOAT(-29.35199737548828), FLOAT(180.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(0.8689999580383301), FLOAT(0.0), FLOAT(-29.225997924804688), FLOAT(180.0)])
    CallFunction("chr_look_chr", [INT(0), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(149), LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_reset", [LoadVar("VAR_0"), FLOAT(0.5)])
    CallFunction("chr_look_reset", [LoadVar("VAR_1"), FLOAT(0.5)])
    CallFunction("chr_turn_to", [LoadVar("VAR_0"), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to", [LoadVar("VAR_1"), FLOAT(0.0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [INT(1)])
    CallFunction("flag", [INT(34950)])
    JumpWhenFalse("Loc_98", LoadResult(0))
    Command("Cmd_text_06", [INT(17), '<#L_7#G[3]#M_6#B_0><KR>', 'Nadia?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_98")

    CallFunction("flag", [INT(34951)])
    JumpWhenFalse("Loc_99", LoadResult(0))
    Command("Cmd_text_06", [INT(173), '<#L_7#G[4]#M_6#B_0><KR>', 'Rufus!'])
    CallFunction("wait_prompt", [])

    Label("Loc_99")

    CallFunction("flag", [INT(34952)])
    JumpWhenFalse("Loc_100", LoadResult(0))
    Command("Cmd_text_06", [INT(169), '<#L_7#G[4]#M_2#B_0><K>', 'Crow...?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_100")

    CallFunction("flag", [INT(34953)])
    JumpWhenFalse("Loc_101", LoadResult(0))
    Command("Cmd_text_06", [INT(20), '<#L_7#G[3]#M_2#B_0><K>', 'Altina...!'])
    CallFunction("wait_prompt", [])

    Label("Loc_101")

    CallFunction("flag", [INT(34954)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_102", or2(TopVar("VAR_2"), isfalse(LoadResult(0))))
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_6#B_0><KR>', 'Agnès?!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_103')

    Label("Loc_102")

    CallFunction("flag", [INT(34954)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_103", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("Cmd_text_06", [INT(2), '<#L_7#G[4]#M_6#B_0><KR>', 'Agnès?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_103")

    CallFunction("flag", [INT(34955)])
    JumpWhenFalse("Loc_104", LoadResult(0))
    Command("Cmd_text_06", [INT(2), '<#L_7#G[4]#M_6#B_0><KR>', 'Aaron?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_104")

    CallFunction("flag", [INT(34956)])
    JumpWhenFalse("Loc_105", LoadResult(0))
    Command("Cmd_text_06", [INT(6), '<#L_7#G[3]#M_2#B_0><KR>', 'Sr. Salision...?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_105")

    CallFunction("flag", [INT(34957)])
    JumpWhenFalse("Loc_106", LoadResult(0))
    Command("Cmd_text_06", [INT(62), '<#L_7#G[3]#M_6#B_0><KR>', 'Judith?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_106")

    CallFunction("flag", [INT(34958)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_107", or2(TopVar("VAR_2"), isfalse(LoadResult(0))))
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_2#B_0><KR>', 'Elaine?!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_108')

    Label("Loc_107")

    CallFunction("flag", [INT(34958)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_108", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("Cmd_text_06", [INT(8), '<#L_7#G[3]#M_2#B_0><K>', 'E a Elaine também...!'])
    CallFunction("wait_prompt", [])

    Label("Loc_108")

    CallFunction("flag", [INT(34959)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_109", or2(TopVar("VAR_2"), isfalse(LoadResult(0))))
    Command("Cmd_text_06", [INT(1), '<#L_7#G[4]#M_6#B_0><KR>', 'Renne?!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_110')

    Label("Loc_109")

    CallFunction("flag", [INT(34959)])
    AssignVar("VAR_2", LoadResult(0))
    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_110", or2(TopVar("VAR_2"), LoadResult(0)))
    Command("Cmd_text_06", [INT(0), '<#L_7#G[3]#M_2#B_0><KR>', 'E a Renne também...?!'])
    CallFunction("wait_prompt", [])

    Label("Loc_110")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(2.0), FLOAT(0.5)])
    CallFunction("sound_play_battle_bgmset", [INT(12), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-1.3799996376037598), FLOAT(1.5299997329711914), FLOAT(-20.104995727539062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.106998443603516), FLOAT(27.791000366210938), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7100000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-1.9069995880126953), FLOAT(1.5319995880126953), FLOAT(-20.56299591064453), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.906999588012695), FLOAT(21.15099334716797), FLOAT(-2.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.121999740600586), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(5), '<#L_7#G[3]#M_2#B_0>', INT(11), INT(40868), 'Que descuido nosso... Pensar que a habilidade dela é capaz de', INT(10), 'tal feito!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_pos", [INT(149), FLOAT(-2.356999397277832), FLOAT(2.2039995193481445), FLOAT(-33.08399963378906), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(149), '<#L[114]#G[1]#M_2#B_0>', INT(11), INT(40869), 'Isso é motivo suficiente para revisar nossa avaliação dela.', INT(10), 'O nível de ameaça da nº XVIII está atualizado para SS.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[5,]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(1.0209999084472656), multiply(FLOAT(120.0), FLOAT(0.5)), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(40870), '<C1>Pera, a Marduk tá me explanando?! Momento emoji', INT(10), 'de carinha triste oficial, e nem é do jeito', INT(10), 'engraçado!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.33199989795684814), FLOAT(1.5869998931884766), FLOAT(-30.37299346923828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.252998352050781), FLOAT(-159.24896240234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8379998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.24199998378753662), FLOAT(1.5899996757507324), FLOAT(-30.406997680664062), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-1.682999610900879), FLOAT(-0.0), FLOAT(-28.919998168945312), FLOAT(0.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(1.6469998359680176), FLOAT(0.0), FLOAT(-28.902000427246094), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(104), '<#E[P#200w0]#M_0#B[0#200w7]>', INT(11), INT(40871), 'Haha. Nada mais lucrativo do que aumentar seu', INT(10), 'engajamento com as chamas da polêmica, não? ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[6,]#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(38.97099304199219), multiply(FLOAT(120.0), FLOAT(0.5)), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(182), '<#E[I]#M_6#B_0>', INT(11), INT(40872), '<C1>Mano. Eu NÃO tô fazendo bait de ódio aqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(104), '#E[1]#M_0#B_0'])
    Command("SetAnimation", [INT(104), INT(2), 'AniEvDisarm'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(104), INT(3), 'AniHamakiSmokeEnd'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(-0.007999997586011887), FLOAT(1.2239999771118164), FLOAT(-30.243995666503906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.252998352050781), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.201000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(23.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.011999998241662979), FLOAT(1.0980000495910645), FLOAT(-30.25499725341797), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.092998504638672), FLOAT(179.79998779296875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.974998474121094), INT(20), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(3.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.6429998874664307), FLOAT(0.0), FLOAT(-20.374000549316406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.4789996147155762), FLOAT(-0.0), FLOAT(-20.936996459960938), FLOAT(175.82000732421875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(2.5819997787475586), FLOAT(0.0), FLOAT(-21.253997802734375), FLOAT(185.9949951171875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-2.0099992752075195), FLOAT(-0.0), FLOAT(-18.11199951171875), FLOAT(172.82098388671875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(0.08399999141693115), FLOAT(-0.0), FLOAT(-17.41699981689453), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.9619998931884766), FLOAT(-0.0), FLOAT(-19.18999481201172), FLOAT(175.16094970703125)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-2.7880001068115234), FLOAT(-0.0), FLOAT(-19.95299530029297), FLOAT(168.4969482421875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.3249998092651367), FLOAT(0.0), FLOAT(-18.27899932861328), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.370999336242676), FLOAT(0.0), FLOAT(-19.237998962402344), FLOAT(187.125)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(5.160999298095703), FLOAT(0.09599998593330383), FLOAT(-19.388999938964844), FLOAT(196.93499755859375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(7.236000061035156), FLOAT(0.0), FLOAT(-20.03399658203125), FLOAT(200.04296875)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-4.004999160766602), FLOAT(-0.0), FLOAT(-18.37299346923828), FLOAT(167.468994140625)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-6.422998428344727), FLOAT(0.06899997591972351), FLOAT(-22.43199920654297), FLOAT(155.4949951171875)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-8.143997192382812), FLOAT(-0.0), FLOAT(-22.05500030517578), FLOAT(149.72998046875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-4.977998733520508), FLOAT(-0.0), FLOAT(-20.798995971679688), FLOAT(167.01300048828125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(5.649999618530273), FLOAT(0.0), FLOAT(-21.718994140625), FLOAT(198.66497802734375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(4.065999984741211), FLOAT(0.0), FLOAT(-20.643997192382812), FLOAT(190.9019775390625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(3.5769996643066406), FLOAT(0.09599998593330383), FLOAT(-18.416000366210938), FLOAT(191.24896240234375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-6.361000061035156), FLOAT(-0.0), FLOAT(-19.95800018310547), FLOAT(160.14599609375)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-3.7129993438720703), FLOAT(-0.0), FLOAT(-21.850997924804688), FLOAT(164.02294921875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-8.027000427246094), FLOAT(-0.0), FLOAT(-20.063995361328125), FLOAT(155.0050048828125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(4.618999481201172), FLOAT(0.09599998593330383), FLOAT(-17.62299346923828), FLOAT(189.97796630859375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(-1.682999610900879), FLOAT(-0.0), FLOAT(-28.919998168945312), FLOAT(0.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(1.6469998359680176), FLOAT(0.0), FLOAT(-28.902000427246094), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(0), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(149), INT(104), INT(0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_1"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_111", equal(LoadVar("VAR_0"), INT(22)))
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniBtlArmed'])
    JUMP('Loc_112')

    Label("Loc_111")

    JumpWhenFalse("Loc_112", equal(LoadVar("VAR_1"), INT(22)))
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniBtlArmed'])

    Label("Loc_112")

    CallFunction("chr_look_chr", [INT(104), INT(0), FLOAT(0.5)])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(104), '<#E_2#M_0#B_0>', INT(11), INT(40873), 'Com isso, temos nossos guardiões do Quinto Domínio', INT(10), 'do Grim Garten. Chegou a hora de', INT(10), 'que os jogos comecem!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.023999996483325958), FLOAT(1.6579999923706055), FLOAT(-30.305999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0669994354248047), FLOAT(-179.8800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9240000247955322), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.146999359130859), FLOAT(-179.8399658203125), FLOAT(-0.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7849998474121094), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.199996948242188), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(104), INT(2), 'AniEvWait2'])
    Command("Cmd_text_06", [INT(104), '<#E[7#340w#50sM]#M_0#B_0>', INT(11), INT(40874), 'O bom professor se esforçou pra construir esse', INT(10), 'parquinho. Que tal nos divertirmos destruindo tudo', INT(10), 'até o chão?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.14099997282028198), FLOAT(1.1279997825622559), FLOAT(-22.14299774169922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.8929996490478516), FLOAT(-4.048999786376953), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.035999298095703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.8929996490478516), FLOAT(-4.048999786376953), FLOAT(6.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.773998260498047), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_6#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_6#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E[A]#M_2#B_0#P[1]'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E[A]#M_2#B_0#P[1]'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_113", or2(nonequal(LoadVar("VAR_0"), INT(1)), nonequal(LoadVar("VAR_1"), INT(1))))
    Command("SetAnimation", [INT(1), INT(2), 'AniEvArmed'])

    Label("Loc_113")

    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_114", or2(nonequal(LoadVar("VAR_0"), INT(3)), nonequal(LoadVar("VAR_1"), INT(3))))
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])

    Label("Loc_114")

    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_115", or2(nonequal(LoadVar("VAR_0"), INT(4)), nonequal(LoadVar("VAR_1"), INT(4))))
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])

    Label("Loc_115")

    JumpWhenFalse("Loc_116", or2(nonequal(LoadVar("VAR_0"), INT(10)), nonequal(LoadVar("VAR_1"), INT(10))))
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])

    Label("Loc_116")

    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_117", or2(nonequal(LoadVar("VAR_0"), INT(11)), nonequal(LoadVar("VAR_1"), INT(11))))
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])

    Label("Loc_117")

    JumpWhenFalse("Loc_118", or2(nonequal(LoadVar("VAR_0"), INT(19)), nonequal(LoadVar("VAR_1"), INT(19))))
    Command("SetAnimation", [INT(19), INT(2), 'AniEvArmed'])

    Label("Loc_118")

    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_119", or2(nonequal(LoadVar("VAR_0"), INT(22)), nonequal(LoadVar("VAR_1"), INT(22))))
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlArmed'])

    Label("Loc_119")

    JumpWhenFalse("Loc_120", or2(nonequal(LoadVar("VAR_0"), INT(21)), nonequal(LoadVar("VAR_1"), INT(21))))
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed'])

    Label("Loc_120")

    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed'])
    JumpWhenFalse("Loc_121", or2(nonequal(LoadVar("VAR_0"), INT(18)), nonequal(LoadVar("VAR_1"), INT(18))))
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed'])

    Label("Loc_121")

    JumpWhenFalse("Loc_122", or2(nonequal(LoadVar("VAR_0"), INT(24)), nonequal(LoadVar("VAR_1"), INT(24))))
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed'])

    Label("Loc_122")

    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyo'])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvArmed'])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', INT(11), INT(40875), 'Poupe o fôlego, babaca!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_6#M_2#B_0>', INT(11), INT(40876), 'Tem que ter um limite pra hipnose dela!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#E_6#M_0#B_0>', INT(11), INT(40877), 'Aqueles dois ainda estão aí em algum lugar! Só temos', INT(10), 'que fazer eles acordarem!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x2c9bf
    set_current_function("SB_05G_02_00_END")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(165), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_SB_05G_02_00', UNDEF(0x0), 'btl_SB_05G_02_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions SB_05G_02_00_END

    CallFunction("party_change", [INT(3)])
    CallFunction("party_join", [INT(165), INT(3), or1(or1(INT(2), INT(4)), INT(256))])
    CallFunction("sound_set_voice_volume", [INT(0), FLOAT(0.0), INT(1)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_SB_05G_02_00', 'btl_SB_05G_02_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2ca54
    set_current_function("SB_05G_02_01")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2043), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5269999504089355), UNDEF(0x0), FLOAT(0.7359998226165771), UNDEF(0x0), FLOAT(-22.740997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7599992752075195), UNDEF(0x0), FLOAT(7.19999885559082), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.317996978759766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3etc_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'ef_obj_a304', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(5001), UNDEF(0x0), 'battle/mot_chr0118_0', UNDEF(0x0)],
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
	array2 = [INT(8), UNDEF(0x0)],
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
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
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
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), '_monitor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(19), UNDEF(0x0)],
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
	array2 = [INT(23), UNDEF(0x0)],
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
	array2 = [INT(24), UNDEF(0x0)],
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
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'TestMonitorEffectMekakushi_B', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.09199997782707214), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.967994689941406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.6429998874664307), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.374000549316406), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-1.4789996147155762), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.936996459960938), UNDEF(0x0), FLOAT(175.82000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.5819997787475586), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.253997802734375), UNDEF(0x0), FLOAT(185.9949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-2.0099992752075195), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.11199951171875), UNDEF(0x0), FLOAT(172.82098388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.08399999141693115), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-17.41699981689453), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.9619998931884766), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.18999481201172), UNDEF(0x0), FLOAT(175.16094970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-2.7880001068115234), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.95299530029297), UNDEF(0x0), FLOAT(168.4969482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(1.3249998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.27899932861328), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(2.370999336242676), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-19.237998962402344), UNDEF(0x0), FLOAT(187.125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(5.160999298095703), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-19.388999938964844), UNDEF(0x0), FLOAT(196.93499755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(7.236000061035156), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.03399658203125), UNDEF(0x0), FLOAT(200.04296875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-4.004999160766602), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-18.37299346923828), UNDEF(0x0), FLOAT(167.468994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.422998428344727), UNDEF(0x0), FLOAT(0.06899997591972351), UNDEF(0x0), FLOAT(-22.43199920654297), UNDEF(0x0), FLOAT(155.4949951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-8.143997192382812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-22.05500030517578), UNDEF(0x0), FLOAT(149.72998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-4.977998733520508), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.798995971679688), UNDEF(0x0), FLOAT(167.01300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(5.649999618530273), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-21.718994140625), UNDEF(0x0), FLOAT(198.66497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(4.065999984741211), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.643997192382812), UNDEF(0x0), FLOAT(190.9019775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(3.5769996643066406), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-18.416000366210938), UNDEF(0x0), FLOAT(191.24896240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-6.361000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-19.95800018310547), UNDEF(0x0), FLOAT(160.14599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-3.7129993438720703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-21.850997924804688), UNDEF(0x0), FLOAT(164.02294921875), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-8.027000427246094), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-20.063995361328125), UNDEF(0x0), FLOAT(155.0050048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(4.618999481201172), UNDEF(0x0), FLOAT(0.09599998593330383), UNDEF(0x0), FLOAT(-17.62299346923828), UNDEF(0x0), FLOAT(189.97796630859375), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-30.297996520996094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(-2.3339996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-33.082000732421875), UNDEF(0x0), FLOAT(11.233997344970703), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.011999130249023), UNDEF(0x0), FLOAT(-36.43299865722656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(10.656997680664062), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-24.050994873046875), UNDEF(0x0), FLOAT(240.720947265625), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(9.241996765136719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-22.665000915527344), UNDEF(0x0), FLOAT(231.44598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(-0.009109999984502792), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), FLOAT(0.21039998531341553), UNDEF(0x0), FLOAT(180.78466796875), UNDEF(0x0), FLOAT(0.7103898525238037), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.389319896697998), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.63699722290039), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35590), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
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
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(1.2609996795654297), UNDEF(0x0), FLOAT(-29.881996154785156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.87999725341797), UNDEF(0x0), FLOAT(150.75994873046875), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9399998188018799), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.006999999284744263), UNDEF(0x0), FLOAT(1.2529997825622559), UNDEF(0x0), FLOAT(-29.884994506835938), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.43999481201172), UNDEF(0x0), FLOAT(156.9599609375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1569995880126953), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40878), UNDEF(0x0), 'Aww. Over already?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_8#M_0#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40879), UNDEF(0x0), "Suppose the fault's mine for getting a few touches too", UNDEF(0x0), INT(10), UNDEF(0x0), "rusty. I'll have to work on honing my instincts back", UNDEF(0x0), INT(10), UNDEF(0x0), 'up to snuff.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.37399959564209), UNDEF(0x0), FLOAT(1.1689996719360352), UNDEF(0x0), FLOAT(-22.222999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.35999870300293), UNDEF(0x0), FLOAT(88.239990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.708000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Gee whiz... Unc here really IS walking sewer scum.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_8#M_0#B_0><K>', UNDEF(0x0), 'Haha. Compared to you, even my own artful wiles', UNDEF(0x0), INT(10), UNDEF(0x0), 'pale readily in comparison.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'For all the smack McBurn talked, he sure undersold', UNDEF(0x0), INT(10), UNDEF(0x0), 'how hands-down rotten-to-the-core this guy is.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Such depravity is on par with—no, on a scale above', UNDEF(0x0), INT(10), UNDEF(0x0), "and beyond the chief of the Black Workshop's.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Now I see why everyone thinks the worst of him...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'Son of a bitch... Wait till I rip that shit-eating smirk', UNDEF(0x0), INT(10), UNDEF(0x0), 'off your ugly mug!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[9]#M_2#B_0><K>', UNDEF(0x0), '*pant* *pant* First the angelification, and now this...', UNDEF(0x0), INT(10), UNDEF(0x0), 'How do I keep ending up under his grasp?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[I]#M_6#B_0><K>', UNDEF(0x0), "Just so we're clear, you wouldn't have gotten to me so", UNDEF(0x0), INT(10), UNDEF(0x0), 'easily if I was suited up!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), '...It was a worthwhile experience. In the sense that I', UNDEF(0x0), INT(10), UNDEF(0x0), "won't let you victimize me a second time.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'The old goat is predictable enough...but we clearly', UNDEF(0x0), INT(10), UNDEF(0x0), 'underestimated the rookie.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3239994049072266), UNDEF(0x0), FLOAT(2.119999885559082), UNDEF(0x0), FLOAT(-33.10899353027344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.55999755859375), UNDEF(0x0), FLOAT(168.63995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.072999954223633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.0), UNDEF(0x0), FLOAT(174.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[5,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), 'Mysterious Streamer', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9#180w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40880), UNDEF(0x0), "<C1>Oof. Big yikes. Guess I'm getting canceled after all.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_K#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40881), UNDEF(0x0), '<C1>Sheesh, though... That was hella hard mode,', UNDEF(0x0), INT(10), UNDEF(0x0), "emphasis on the 'hell,' and you still cleared 'em good.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.03999999165534973), UNDEF(0x0), FLOAT(1.2929997444152832), UNDEF(0x0), FLOAT(-29.884994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.919998168945312), UNDEF(0x0), FLOAT(51.36000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1399998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.89999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3869996070861816), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.399993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), "Old Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40882), UNDEF(0x0), "<C1>Now see here, Harwood! What do you think you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'doing, worming your way in without permission?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(143.35296630859375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-80), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40883), UNDEF(0x0), 'Oh...! Caught red-handed.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.052999988198280334), UNDEF(0x0), FLOAT(4.983999252319336), UNDEF(0x0), FLOAT(-36.498992919921875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.199996948242188), UNDEF(0x0), FLOAT(159.63995361328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4509992599487305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02499999850988388), UNDEF(0x0), FLOAT(4.928998947143555), UNDEF(0x0), FLOAT(-36.47200012207031), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.55999755859375), UNDEF(0x0), FLOAT(164.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6429996490478516), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(0.3700000047683716), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40884), UNDEF(0x0), '<C1>The original plan was to have a special, high-ranking', UNDEF(0x0), INT(10), UNDEF(0x0), "cryptid serve as the Fifth Domain's guardian!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40885), UNDEF(0x0), '<C1>And yet you dare to ruin my arrangements and jump', UNDEF(0x0), INT(10), UNDEF(0x0), 'the queue?! Explain yourself!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.06999999284744263), UNDEF(0x0), FLOAT(2.368999481201172), UNDEF(0x0), FLOAT(-32.00999450683594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.079994201660156), UNDEF(0x0), FLOAT(167.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.934000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.15399998426437378), UNDEF(0x0), FLOAT(2.36299991607666), UNDEF(0x0), FLOAT(-31.993995666503906), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(10), UNDEF(0x0), INT(-80), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40886), UNDEF(0x0), 'What can I say? I simply wanted to offer some', UNDEF(0x0), INT(10), UNDEF(0x0), "modest repayment for all the good turns you've", UNDEF(0x0), INT(10), UNDEF(0x0), 'done me.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40887), UNDEF(0x0), 'Thus concludes my first and final appearance here.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Make a strong showing of the rest with Simeon and', UNDEF(0x0), INT(10), UNDEF(0x0), "them, won't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(40.57899475097656), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#L_7#G[6]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40888), UNDEF(0x0), "<C1>H-Hold it right there! If you're intent on settling your", UNDEF(0x0), INT(10), UNDEF(0x0), 'debts, then you may as well do so properly!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.02499999850988388), UNDEF(0x0), FLOAT(1.6539998054504395), UNDEF(0x0), FLOAT(-30.272994995117188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(-171.67999267578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7709999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40889), UNDEF(0x0), "Oh, that's right. I hear you've come to Jorda's rescue", UNDEF(0x0), INT(10), UNDEF(0x0), 'in more ways than one.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40890), UNDEF(0x0), "I doubt she'd stand for it, but as the one who referred", UNDEF(0x0), INT(10), UNDEF(0x0), 'you, allow me to offer my thanks. Both for the', UNDEF(0x0), INT(10), UNDEF(0x0), 'patch-up and her 4SPG.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L_0#G[2]#M_2#B_0><KR>', UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0><K>', UNDEF(0x0), "Well, ain't we polite all of a sudden.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_A#M_2#B_0><KR>', UNDEF(0x0), "I'd cut back on the performative kindness. It only puts", UNDEF(0x0), INT(10), UNDEF(0x0), 'you in an even more dubious light.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5360000133514404), UNDEF(0x0), FLOAT(1.6989998817443848), UNDEF(0x0), FLOAT(-30.83099365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.559999465942383), UNDEF(0x0), FLOAT(-146.47998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7489995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9679999351501465), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40891), UNDEF(0x0), "Hahaha. That's true enough. Much appreciation to", UNDEF(0x0), INT(10), UNDEF(0x0), 'you, too, Ulrika.', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E_0#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[1,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40892), UNDEF(0x0), '<C1>Uh, okay, byeee.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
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
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniHamakiSmokeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2059999704360962), UNDEF(0x0), FLOAT(4.99799919128418), UNDEF(0x0), FLOAT(-36.44999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.55999755859375), UNDEF(0x0), FLOAT(160.1199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0569992065429688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04500000178813934), UNDEF(0x0), FLOAT(5.000999450683594), UNDEF(0x0), FLOAT(-36.506988525390625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.319999694824219), UNDEF(0x0), FLOAT(163.0799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[I#470wD]#M_6#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40893), UNDEF(0x0), '<C1>Gaaaaaah, that no-account layabout! How such a', UNDEF(0x0), INT(10), UNDEF(0x0), 'navel-gazing egotist could serve as Anguis under my', UNDEF(0x0), INT(10), UNDEF(0x0), "same master, I just can't fathom!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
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
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(143.333984375), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40894), UNDEF(0x0), '<C1>At this point, I simply must have her unveil who the', UNDEF(0x0), INT(10), UNDEF(0x0), 'new successor to the Seventh will—', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(181), UNDEF(0x0), '#L[117]#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.14300000667572021), UNDEF(0x0), FLOAT(1.4270000457763672), UNDEF(0x0), FLOAT(-21.990997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.759998321533203), UNDEF(0x0), FLOAT(31.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.692999839782715), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.028999999165534973), UNDEF(0x0), FLOAT(1.431999683380127), UNDEF(0x0), FLOAT(-21.91899871826172), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40895), UNDEF(0x0), '<C1>And just what are you gawking at? This is no', UNDEF(0x0), INT(10), UNDEF(0x0), 'spectacle to behold!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40896), UNDEF(0x0), '<C1>Though the difficulty level has shifted due to this', UNDEF(0x0), INT(10), UNDEF(0x0), 'needless interjection, be assured that the spiritual data', UNDEF(0x0), INT(10), UNDEF(0x0), "I've gathered will be set aside for next time.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.4079999923706055), UNDEF(0x0), FLOAT(2.417999267578125), UNDEF(0x0), FLOAT(-34.194000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-38.399993896484375), UNDEF(0x0), FLOAT(158.44000244140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8169994354248047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.168999671936035), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(181), UNDEF(0x0), '<#E[6#430w7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40897), UNDEF(0x0), '<C1>Ulrika! See that you put them in their place, through', UNDEF(0x0), INT(10), UNDEF(0x0), "and through! Now, if you'll excuse me!", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.368000030517578), UNDEF(0x0), FLOAT(2.2089996337890625), UNDEF(0x0), FLOAT(-33.03498840332031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-17.040000915527344), UNDEF(0x0), FLOAT(-65.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.689999580383301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.959999084472656), UNDEF(0x0), FLOAT(-69.72000122070312), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[4,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5#300w8[autoE8]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40898), UNDEF(0x0), "<C1>Oh, this is sending me. Prof is preeessed. That's what", UNDEF(0x0), INT(10), UNDEF(0x0), 'he gets for trying to pull up on Unc, though.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40899), UNDEF(0x0), '<C1>...Whoops. Almost forgot again.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(5.729000091552734), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3429994583129883), UNDEF(0x0), FLOAT(2.2069997787475586), UNDEF(0x0), FLOAT(-33.14299011230469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.399993896484375), UNDEF(0x0), FLOAT(-165.3599853515625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7899999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0939998626708984), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(602), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cvis3_c5123', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2466), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41577), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40900), UNDEF(0x0), "<C6>What's up, guys?! It's your-roboros, my-roboros,", UNDEF(0x0), INT(10), UNDEF(0x0), 'OUR-roboros! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00455', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3849992752075195), UNDEF(0x0), FLOAT(2.1539993286132812), UNDEF(0x0), FLOAT(-33.10099792480469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.199996948242188), UNDEF(0x0), FLOAT(154.39996337890625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.434999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.23999786376953), UNDEF(0x0), FLOAT(162.239990234375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L[0#260w1#80w0[autoL0]]#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40901), UNDEF(0x0), "<C1>I'm ya girl-rika, Ulrika, the <C6>Power Wordsmith</C>!", UNDEF(0x0), INT(10), UNDEF(0x0), "My TITLE title's 'the Influencer,' though.", UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[1#120w0[autoE0]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40902), UNDEF(0x0), "<C1>Y'know Anguis number two, the Azure Abyss? She", UNDEF(0x0), INT(10), UNDEF(0x0), 'was the inspo behind my streaming debut, and wow,', UNDEF(0x0), INT(10), UNDEF(0x0), 'did I blow up from there.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3509998321533203), UNDEF(0x0), FLOAT(2.192999839782715), UNDEF(0x0), FLOAT(-33.1409912109375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.359996795654297), UNDEF(0x0), FLOAT(-173.75994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.182999610900879), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.616999626159668), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[6,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00400', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40903), UNDEF(0x0), "<C1>Oh, but just FYI, I don't whip out my <C6>Power Words</C>", UNDEF(0x0), INT(10), UNDEF(0x0), "while I'm live.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[8#280w0#50w5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40904), UNDEF(0x0), "<C1>That'd be pretty BM to the other streamers out there.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Like the Cattleya Channel, for instance. ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M[2]#B_0#H[1]><KR>', UNDEF(0x0), '...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M[2]#B_0><K>', UNDEF(0x0), "(What're the odds...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.58799934387207), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(-21.698997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.679998397827148), UNDEF(0x0), FLOAT(-15.799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0329999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '...At any rate, you definitely seem to lean more on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'reasonable side.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), 'You wanna prove me right, then swear, whether in or', UNDEF(0x0), INT(10), UNDEF(0x0), "outta this virtual world, that you'll put the kibosh on", UNDEF(0x0), INT(10), UNDEF(0x0), 'that brainwashing trick.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.4029998779296875), UNDEF(0x0), FLOAT(1.6119999885559082), UNDEF(0x0), FLOAT(-22.41199493408203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.239997863769531), UNDEF(0x0), FLOAT(-8.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '...In any case, I can tell with some certainty that', UNDEF(0x0), INT(10), UNDEF(0x0), "you're the type we can reason with.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0>', UNDEF(0x0), "If that's true, then swear on your life never to pull that", UNDEF(0x0), INT(10), UNDEF(0x0), "trick again. This being a virtual reality doesn't make it", UNDEF(0x0), INT(10), UNDEF(0x0), 'any less despicable!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12799996137619019), UNDEF(0x0), FLOAT(1.561999797821045), UNDEF(0x0), FLOAT(-21.947998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.119998931884766), UNDEF(0x0), FLOAT(-6.35999870300293), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "...Well, one thing's for sure: you seem like a", UNDEF(0x0), INT(10), UNDEF(0x0), 'reasonable enough girl.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "And you can prove it by swearin' not to pull that", UNDEF(0x0), INT(10), UNDEF(0x0), "cheap trick on us ever again. This bein' a virtual", UNDEF(0x0), INT(10), UNDEF(0x0), 'reality makes no difference.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.58799934387207), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(-21.698997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.679998397827148), UNDEF(0x0), FLOAT(-15.799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0329999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '...At any rate, you definitely seem to lean more on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'reasonable side.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.4029998779296875), UNDEF(0x0), FLOAT(1.6119999885559082), UNDEF(0x0), FLOAT(-22.41199493408203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.239997863769531), UNDEF(0x0), FLOAT(-8.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0>', UNDEF(0x0), "If that's true, then swear on your life never to pull that", UNDEF(0x0), INT(10), UNDEF(0x0), "trick again. This being a virtual reality doesn't make it", UNDEF(0x0), INT(10), UNDEF(0x0), 'any less despicable!', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.58799934387207), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(-21.698997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.679998397827148), UNDEF(0x0), FLOAT(-15.799999237060547), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0329999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '...At any rate, you definitely seem to lean more on the', UNDEF(0x0), INT(10), UNDEF(0x0), 'reasonable side.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12799996137619019), UNDEF(0x0), FLOAT(1.561999797821045), UNDEF(0x0), FLOAT(-21.947998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.119998931884766), UNDEF(0x0), FLOAT(-6.35999870300293), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "And you can prove it by swearin' not to pull that", UNDEF(0x0), INT(10), UNDEF(0x0), "cheap trick on us ever again. This bein' a virtual", UNDEF(0x0), INT(10), UNDEF(0x0), 'reality makes no difference.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.4029998779296875), UNDEF(0x0), FLOAT(1.6119999885559082), UNDEF(0x0), FLOAT(-22.41199493408203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.239997863769531), UNDEF(0x0), FLOAT(-8.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '...In any case, I can tell with some certainty that', UNDEF(0x0), INT(10), UNDEF(0x0), "you're the type we can reason with.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.12799996137619019), UNDEF(0x0), FLOAT(1.561999797821045), UNDEF(0x0), FLOAT(-21.947998046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.119998931884766), UNDEF(0x0), FLOAT(-6.35999870300293), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "And you can prove it by swearin' not to pull that", UNDEF(0x0), INT(10), UNDEF(0x0), "cheap trick on us ever again. This bein' a virtual", UNDEF(0x0), INT(10), UNDEF(0x0), 'reality makes no difference.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0#H[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L_7#G[2]#M_2#B_0><K>', UNDEF(0x0), 'Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Rean...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E_8#M_A#B_0><K>', UNDEF(0x0), 'There he goes...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_A#B_0><K>', UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_A#B_0><K>', UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[9]#M_0#B_0><K>', UNDEF(0x0), 'Heehee...', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[3]#M_2#B_0><K>', UNDEF(0x0), "Tch... Wouldn't have been a problem if I stayed on", UNDEF(0x0), INT(10), UNDEF(0x0), 'top of my training better.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), "*sigh* Part of it's on me for dropping the ball.", UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#E[9]#M_2#B_0><K>', UNDEF(0x0), 'Blegh... I done goofed a little there, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_0#M[2]#B_0><K>', UNDEF(0x0), '(...Hmph.)', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3259992599487305), UNDEF(0x0), FLOAT(2.11299991607666), UNDEF(0x0), FLOAT(-33.09098815917969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.84000015258789), UNDEF(0x0), FLOAT(-138.9599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0819997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.439998626708984), UNDEF(0x0), FLOAT(-144.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[5,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[9#230w8[autoE8]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40905), UNDEF(0x0), '<C1>Oh, you are SO valid. Like, on Goddess?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Even I was side-eyeing how foul that was.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00225', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[G]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40906), UNDEF(0x0), '<C1>So lemme take the L and apologize, yeah?', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00225End', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3439998626708984), UNDEF(0x0), FLOAT(2.1579999923706055), UNDEF(0x0), FLOAT(-33.082000732421875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.55999755859375), UNDEF(0x0), FLOAT(-171.8800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.244999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.626999855041504), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-2.3350000381469727), UNDEF(0x0), FLOAT(2.1569995880126953), UNDEF(0x0), FLOAT(-33.149993896484375), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40907), UNDEF(0x0), "<C1>I'll make sure to keep it 100 with the next <C5>bomb-ass", UNDEF(0x0), INT(10), UNDEF(0x0), 'Power Words</C> I throw at you! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00450', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40908), UNDEF(0x0), "<C6>Till then, stay tuned! Don't forget to like, comment,", UNDEF(0x0), INT(10), UNDEF(0x0), 'and subscribe! ❤', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3489999771118164), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(-33.17999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.5999999046325684), UNDEF(0x0), FLOAT(-173.1199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.333000183105469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.865997314453125), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.18000000715255737), UNDEF(0x0), FLOAT(1.4119997024536133), UNDEF(0x0), FLOAT(-21.982994079589844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.399993896484375), UNDEF(0x0), FLOAT(-28.719993591308594), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3759994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.271999359130859), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40909), UNDEF(0x0), '<C1>Guardians vanquished. Grim Garten, Fifth Domain:', UNDEF(0x0), INT(10), UNDEF(0x0), 'Liberation Secured.', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(149), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalk', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.6419992446899414), UNDEF(0x0), FLOAT(1.6289997100830078), UNDEF(0x0), FLOAT(-21.86499786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.279998779296875), UNDEF(0x0), FLOAT(11.84000015258789), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.744999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9419999122619629), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(149), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40910), UNDEF(0x0), "...Al-Fayed here. I've confirmed the presence of the", UNDEF(0x0), INT(10), UNDEF(0x0), 'Oathbreaker and updated his threat level assessment.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0><K>', UNDEF(0x0), "(Did I just see the past as it could've been? Or was it", UNDEF(0x0), INT(10), UNDEF(0x0), 'some kind of small-scale rewrite?)', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B[3]><K>', UNDEF(0x0), "(Don't think it's related to Garten getting all", UNDEF(0x0), INT(10), UNDEF(0x0), "grim-ified. Guess there really must be somethin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'hidden in here.)', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_05G_02_01

    CallFunction("party_change", [INT(8)])
    CallFunction("EVENT_BEGIN", [INT(2043)])
    CallFunction("camera_lookat", [FLOAT(0.5269999504089355), FLOAT(0.7359998226165771), FLOAT(-22.740997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.7599992752075195), FLOAT(7.19999885559082), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.317996978759766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3etc_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/evcetc_044', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/evcetc_045', INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(104), '', '', INT(0)])
    CallFunction("chr_create", [INT(149), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(181), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'ef_obj_a304', '', INT(0)])
    CallFunction("effect_load", [INT(104), INT(5001), 'battle/mot_chr0118_0', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(17), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(18), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(63), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(20), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(22), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(23), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(24), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(173), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(149), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(104), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(181), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(65535))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(65535))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("flag", [INT(34950)])
    JumpWhenFalse("Loc_123", LoadResult(0))
    AssignVar("VAR_2", INT(18))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")

    Label("Loc_123")

    CallFunction("flag", [INT(34951)])
    JumpWhenFalse("Loc_124", LoadResult(0))
    JumpWhenFalse("Loc_125", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(24))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_124')

    Label("Loc_125")

    AssignVar("VAR_2", INT(24))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_124")

    CallFunction("flag", [INT(34952)])
    JumpWhenFalse("Loc_126", LoadResult(0))
    JumpWhenFalse("Loc_127", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(22))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_126')

    Label("Loc_127")

    AssignVar("VAR_2", INT(22))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_126")

    CallFunction("flag", [INT(34953)])
    JumpWhenFalse("Loc_128", LoadResult(0))
    JumpWhenFalse("Loc_129", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(21))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_128')

    Label("Loc_129")

    AssignVar("VAR_2", INT(21))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_128")

    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_130", LoadResult(0))
    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_130')

    Label("Loc_131")

    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_130")

    CallFunction("flag", [INT(34955)])
    JumpWhenFalse("Loc_132", LoadResult(0))
    JumpWhenFalse("Loc_133", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(3))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_132')

    Label("Loc_133")

    AssignVar("VAR_2", INT(3))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_132")

    CallFunction("flag", [INT(34956)])
    JumpWhenFalse("Loc_134", LoadResult(0))
    JumpWhenFalse("Loc_135", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(4))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_134')

    Label("Loc_135")

    AssignVar("VAR_2", INT(4))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_134")

    CallFunction("flag", [INT(34957)])
    JumpWhenFalse("Loc_136", LoadResult(0))
    JumpWhenFalse("Loc_137", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(10))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_136')

    Label("Loc_137")

    AssignVar("VAR_2", INT(10))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_136")

    CallFunction("flag", [INT(34958)])
    JumpWhenFalse("Loc_138", LoadResult(0))
    JumpWhenFalse("Loc_139", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(11))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_138')

    Label("Loc_139")

    AssignVar("VAR_2", INT(11))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_138")

    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_140", LoadResult(0))
    JumpWhenFalse("Loc_141", equal(LoadVar("VAR_0"), INT(65535)))
    AssignVar("VAR_2", INT(19))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_140')

    Label("Loc_141")

    AssignVar("VAR_2", INT(19))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_140")

    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    CallFunction("chr_play_animeclip", [INT(40801), 'loop', FLOAT(0.0), or1(INT(1), INT(2)), INT(0)])
    CallFunction("CHR_ERASE", [INT(181)])
    CallFunction("CHR_ERASE", [INT(40801)])
    CallFunction("chr_set_monitor", [INT(40801), '_monitor', INT(0), INT(2), INT(0)])
    CallFunction("chr_register_monitor_chr", [INT(40801), INT(181), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_get_monitor_offscreen_id", [INT(40801), INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("CHR_SETARM", [INT(0), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(1), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(2), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(3), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(6), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(4), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(10), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(5), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(11), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(19), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(20), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(22), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(21), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(63), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(169), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(23), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(17), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(18), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(24), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(8), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(62), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(149), INT(0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(104), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(104), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("chr_face", [INT(104), '#E[9]#M_0#B_0'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlWeak', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvBtlWeak', INT(0)])
    CallFunction("chr_face", [INT(182), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E[9]#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    CallFunction("chr_set_flag", [INT(181), INT(8)])
    Command("SetAnimation", [INT(191), INT(3), 'TestMonitorEffectMekakushi_B'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.09199997782707214), FLOAT(-0.0), FLOAT(-21.967994689941406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.6429998874664307), FLOAT(0.0), FLOAT(-20.374000549316406), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-1.4789996147155762), FLOAT(-0.0), FLOAT(-20.936996459960938), FLOAT(175.82000732421875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(2.5819997787475586), FLOAT(0.0), FLOAT(-21.253997802734375), FLOAT(185.9949951171875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-2.0099992752075195), FLOAT(-0.0), FLOAT(-18.11199951171875), FLOAT(172.82098388671875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(0.08399999141693115), FLOAT(-0.0), FLOAT(-17.41699981689453), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-0.9619998931884766), FLOAT(-0.0), FLOAT(-19.18999481201172), FLOAT(175.16094970703125)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-2.7880001068115234), FLOAT(-0.0), FLOAT(-19.95299530029297), FLOAT(168.4969482421875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(1.3249998092651367), FLOAT(0.0), FLOAT(-18.27899932861328), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(2.370999336242676), FLOAT(0.0), FLOAT(-19.237998962402344), FLOAT(187.125)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(5.160999298095703), FLOAT(0.09599998593330383), FLOAT(-19.388999938964844), FLOAT(196.93499755859375)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(7.236000061035156), FLOAT(0.0), FLOAT(-20.03399658203125), FLOAT(200.04296875)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-4.004999160766602), FLOAT(-0.0), FLOAT(-18.37299346923828), FLOAT(167.468994140625)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(-6.422998428344727), FLOAT(0.06899997591972351), FLOAT(-22.43199920654297), FLOAT(155.4949951171875)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(-8.143997192382812), FLOAT(-0.0), FLOAT(-22.05500030517578), FLOAT(149.72998046875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(-4.977998733520508), FLOAT(-0.0), FLOAT(-20.798995971679688), FLOAT(167.01300048828125)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(5.649999618530273), FLOAT(0.0), FLOAT(-21.718994140625), FLOAT(198.66497802734375)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(4.065999984741211), FLOAT(0.0), FLOAT(-20.643997192382812), FLOAT(190.9019775390625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(3.5769996643066406), FLOAT(0.09599998593330383), FLOAT(-18.416000366210938), FLOAT(191.24896240234375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(-6.361000061035156), FLOAT(-0.0), FLOAT(-19.95800018310547), FLOAT(160.14599609375)])
    CallFunction("chr_set_pos", [INT(149), FLOAT(-3.7129993438720703), FLOAT(-0.0), FLOAT(-21.850997924804688), FLOAT(164.02294921875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-8.027000427246094), FLOAT(-0.0), FLOAT(-20.063995361328125), FLOAT(155.0050048828125)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(4.618999481201172), FLOAT(0.09599998593330383), FLOAT(-17.62299346923828), FLOAT(189.97796630859375)])
    CallFunction("chr_set_pos", [INT(104), FLOAT(0.0), FLOAT(-0.0), FLOAT(-30.297996520996094), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(-2.3339996337890625), FLOAT(-0.0), FLOAT(-33.082000732421875), FLOAT(11.233997344970703)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(0.0), FLOAT(5.011999130249023), FLOAT(-36.43299865722656), FLOAT(0.0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(10.656997680664062), FLOAT(0.0), FLOAT(-24.050994873046875), FLOAT(240.720947265625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(9.241996765136719), FLOAT(0.0), FLOAT(-22.665000915527344), FLOAT(231.44598388671875)])
    CallFunction("wait", [INT(0)])
    CallFunction("camera_lookat_chr", [INT(181), 'Head', FLOAT(-0.009109999984502792), FLOAT(0.0), FLOAT(-0.0), FLOAT(0.0), INT(3), LoadVar("VAR_2")])
    CallFunction("camera_rotate_chr", [INT(181), FLOAT(0.21039998531341553), FLOAT(180.78466796875), FLOAT(0.7103898525238037), FLOAT(0.0), INT(3), LoadVar("VAR_2")])
    CallFunction("camera_distance", [FLOAT(1.389319896697998), FLOAT(0.0), INT(3), LoadVar("VAR_2")])
    CallFunction("camera_fov", [FLOAT(19.0), FLOAT(0.0), INT(3), LoadVar("VAR_2")])
    CallFunction("chr_look_chr", [INT(0), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(104), INT(0)])
    CallFunction("chr_look_chr", [INT(149), INT(104), INT(0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_0"), INT(0)])
    CallFunction("chr_look_reset", [LoadVar("VAR_1"), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(8.63699722290039), FLOAT(3.5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35590)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.006999999284744263), FLOAT(1.2609996795654297), FLOAT(-29.881996154785156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-20.87999725341797), FLOAT(150.75994873046875), FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9399998188018799), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.006999999284744263), FLOAT(1.2529997825622559), FLOAT(-29.884994506835938), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.43999481201172), FLOAT(156.9599609375), FLOAT(5.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1569995880126953), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(104), '<#E[9]#M_0#B_0>', INT(11), INT(40878), 'Aww. Já acabou?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#E_8#M_0#B[3]>', INT(11), INT(40879), 'Suponho que a culpa é minha por estar um pouco', INT(10), 'enferrujado demais. Vou ter que trabalhar pra afiar meus instintos', INT(10), 'de volta ao normal.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.37399959564209), FLOAT(1.1689996719360352), FLOAT(-22.222999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.35999870300293), FLOAT(88.239990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.708000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("chr_face", [INT(0), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(8), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E[9]#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E[9]#M_2#B_0'])
    CallFunction("EMO_AOZAME", [INT(0), INT(0), FLOAT(-0.04999999701976776), INT(0), FLOAT(1.0)])
    CallFunction("EMO_AOZAME", [INT(23), INT(0), INT(0), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("EMO_AOZAME", [LoadVar("VAR_0"), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("EMO_AOZAME", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("flag", [INT(34950)])
    JumpWhenFalse("Loc_142", LoadResult(0))
    CallFunction("chr_look_chr", [INT(18), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E_8#M_2#B_0><K>', 'Caramba... O Tio aqui é MESMO a escória do esgoto.'])
    CallFunction("wait_prompt", [])

    Label("Loc_142")

    CallFunction("flag", [INT(34951)])
    JumpWhenFalse("Loc_143", LoadResult(0))
    CallFunction("chr_look_chr", [INT(24), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_8#M_0#B_0><K>', 'Haha. Comparado a você, até minhas próprias artimanhas', INT(10), 'empalidecem rapidamente.'])
    CallFunction("wait_prompt", [])

    Label("Loc_143")

    CallFunction("flag", [INT(34952)])
    JumpWhenFalse("Loc_144", LoadResult(0))
    CallFunction("chr_look_chr", [INT(22), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_2#B_0><K>', 'Com tudo que o McBurn falou mal, ele com certeza subestimou', INT(10), 'o quão podre até a alma esse cara é.'])
    CallFunction("wait_prompt", [])

    Label("Loc_144")

    CallFunction("flag", [INT(34953)])
    JumpWhenFalse("Loc_145", LoadResult(0))
    CallFunction("chr_look_chr", [INT(21), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_2#B_0><K>', 'Tal depravação está no nível—não, numa escala acima', INT(10), 'e além do chefe da Oficina Negra.'])
    CallFunction("wait_prompt", [])

    Label("Loc_145")

    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_146", LoadResult(0))
    CallFunction("chr_look_chr", [INT(1), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0><K>', 'Agora vejo por que todo mundo pensa o pior dele...'])
    CallFunction("wait_prompt", [])

    Label("Loc_146")

    CallFunction("flag", [INT(34955)])
    JumpWhenFalse("Loc_147", LoadResult(0))
    CallFunction("chr_look_chr", [INT(3), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E_6#M_2#B_0><K>', 'Filho da puta... Espera até eu arrancar esse sorrisinho', INT(10), 'de deboche da sua cara feia!'])
    CallFunction("wait_prompt", [])

    Label("Loc_147")

    CallFunction("flag", [INT(34956)])
    JumpWhenFalse("Loc_148", LoadResult(0))
    CallFunction("chr_look_chr", [INT(4), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E[9]#M_2#B_0><K>', '*ofegante* *ofegante* Primeiro virar anjo, e agora isso...', INT(10), 'Como eu continuo caindo nas garras dele?'])
    CallFunction("wait_prompt", [])

    Label("Loc_148")

    CallFunction("flag", [INT(34957)])
    JumpWhenFalse("Loc_149", LoadResult(0))
    CallFunction("chr_look_chr", [INT(10), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E[I]#M_6#B_0><K>', 'Só pra deixar claro, você não teria me pegado tão', INT(10), 'fácil se eu estivesse de armadura!'])
    CallFunction("wait_prompt", [])

    Label("Loc_149")

    CallFunction("flag", [INT(34958)])
    JumpWhenFalse("Loc_150", LoadResult(0))
    CallFunction("chr_look_chr", [INT(11), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0><K>', '...Foi uma experiência válida. No sentido de que eu', INT(10), 'não vou deixar você me vitimizar uma segunda vez.'])
    CallFunction("wait_prompt", [])

    Label("Loc_150")

    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_151", LoadResult(0))
    CallFunction("chr_look_chr", [INT(19), INT(104), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(19), '<#E_8#M_2#B_0><K>', 'O velho bode é previsível o suficiente... mas nós claramente', INT(10), 'subestimamos a novata.'])
    CallFunction("wait_prompt", [])

    Label("Loc_151")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.3239994049072266), FLOAT(2.119999885559082), FLOAT(-33.10899353027344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.55999755859375), FLOAT(168.63995361328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.072999954223633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.0), FLOAT(174.199951171875), FLOAT(-0.0), INT(12), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[5,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvHookaki'])
    CallFunction("chr_set_display_name", [INT(182), 'Streamer Misteriosa'])
    Command("Cmd_text_06", [INT(182), '<#E[9#180w8[autoE8]]#M_2#B_0>', INT(11), INT(40880), '<C1>Uff. Que tenso. Acho que vou ser cancelada afinal.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#E_K#M_0#B_0>', INT(11), INT(40881), '<C1>Vixe, mas... Isso foi modo difícil pra caramba,', INT(10), "ênfase no 'pra caramba', e vocês ainda limparam tudo."])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-0.03999999165534973), FLOAT(1.2929997444152832), FLOAT(-29.884994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.919998168945312), FLOAT(51.36000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1399998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.89999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3869996070861816), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.399993896484375), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(181), 'Voz de Velho'])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0>', INT(11), INT(40882), '<C1>Agora escute aqui, Harwood! O que você pensa que tá', INT(10), 'fazendo, se infiltrando sem permissão?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(181), ''])
    CallFunction("chr_look_chr", [INT(0), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(19), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(20), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(22), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(21), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(63), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(23), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(24), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(17), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(18), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(173), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(8), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(62), INT(40801), INT(0)])
    CallFunction("chr_look_chr", [INT(149), INT(40801), INT(0)])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(143.35296630859375), FLOAT(170.0), INT(2), INT(3)])
    CallFunction("chr_face", [INT(104), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(104), INT(0), INT(-80), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B[7]>', INT(11), INT(40883), 'Oh...! Pego no flagra.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.052999988198280334), FLOAT(4.983999252319336), FLOAT(-36.498992919921875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.199996948242188), FLOAT(159.63995361328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4509992599487305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.02499999850988388), FLOAT(4.928998947143555), FLOAT(-36.47200012207031), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.55999755859375), FLOAT(164.55999755859375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6429996490478516), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlWait', INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvBtlWait', INT(1), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [LoadVar("VAR_0"), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_blend_easing", [LoadVar("VAR_1"), INT(3), INT(0)])
    CallFunction("CHR_SHOW", [INT(40801)])
    CallFunction("chr_set_color", [INT(40801), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_alpha", [INT(40801), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40801), INT(1), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(500), INT(40801), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_color", [INT(65535), INT(500), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_hsv", [INT(65535), INT(500), FLOAT(0.3700000047683716), INT(1), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    Command("Cmd_text_06", [INT(181), '<#E[7]#M_6#B_0>', INT(11), INT(40884), '<C1>O plano original era ter um cryptid especial de alto', INT(10), 'nível servindo como guardião do Quinto Domínio!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#E_6#M_6#B_0>', INT(11), INT(40885), '<C1>E ainda assim você ousa arruinar meus arranjos e furar', INT(10), 'a fila?! Explique-se!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.06999999284744263), FLOAT(2.368999481201172), FLOAT(-32.00999450683594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.079994201660156), FLOAT(167.8399658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.934000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.15399998426437378), FLOAT(2.36299991607666), FLOAT(-31.993995666503906), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(5.0)])
    CallFunction("chr_look_dir", [INT(104), INT(10), INT(-80), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(104), INT(2), 'AniEvBtlWait', FLOAT(1.5), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(104), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(104), '<#E_8#M_0#B_0>', INT(11), INT(40886), 'O que posso dizer? Eu simplesmente queria oferecer um', INT(10), 'modesto reembolso por todos os favores que você me', INT(10), 'fez.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(104), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(104), FLOAT(0.009999997913837433), INT(0), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(104), '#E[1]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42038), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(504), INT(104), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(504), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(504), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_specular", [INT(104), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(1.0), INT(0), INT(0), INT(0)])
    Command("Cmd_text_06", [INT(104), '<#E[1]#M_0#B_0>', INT(11), INT(40887), 'Assim concluo minha primeira e última aparição aqui.', INT(10), 'Faça um bom show do resto com o Simeon e', INT(10), 'eles, tá bom?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(40.57899475097656), FLOAT(120.0), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#L_7#G[6]#M_6#B_0>', INT(11), INT(40888), '<C1>P-Peraí! Se você tá querendo pagar suas', INT(10), 'dívidas, então é melhor fazer isso direito!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.02499999850988388), FLOAT(1.6539998054504395), FLOAT(-30.272994995117188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.0), FLOAT(-171.67999267578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7709999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(104), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(104), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(40889), 'Ah, é verdade. Ouvi dizer que vocês vieram salvar a Jorda', INT(10), 'de mais de uma maneira.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B_0>', INT(11), INT(40890), 'Duvido que ela aceitaria, mas como quem indicou', INT(10), 'vocês, permitam-me oferecer meus agradecimentos. Tanto pelo', INT(10), 'conserto quanto pela 4SPG dela.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#L_0#G[2]#M_2#B_0><KR>', 'Ah...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0><K>', 'Ora, não estamos educados de repente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_A#M_2#B_0><KR>', 'Eu cortaria essa gentileza performática. Ela só te coloca', INT(10), 'numa luz ainda mais duvidosa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.5360000133514404), FLOAT(1.6989998817443848), FLOAT(-30.83099365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.559999465942383), FLOAT(-146.47998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7489995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9679999351501465), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(25.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(104), '<#E[1]#M_0#B_0>', INT(11), INT(40891), 'Hahaha. É bem verdade. Muito obrigado a', INT(10), 'você também, Ulrika.'])
    CallFunction("wait", [INT(3)])
    CallFunction("chr_face", [INT(104), '#E_0#M_0#B[7]'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[1,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_0#B_0>', INT(11), INT(40892), '<C1>Er, beleza, tchauuu.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(104), '#E[1]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_se", [INT(42038), INT(1)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(-2), INT(104), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(-2), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_alpha", [INT(104), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(104), INT(2), 'AniHamakiSmokeEnd'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(0.2059999704360962), FLOAT(4.99799919128418), FLOAT(-36.44999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.55999755859375), FLOAT(160.1199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0569992065429688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.04500000178813934), FLOAT(5.000999450683594), FLOAT(-36.506988525390625), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.319999694824219), FLOAT(163.0799560546875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvRyoteSiriEnd'])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("CHR_HEAD_NO", [INT(181), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(181), '<#E[I#470wD]#M_6#B_0>', INT(11), INT(40893), '<C1>Gaaaaaah, aquele preguiçoso inútil! Como um egoísta', INT(10), 'que só olha pro próprio umbigo pode servir como Anguis sob meu', INT(10), 'mesmo mestre, eu simplesmente não entendo!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(143.333984375), FLOAT(170.0), INT(2), INT(3)])
    Command("Cmd_text_06", [INT(181), '<#E_6#M_2#B[3]>', INT(11), INT(40894), '<C1>A essa altura, eu simplesmente preciso que ela revele quem o', INT(10), 'novo sucessor do Sétimo vai—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(181), '#L[117]#G[2]#M_2#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(0.14300000667572021), FLOAT(1.4270000457763672), FLOAT(-21.990997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.759998321533203), FLOAT(31.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.692999839782715), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.028999999165534973), FLOAT(1.431999683380127), FLOAT(-21.91899871826172), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(181), '<#E_6#M_2#B_0>', INT(11), INT(40895), '<C1>E o que vocês tão olhando? Isso não é', INT(10), 'nenhum espetáculo pra ver!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(181), '<#E[7]#M_2#B_0>', INT(11), INT(40896), '<C1>Embora o nível de dificuldade tenha mudado devido a essa', INT(10), 'interjeição desnecessária, tenham certeza que os dados espirituais', INT(10), 'que coletei serão guardados para a próxima.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-1.4079999923706055), FLOAT(2.417999267578125), FLOAT(-34.194000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-38.399993896484375), FLOAT(158.44000244140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8169994354248047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.168999671936035), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    Command("Cmd_text_06", [INT(181), '<#E[6#430w7]#M_2#B_0>', INT(11), INT(40897), '<C1>Ulrika! Trate de colocar eles no lugar deles, de uma vez', INT(10), 'por todas! Agora, se me dão licença!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41013), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40801), INT(0), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-2.368000030517578), FLOAT(2.2089996337890625), FLOAT(-33.03498840332031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-17.040000915527344), FLOAT(-65.0), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.689999580383301), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.959999084472656), FLOAT(-69.72000122070312), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[4,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(182), '<#E[5#300w8[autoE8]]#M_0#B_0>', INT(11), INT(40898), '<C1>Ah, eu tô morrendo. O Prof tá estressaaado. É o que', INT(10), 'ele ganha por tentar peitar o Tio, né.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("Cmd_text_06", [INT(182), '<#E[9]#M_2#B_0>', INT(11), INT(40899), '<C1>...Ops. Quase esqueci de novo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(182), ''])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    CallFunction("chr_turn_to", [INT(191), FLOAT(5.729000091552734), FLOAT(120.0), INT(2), INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-2.3429994583129883), FLOAT(2.2069997787475586), FLOAT(-33.14299011230469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.399993896484375), FLOAT(-165.3599853515625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7899999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0939998626708984), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(149), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(149), '#E_2#M_2#B_0'])
    CallFunction("effect_set_alpha", [INT(191), INT(3), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("game_unlock_timely_words", [INT(602)])
    CallFunction("ui_chr_name_visual", [INT(0), 'cvis3_c5123', INT(300), INT(540), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("effect_stop", [INT(191), INT(3), INT(0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    CallFunction("SOUND_PLAY_BGM", [INT(2466), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("sound_play_se", [INT(41577), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_0#B_0>', INT(11), INT(40900), '<C6>E aí, galera?! É o seu-roboros, meu-roboros,', INT(10), 'NOSSO-roboros! ♪'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00455', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(182), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(182), INT(25), INT(0)])
    CallFunction("wait_f", [INT(80)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait', FLOAT(0.7999999523162842), INT(1)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(182), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(-2.3849992752075195), FLOAT(2.1539993286132812), FLOAT(-33.10099792480469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.199996948242188), FLOAT(154.39996337890625), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.434999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.23999786376953), FLOAT(162.239990234375), FLOAT(3.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[2,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#L[0#260w1#80w0[autoL0]]#G[2]#M_0#B_0>', INT(11), INT(40901), '<C1>Sou eu, sua garota-rika, Ulrika, a <C6>Artesã das Palavras</C>!', INT(10), "Meu título TÍTULO é 'a Influencer', no entanto."])
    CallFunction("wait", [FLOAT(2.6999998092651367)])
    CallFunction("CHR_HEAD_NO", [INT(182), FLOAT(1.299999713897705), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[1#120w0[autoE0]]#M_0#B_0>', INT(11), INT(40902), '<C1>Cês tão ligados na Anguis número dois, o Abismo Azure? Ela', INT(10), 'foi a inspo por trás da minha estreia em stream, e uau,', INT(10), 'eu estourei muito depois disso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("EMO_PA", [INT(191), INT(0), FLOAT(0.8499999046325684), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-2.3509998321533203), FLOAT(2.192999839782715), FLOAT(-33.1409912109375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.359996795654297), FLOAT(-173.75994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.182999610900879), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.616999626159668), INT(15), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(191), '#L[6,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00400'])
    Command("Cmd_text_06", [INT(182), '<#E_K#M_2#B_0>', INT(11), INT(40903), '<C1>Ah, mas só pra avisar, não uso minhas <C6>Palavras de Poder</C>', INT(10), 'enquanto tô ao vivo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[8#280w0#50w5]#M_0#B_0>', INT(11), INT(40904), '<C1>Isso seria mó vacilo com os outros streamers por aí.', INT(10), 'Tipo o Canal da Cattleya, por exemplo. ♪'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M[2]#B_0#H[1]><KR>', '...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M[2]#B_0><K>', '(Quais as chances...?)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("flag", [INT(34950)])
    AssignVar("VAR_6", LoadResult(0))
    CallFunction("flag", [INT(34951)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_6")
    CallFunction("flag", [INT(34952)])
    AssignVar("VAR_6", LoadResult(0))
    CallFunction("flag", [INT(34953)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")
    CallFunction("flag", [INT(34954)])
    AssignVar("VAR_6", LoadResult(0))
    CallFunction("flag", [INT(34955)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    CallFunction("flag", [INT(34956)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    CallFunction("flag", [INT(34957)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    CallFunction("flag", [INT(34958)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    CallFunction("flag", [INT(34959)])
    AssignVar("VAR_6", or3(TopVar("VAR_6"), LoadResult(0)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvDisarm'])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait'])
    JumpWhenFalse("Loc_152", or2(or2(LoadVar("VAR_3"), isfalse(LoadVar("VAR_4"))), isfalse(LoadVar("VAR_5"))))
    CallFunction("camera_lookat", [FLOAT(5.58799934387207), FLOAT(1.5999999046325684), FLOAT(-21.698997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.679998397827148), FLOAT(-15.799999237060547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0329999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', '...De qualquer forma, você definitivamente parece tender mais pro', INT(10), 'lado sensato.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_K#M_2#B_0>', 'Quer provar que tô certo, então jure, dentro ou', INT(10), 'fora desse mundo virtual, que você vai acabar com', INT(10), 'esse truque de lavagem cerebral.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_153')

    Label("Loc_152")

    JumpWhenFalse("Loc_154", or2(or2(isfalse(LoadVar("VAR_3")), LoadVar("VAR_4")), isfalse(LoadVar("VAR_5"))))
    CallFunction("camera_lookat", [FLOAT(-6.4029998779296875), FLOAT(1.6119999885559082), FLOAT(-22.41199493408203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.239997863769531), FLOAT(-8.520000457763672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_0#B_0>', '...Em todo caso, posso dizer com alguma certeza que', INT(10), 'você é do tipo com quem podemos argumentar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(20), '<#L_0#G[3]#M_0#B_0>', 'Se isso é verdade, então jure pela sua vida nunca mais usar esse', INT(10), 'truque. Isso ser uma realidade virtual não torna a coisa', INT(10), 'menos desprezível!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_153')

    Label("Loc_154")

    JumpWhenFalse("Loc_155", or2(or2(isfalse(LoadVar("VAR_3")), isfalse(LoadVar("VAR_4"))), LoadVar("VAR_5")))
    CallFunction("camera_lookat", [FLOAT(-0.12799996137619019), FLOAT(1.561999797821045), FLOAT(-21.947998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.119998931884766), FLOAT(-6.35999870300293), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '...Bem, uma coisa é certa: você parece uma', INT(10), 'garota bem razoável.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', 'E você pode provar isso jurando não usar esse', INT(10), 'truque barato na gente nunca mais. Isso ser uma realidade', INT(10), 'virtual não faz diferença.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_153')

    Label("Loc_155")

    JumpWhenFalse("Loc_156", or2(LoadVar("VAR_3"), LoadVar("VAR_4")))
    CallFunction("camera_lookat", [FLOAT(5.58799934387207), FLOAT(1.5999999046325684), FLOAT(-21.698997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.679998397827148), FLOAT(-15.799999237060547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0329999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', '...De qualquer forma, você definitivamente parece tender mais pro', INT(10), 'lado sensato.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-6.4029998779296875), FLOAT(1.6119999885559082), FLOAT(-22.41199493408203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.239997863769531), FLOAT(-8.520000457763672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(20), '<#L_0#G[3]#M_0#B_0>', 'Se isso é verdade, então jure pela sua vida nunca mais usar esse', INT(10), 'truque. Isso ser uma realidade virtual não torna a coisa', INT(10), 'menos desprezível!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_153')

    Label("Loc_156")

    JumpWhenFalse("Loc_157", or2(LoadVar("VAR_3"), LoadVar("VAR_5")))
    CallFunction("camera_lookat", [FLOAT(5.58799934387207), FLOAT(1.5999999046325684), FLOAT(-21.698997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.679998397827148), FLOAT(-15.799999237060547), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0329999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(23), '<#E[1]#M_2#B_0>', '...De qualquer forma, você definitivamente parece tender mais pro', INT(10), 'lado sensato.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.12799996137619019), FLOAT(1.561999797821045), FLOAT(-21.947998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.119998931884766), FLOAT(-6.35999870300293), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', 'E você pode provar isso jurando não usar esse', INT(10), 'truque barato na gente nunca mais. Isso ser uma realidade', INT(10), 'virtual não faz diferença.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_153')

    Label("Loc_157")

    JumpWhenFalse("Loc_153", or2(LoadVar("VAR_4"), LoadVar("VAR_5")))
    CallFunction("camera_lookat", [FLOAT(-6.4029998779296875), FLOAT(1.6119999885559082), FLOAT(-22.41199493408203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.239997863769531), FLOAT(-8.520000457763672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(20), '<#E[1]#M_0#B_0>', '...Em todo caso, posso dizer com alguma certeza que', INT(10), 'você é do tipo com quem podemos argumentar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.12799996137619019), FLOAT(1.561999797821045), FLOAT(-21.947998046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.119998931884766), FLOAT(-6.35999870300293), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', 'E você pode provar isso jurando não usar esse', INT(10), 'truque barato na gente nunca mais. Isso ser uma realidade', INT(10), 'virtual não faz diferença.'])
    CallFunction("wait_prompt", [])

    Label("Loc_153")

    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0#H[0]'])
    CallFunction("chr_face", [INT(182), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#L_0#G[2]#M_2#B_0'])
    CallFunction("flag", [INT(34954)])
    JumpWhenFalse("Loc_158", LoadResult(0))
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#L_7#G[2]#M_2#B_0><K>', 'Ah...'])
    CallFunction("wait_prompt", [])

    Label("Loc_158")

    CallFunction("flag", [INT(34953)])
    JumpWhenFalse("Loc_159", LoadResult(0))
    CallFunction("chr_look_chr", [INT(1), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_2#B_0><K>', 'Rean...'])
    CallFunction("wait_prompt", [])

    Label("Loc_159")

    CallFunction("flag", [INT(34952)])
    JumpWhenFalse("Loc_160", LoadResult(0))
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(22), '<#E_8#M_A#B_0><K>', 'Lá vai ele...'])
    CallFunction("wait_prompt", [])

    Label("Loc_160")

    CallFunction("flag", [INT(34956)])
    JumpWhenFalse("Loc_161", LoadResult(0))
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_A#B_0><K>', 'Van...'])
    CallFunction("wait_prompt", [])

    Label("Loc_161")

    CallFunction("flag", [INT(34958)])
    JumpWhenFalse("Loc_162", LoadResult(0))
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_A#B_0><K>', 'Van...'])
    CallFunction("wait_prompt", [])

    Label("Loc_162")

    CallFunction("flag", [INT(34959)])
    JumpWhenFalse("Loc_163", LoadResult(0))
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(19), '<#E[9]#M_0#B_0><K>', 'Hihi...'])
    CallFunction("wait_prompt", [])

    Label("Loc_163")

    CallFunction("flag", [INT(34955)])
    JumpWhenFalse("Loc_164", LoadResult(0))
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(3), '<#E[3]#M_2#B_0><K>', 'Tsc... Não teria sido problema se eu tivesse me mantido', INT(10), 'mais em dia com meu treinamento.'])
    CallFunction("wait_prompt", [])

    Label("Loc_164")

    CallFunction("flag", [INT(34957)])
    JumpWhenFalse("Loc_165", LoadResult(0))
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0><K>', '*suspiro* Parte disso é culpa minha por ter vacilado.'])
    CallFunction("wait_prompt", [])

    Label("Loc_165")

    CallFunction("flag", [INT(34950)])
    JumpWhenFalse("Loc_166", LoadResult(0))
    CallFunction("chr_look_chr", [INT(18), INT(23), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(18), '<#E[9]#M_2#B_0><K>', 'Blegh... Eu dei uma bobeada lá também.'])
    CallFunction("wait_prompt", [])

    Label("Loc_166")

    CallFunction("flag", [INT(34951)])
    JumpWhenFalse("Loc_167", LoadResult(0))
    CallFunction("chr_look_chr", [INT(24), INT(23), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(24), '<#E_0#M[2]#B_0><K>', '(...Hmph.)'])
    CallFunction("wait_prompt", [])

    Label("Loc_167")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-2.3259992599487305), FLOAT(2.11299991607666), FLOAT(-33.09098815917969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.84000015258789), FLOAT(-138.9599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0819997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.439998626708984), FLOAT(-144.5999755859375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[5,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(182), '<#E[9#230w8[autoE8]]#M_2#B_0>', INT(11), INT(40905), '<C1>Ah, você tem MUITA razão. Tipo, juro pela Deusa?', INT(10), 'Até eu fiquei olhando torto pro quão paia foi aquilo.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00225'])
    Command("Cmd_text_06", [INT(182), '<#E[G]#M_2#B_0>', INT(11), INT(40906), '<C1>Então deixa eu aceitar a derrota e me desculpar, beleza?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E[3]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00225End'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-2.3439998626708984), FLOAT(2.1579999923706055), FLOAT(-33.082000732421875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.55999755859375), FLOAT(-171.8800048828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.244999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.626999855041504), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_1"), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [LoadVar("VAR_0"), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_look_pos", [LoadVar("VAR_1"), FLOAT(-2.3350000381469727), FLOAT(2.1569995880126953), FLOAT(-33.149993896484375), FLOAT(0.5)])
    CallFunction("chr_face", [INT(191), '#L[2,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#E_2#M_0#B_0>', INT(11), INT(40907), '<C1>Vou garantir que vou caprichar nas próximas <C5>Palavras de Poder', INT(10), 'brabas</C> que eu mandar pra vocês! ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00450', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(182), INT(3), INT(0)])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("wait", [INT(0)])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_4#B_0>', INT(11), INT(40908), '<C6>Até lá, fiquem ligados! Não esqueçam de curtir, comentar', INT(10), 'e se inscrever! ❤'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("sound_stop_bgm", [INT(6), INT(0)])
    CallFunction("camera_lookat", [FLOAT(-2.3489999771118164), FLOAT(1.116999626159668), FLOAT(-33.17999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.5999999046325684), FLOAT(-173.1199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.333000183105469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.865997314453125), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(-2), INT(191), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("camera_lookat", [FLOAT(-0.18000000715255737), FLOAT(1.4119997024536133), FLOAT(-21.982994079589844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.399993896484375), FLOAT(-28.719993591308594), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.3759994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.271999359130859), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(191), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(191), '<#E_0#M_0#B_0>', INT(11), INT(40909), '<C1>Guardiões derrotados. Grim Garten, Quinto Domínio:', INT(10), 'Liberação Assegurada.'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(8), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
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
    CallFunction("chr_look_dir", [INT(0), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(1), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(2), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(3), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(4), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(5), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(6), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(8), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(10), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(11), INT(40), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(19), INT(40), INT(0), FLOAT(0.5)])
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
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(191), ''])
    Command("SetAnimation", [INT(149), INT(2), 'AniEvPhoneTalk'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(-3.6419992446899414), FLOAT(1.6289997100830078), FLOAT(-21.86499786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.279998779296875), FLOAT(11.84000015258789), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.744999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9419999122619629), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(3.5)])
    Command("Cmd_text_06", [INT(149), '<#E_2#M_2#B_0>', INT(11), INT(40910), '...Al-Fayed aqui. Confirmei a presença do', INT(10), 'Quebrador de Juramentos e atualizei sua avaliação de ameaça.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("flag", [INT(32240)])
    AssignVar("VAR_6", LoadResult(0))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_168", or2(TopVar("VAR_6"), isfalse(LoadResult(0))))
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0><K>', '(Será que acabei de ver o passado como poderia ter sido? Ou foi', INT(10), 'algum tipo de reescrita em pequena escala?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B[3]><K>', '(Não acho que tenha a ver com o Garten ficando todo', INT(10), 'macabro. Acho que deve ter mesmo alguma coisa', INT(10), 'escondida aqui.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_168")

    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x34873
    set_current_function("SB_05G_02_01_END")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5013), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The last event in each domain of the Grim Garden', UNDEF(0x0), INT(10), UNDEF(0x0), 'will trigger according to your progress in the main', UNDEF(0x0), INT(10), UNDEF(0x0), 'story.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Even if they didn't occur in this timeline, in the Grim", UNDEF(0x0), INT(10), UNDEF(0x0), 'Garten, Van and company can <C2>experience alternate', UNDEF(0x0), INT(10), UNDEF(0x0), 'pasts <C1>like the one just seen.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(36706), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(36707), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9103), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9125), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9111), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9109), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9126), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(9127), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_05G_02_01_END

    CallFunction("event_reset_allskip", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5013), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("set_flag", [INT(620)])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(1)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("flag", [INT(32240)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_169", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("set_flag", [INT(34960)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), INT(-1), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>O último evento em cada domínio do Grim Garten', INT(10), 'será acionado de acordo com seu progresso na história', INT(10), 'principal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Mesmo se não ocorreram nesta linha do tempo, no Grim', INT(10), 'Garten, Van e companhia podem <C2>vivenciar passados', INT(10), 'alternativos <C1>como o que acabaram de ver.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])

    Label("Loc_169")

    CallFunction("reset_flag", [INT(34950)])
    CallFunction("reset_flag", [INT(34951)])
    CallFunction("reset_flag", [INT(34952)])
    CallFunction("reset_flag", [INT(34953)])
    CallFunction("reset_flag", [INT(34954)])
    CallFunction("reset_flag", [INT(34955)])
    CallFunction("reset_flag", [INT(34956)])
    CallFunction("reset_flag", [INT(34957)])
    CallFunction("reset_flag", [INT(34958)])
    CallFunction("reset_flag", [INT(34959)])
    CallFunction("flag", [INT(36706)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(36707)])
    JumpWhenFalse("Loc_170", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("reset_flag", [INT(9103)])
    CallFunction("reset_flag", [INT(9125)])
    CallFunction("reset_flag", [INT(9111)])
    CallFunction("reset_flag", [INT(9109)])
    CallFunction("reset_flag", [INT(9126)])
    CallFunction("reset_flag", [INT(9127)])

    Label("Loc_170")

    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34c7f
    set_current_function("FD_BOSS_IN_05")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6095), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_05

    CallFunction("EVENT_BEGIN", [INT(6095)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34cac
    set_current_function("FD_BOSS_IN_05_END")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(33540), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(33544), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(53.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(53.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_05_END

    CallFunction("flag", [INT(33540)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33544)])
    JumpWhenFalse("Loc_171", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(5.5), FLOAT(53.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])
    JUMP('Loc_172')

    Label("Loc_171")

    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(5.5), FLOAT(53.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])

    Label("Loc_172")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x34dcd
    set_current_function("FD_BTL_05_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6010), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(33544), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(18), UNDEF(0x0), INT(24), UNDEF(0x0), INT(22), UNDEF(0x0), INT(21), UNDEF(0x0), INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_05_00

    CallFunction("EVENT_BEGIN", [INT(6010)])
    CallFunction("flag", [INT(33544)])
    JumpWhenFalse("Loc_173", LoadResult(0))
    CallFunction("reset_flag", [INT(34950)])
    CallFunction("reset_flag", [INT(34951)])
    CallFunction("reset_flag", [INT(34952)])
    CallFunction("reset_flag", [INT(34953)])
    CallFunction("reset_flag", [INT(34954)])
    CallFunction("reset_flag", [INT(34955)])
    CallFunction("reset_flag", [INT(34956)])
    CallFunction("reset_flag", [INT(34957)])
    CallFunction("reset_flag", [INT(34958)])
    CallFunction("reset_flag", [INT(34959)])
    CallFunction("party_copy", [INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_separate", [LoadVar("VAR_0"), INT(3)])
    AssignVar("VAR_1", UNDEF(0x0))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_174", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))

    Label("Loc_176")

    JumpWhenFalse("Loc_174", INT(1))
    Command("Cmd_party_0C", [INT(3), INT(4), INT(18), INT(24), INT(22), INT(21), INT(1), INT(3), INT(4), INT(10), INT(11), INT(19)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    JumpWhenFalse("Loc_175", nonequal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    JUMP('Loc_174')

    Label("Loc_175")

    JUMP('Loc_176')

    Label("Loc_174")

    CallFunction("party_separate", [LoadVar("VAR_1"), INT(3)])
    JumpWhenFalse("Loc_177", or3(equal(LoadVar("VAR_0"), INT(18)), equal(LoadVar("VAR_1"), INT(18))))
    CallFunction("set_flag", [INT(34950)])

    Label("Loc_177")

    JumpWhenFalse("Loc_178", or3(equal(LoadVar("VAR_0"), INT(24)), equal(LoadVar("VAR_1"), INT(24))))
    CallFunction("set_flag", [INT(34951)])

    Label("Loc_178")

    JumpWhenFalse("Loc_179", or3(equal(LoadVar("VAR_0"), INT(22)), equal(LoadVar("VAR_1"), INT(22))))
    CallFunction("set_flag", [INT(34952)])

    Label("Loc_179")

    JumpWhenFalse("Loc_180", or3(equal(LoadVar("VAR_0"), INT(21)), equal(LoadVar("VAR_1"), INT(21))))
    CallFunction("set_flag", [INT(34953)])

    Label("Loc_180")

    JumpWhenFalse("Loc_181", or3(equal(LoadVar("VAR_0"), INT(1)), equal(LoadVar("VAR_1"), INT(1))))
    CallFunction("set_flag", [INT(34954)])

    Label("Loc_181")

    JumpWhenFalse("Loc_182", or3(equal(LoadVar("VAR_0"), INT(3)), equal(LoadVar("VAR_1"), INT(3))))
    CallFunction("set_flag", [INT(34955)])

    Label("Loc_182")

    JumpWhenFalse("Loc_183", or3(equal(LoadVar("VAR_0"), INT(4)), equal(LoadVar("VAR_1"), INT(4))))
    CallFunction("set_flag", [INT(34956)])

    Label("Loc_183")

    JumpWhenFalse("Loc_184", or3(equal(LoadVar("VAR_0"), INT(10)), equal(LoadVar("VAR_1"), INT(10))))
    CallFunction("set_flag", [INT(34957)])

    Label("Loc_184")

    JumpWhenFalse("Loc_185", or3(equal(LoadVar("VAR_0"), INT(11)), equal(LoadVar("VAR_1"), INT(11))))
    CallFunction("set_flag", [INT(34958)])

    Label("Loc_185")

    JumpWhenFalse("Loc_186", or3(equal(LoadVar("VAR_0"), INT(19)), equal(LoadVar("VAR_1"), INT(19))))
    CallFunction("set_flag", [INT(34959)])

    Label("Loc_186")

    POP(8)

    Label("Loc_173")

    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35277
    set_current_function("FD_BTL_05_00_END")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_05_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

#Instructions FD_BTL_05_00_END

    CallFunction("party_change", [INT(3)])
    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_05_00', INT(262144), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x352bc
    set_current_function("FD_BTL_05_01")
    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(6011), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_05_01

    CallFunction("party_change", [INT(8)])
    CallFunction("EVENT_BEGIN", [INT(6011)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x352fe
    set_current_function("FD_BTL_05_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34950), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34951), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34952), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34953), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34954), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34955), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34956), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34957), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34958), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34959), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_05_01_END

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("reset_flag", [INT(34950)])
    CallFunction("reset_flag", [INT(34951)])
    CallFunction("reset_flag", [INT(34952)])
    CallFunction("reset_flag", [INT(34953)])
    CallFunction("reset_flag", [INT(34954)])
    CallFunction("reset_flag", [INT(34955)])
    CallFunction("reset_flag", [INT(34956)])
    CallFunction("reset_flag", [INT(34957)])
    CallFunction("reset_flag", [INT(34958)])
    CallFunction("reset_flag", [INT(34959)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x353f7
    set_current_function("QSM103_00_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(7855), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44099998474121094), UNDEF(0x0), FLOAT(1.4759998321533203), UNDEF(0x0), FLOAT(-5.158998489379883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.205999374389648), UNDEF(0x0), FLOAT(-175.7469482421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7230000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.28600001335144043), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-6.798999786376953), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35590), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [FLOAT(80.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0)],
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
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A fearsome foe is prowling around.', UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM103_00_00

    CallFunction("EVENT_BEGIN", [INT(7855)])
    CallFunction("camera_lookat", [FLOAT(0.44099998474121094), FLOAT(1.4759998321533203), FLOAT(-5.158998489379883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.205999374389648), FLOAT(-175.7469482421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.7230000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(65533), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.28600001335144043), FLOAT(-0.0), FLOAT(-6.798999786376953), FLOAT(180.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35590)])
    CallFunction("DOF_ON", [FLOAT(80.0), FLOAT(1.0)])
    CallFunction("CHR_SETARM", [INT(65533), INT(0), FLOAT(1.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Um inimigo temível está rondando.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSM103_00_00_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x356e5
    set_current_function("QSM103_00_00_END")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSM103_00_00', UNDEF(0x0), 'btl_FD_00_01_00', UNDEF(0x0), INT(262144), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(34935), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.663999557495117), UNDEF(0x0), FLOAT(17.503997802734375), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM103_00_00_END

    CallFunction("QSM103_00_00_SELECT_00", [])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_187", equal(LoadResult(0), INT(0)))
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSM103_00_00', 'btl_FD_00_01_00', INT(262144), INT(0)])
    JUMP('Loc_188')

    Label("Loc_187")

    CallFunction("reset_flag", [INT(34935)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(2.663999557495117), FLOAT(17.503997802734375), INT(180)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])

    Label("Loc_188")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x357d0
    set_current_function("QSM103_00_00_SELECT_00")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Exterminate', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions QSM103_00_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_189", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Exterminar', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Deixar pra lá', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_190", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_191')

    Label("Loc_190")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_191")

    POP(4)

    Label("Loc_189")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35922
    set_current_function("QSM103_00_01")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(7856), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM103_00_01

    CallFunction("EVENT_BEGIN", [INT(7856)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3594f
    set_current_function("QSM103_00_01_END")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-22.699996948242188), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSM103_00_01_END

    CallFunction("QuestBattleResult", [INT(62)])
    CallFunction("QuestEnd", [INT(62)])
    CallFunction("set_flag", [INT(620)])
    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(-0.0), FLOAT(-22.699996948242188), FLOAT(180.0)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()