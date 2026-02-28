from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "c1900",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AnnounceVoice",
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
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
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
	name= "CN_05_00_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_05_00_03_END",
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
	name= "EMO_HIYAASE",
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
	name= "EV_04_14_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_079",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_080",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Gaya_A_081",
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
	name= "LPST_setting",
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
	name= "LP_Control_Room",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "LP_To_C1800",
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
	name= "QSV212_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV212_04_00_SELECT_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "SET_TALK_FLAG",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "TALK_BEGIN",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(4.0)],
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
	name= "TEST_LookPoint",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_02C_2_01_MISSY_MEESH",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_02C_2_01_SASHA_ARIYA_FREDERICA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_ARIYA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_CYNDI",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_DENIS",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_FREDERICA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_GIULIETTA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MEESH",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MISSY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MISSY_STAFF",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_ROSIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_SASHA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_0",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_10",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_14_NIGHT",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_15_NIGHT",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_16_NIGHT",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_17_NIGHT",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_7",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_8",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_mobnpc_setting_9",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ARIYA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_CYNDI",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_DENIS",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_FREDERICA",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_MISSY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_ROSIE",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_npc_setting_SASHA",
	input_args  = [],
	output_args = [],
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
	name= "chr_attach_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_start_eye_dart",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_turn_to_fit_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(3)],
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
	name= "event_get_mode",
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
	name= "map_group_set_noload",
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
	name= "map_set_light_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "map_set_shadow_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "screen_monotone_set_preset",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "sound_play_voice3D",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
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
	name= "sound_wait_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
#original file addr: 0x13160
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
#original file addr: 0x13172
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
#original file addr: 0x13188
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
#original file addr: 0x1319e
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
#original file addr: 0x131b4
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
#original file addr: 0x131ca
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
#original file addr: 0x131f4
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
#original file addr: 0x13219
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
#original file addr: 0x13234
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
#original file addr: 0x1324f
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
#original file addr: 0x13274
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
#original file addr: 0x13294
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
#original file addr: 0x132af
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
#original file addr: 0x132ca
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
#original file addr: 0x132f4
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
#original file addr: 0x1330a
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
#original file addr: 0x1332f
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
#original file addr: 0x13368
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
#original file addr: 0x13397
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
#original file addr: 0x133c6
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
#original file addr: 0x133f5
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
#original file addr: 0x1341a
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
#original file addr: 0x1343f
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
#original file addr: 0x1345a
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
#original file addr: 0x13470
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
#original file addr: 0x13495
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
#original file addr: 0x134ba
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
#original file addr: 0x134d0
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
#original file addr: 0x134eb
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
#original file addr: 0x134f8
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
#original file addr: 0x13531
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
#original file addr: 0x1354c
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
#original file addr: 0x1356c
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
#original file addr: 0x1357e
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
#original file addr: 0x13599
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
#original file addr: 0x135af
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
#original file addr: 0x135bc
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
#original file addr: 0x135d2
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
#original file addr: 0x135e8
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
#original file addr: 0x135fe
    set_current_function("map_set_light_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(55), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_light_color

    Command("Cmd_map_37", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1362d
    set_current_function("map_set_shadow_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(57), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_shadow_color

    Command("Cmd_map_39", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13657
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
#original file addr: 0x13672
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
#original file addr: 0x1368d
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
#original file addr: 0x136b2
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
#original file addr: 0x136d2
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
#original file addr: 0x136f2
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
#original file addr: 0x1372b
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
#original file addr: 0x13750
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
#original file addr: 0x13775
    set_current_function("chr_attach_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(77), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_play_animeclip

    Command("Cmd_characters_4D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x137a4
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
#original file addr: 0x137bf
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
#original file addr: 0x137df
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
#original file addr: 0x1380e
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
#original file addr: 0x13833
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
#original file addr: 0x1384e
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
#original file addr: 0x13882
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
#original file addr: 0x13898
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x138d7
    set_current_function("EMO_WAIT")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WAIT

    CallFunction("chr_wait_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x138f6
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
#original file addr: 0x13925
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
#original file addr: 0x13945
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
#original file addr: 0x1396f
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
#original file addr: 0x1398a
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
#original file addr: 0x139b4
    set_current_function("TALK_END")
    add_struct(
	id = 120,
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
#original file addr: 0x139fd
    set_current_function("SET_TALK_FLAG")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetTalkFlag', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SET_TALK_FLAG

    CallFunctionFromAnotherScript("system", "SetTalkFlag", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13a1c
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
#original file addr: 0x13a34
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
#original file addr: 0x13a4c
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
#original file addr: 0x13a6b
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
#original file addr: 0x13a92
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
#original file addr: 0x13aaa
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
#original file addr: 0x13ace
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
#original file addr: 0x13aee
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
#original file addr: 0x13af7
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
#original file addr: 0x13b04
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
#original file addr: 0x13b24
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
#original file addr: 0x13b31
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
#original file addr: 0x13b47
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
#original file addr: 0x13b5d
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
#original file addr: 0x13b82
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
#original file addr: 0x13ba2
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
#original file addr: 0x13baf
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
#original file addr: 0x13bc5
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
#original file addr: 0x13bea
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
#original file addr: 0x13c0a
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
#original file addr: 0x13c34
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
#original file addr: 0x13c4a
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
#original file addr: 0x13c5c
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
#original file addr: 0x13c6e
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
#original file addr: 0x13c93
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
#original file addr: 0x13cc2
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
#original file addr: 0x13ce7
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
#original file addr: 0x13d3e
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
#original file addr: 0x13d95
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
#original file addr: 0x13dc9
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
#original file addr: 0x13df3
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
#original file addr: 0x13e27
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
#original file addr: 0x13e42
    set_current_function("sound_play_voice3D")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice3D

    Command("Cmd_sound_21", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13e8a
    set_current_function("sound_wait_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_wait_voice

    Command("Cmd_sound_25", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13ea5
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
#original file addr: 0x13ee5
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
#original file addr: 0x13efb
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
#original file addr: 0x13f1b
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
#original file addr: 0x13f40
    set_current_function("screen_monotone_set_preset")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetMonoToneFilterPresetParam', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_monotone_set_preset

    CallFunctionFromAnotherScript("system", "SetMonoToneFilterPresetParam", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13f69
    set_current_function("CROSS_FADE")
    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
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
#original file addr: 0x13fa9
    set_current_function("DOF_ON")
    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 149,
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
#original file addr: 0x14057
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
#original file addr: 0x1408d
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_RESET

    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_look_dir", [LoadVar("PARAM_1"), FLOAT(0.0), FLOAT(0.0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x140d6
    set_current_function("CHR_SHOW")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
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
#original file addr: 0x14115
    set_current_function("CHR_ERASE")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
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
#original file addr: 0x14154
    set_current_function("CHR_DISABLE")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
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
#original file addr: 0x14193
    set_current_function("CHR_SET_POS_REL")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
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
#original file addr: 0x14208
    set_current_function("REINIT_MAPOBJ_GROUP_NOLOAD")
    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions REINIT_MAPOBJ_GROUP_NOLOAD

    CallFunction("map_group_set_noload", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14227
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 110,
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
#original file addr: 0x142be
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 116,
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
#original file addr: 0x1434d
    set_current_function("Init")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(220), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = ['t_npc_c1900_ex02-2', UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = ['t_npc_c1900', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("global_work", [INT(220)])
    JumpWhenFalse("Loc_4", equal(LoadResult(0), INT(3080)))
    AssignVar("VAR_0", ')：▼２部ヴァン2-1（２日目午後）の状況をロード')
    CallFunction("global_work", [INT(220)])
    AssignVar("VAR_1", LoadResult(0))
    AssignVar("VAR_2", '★★★追憶の台座から再生⇒npc_table差し替え：EVENTID(')
    POP2(3)
    CallFunction("map_load_npc_table", ['t_npc_c1900_ex02-2'])
    JUMP('Loc_5')

    Label("Loc_4")

    CallFunction("map_load_npc_table", ['t_npc_c1900'])

    Label("Loc_5")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x143cd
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

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(19702), UNDEF(0x0)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(19702), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(5.349998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_6", LoadResult(0))
    CallFunction("flag", [INT(19702)])
    JumpWhenFalse("Loc_6", LoadResult(0))
    CallFunction("reset_flag", [INT(19702)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(-0.0), FLOAT(5.349998474121094), FLOAT(0.0)])

    Label("Loc_6")

    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_7", isfalse(LoadResult(0)))

    Label("Loc_7")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1449a
    set_current_function("LPST_setting")
#Instructions LPST_setting

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x144a3
    set_current_function("OBJECT_setting")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = ['TEST_LookPoint', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = ['TEST_LookPoint', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32478), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['Yatai', UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = ['TEST_LookPoint', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = ['TEST_LookPoint', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32478), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = ['Yatai', UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("map_set_lookpoint_enable", ['TEST_LookPoint', INT(1)])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_8", LoadResult(0))
    CallFunction("map_set_lookpoint_enable", ['TEST_LookPoint', INT(0)])
    CallFunction("flag", [INT(32478)])
    JumpWhenFalse("Loc_8", LoadResult(0))
    CallFunction("REINIT_MAPOBJ_GROUP_NOLOAD", ['Yatai'])

    Label("Loc_8")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1452f
    set_current_function("TEST_LookPoint")
    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

#Instructions TEST_LookPoint

    AssignVar("VAR_0", 'ライティングテスト')
    POP2(1)
    CallFunction("map_set_light_color", [FLOAT(10.0), FLOAT(10.0), FLOAT(10.0), FLOAT(3.0), INT(3), INT(-1)])
    CallFunction("map_set_shadow_color", [FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(3.0), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x145a0
    set_current_function("TK_npc_setting_SASHA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32422), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), INT(11906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_SASHA

    CallFunction("flag", [INT(32422)])
    JumpWhenFalse("Loc_9", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_9")

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_11")

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_12", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_12")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_13", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_13")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_14", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_14")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_15", LoadResult(0))
    JUMP('Loc_10')

    Label("Loc_15")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_10", LoadResult(0))
    CallFunction("chr_look_chr", [INT(5255), INT(11906), FLOAT(0.0)])

    Label("Loc_10")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x146ac
    set_current_function("TK_npc_setting_ARIYA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32283), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32171), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), INT(5255), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_ARIYA

    CallFunction("flag", [INT(32283)])
    JumpWhenFalse("Loc_16", LoadResult(0))
    JUMP('Loc_17')

    Label("Loc_16")

    CallFunction("flag", [INT(32171)])
    JumpWhenFalse("Loc_18", LoadResult(0))
    JUMP('Loc_17')

    Label("Loc_18")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_17", LoadResult(0))
    CallFunction("chr_look_chr", [INT(11906), INT(5255), FLOAT(0.0)])

    Label("Loc_17")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14734
    set_current_function("TK_npc_setting_FREDERICA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32397), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32392), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32368), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32363), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32345), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32343), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32087), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), INT(11906), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TK_npc_setting_FREDERICA

    CallFunction("flag", [INT(32397)])
    JumpWhenFalse("Loc_19", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_19")

    CallFunction("flag", [INT(32392)])
    JumpWhenFalse("Loc_21", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_21")

    CallFunction("flag", [INT(32368)])
    JumpWhenFalse("Loc_22", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_22")

    CallFunction("flag", [INT(32363)])
    JumpWhenFalse("Loc_23", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_23")

    CallFunction("flag", [INT(32345)])
    JumpWhenFalse("Loc_24", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_24")

    CallFunction("flag", [INT(32343)])
    JumpWhenFalse("Loc_25", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_25")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_26", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_26")

    CallFunction("flag", [INT(32087)])
    JumpWhenFalse("Loc_27", LoadResult(0))
    JUMP('Loc_20')

    Label("Loc_27")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_20", LoadResult(0))
    CallFunction("chr_look_chr", [INT(11909), INT(11906), FLOAT(0.0)])

    Label("Loc_20")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14882
    set_current_function("TK_npc_setting_CYNDI")
#Instructions TK_npc_setting_CYNDI

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1488b
    set_current_function("TK_npc_setting_DENIS")
#Instructions TK_npc_setting_DENIS

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14894
    set_current_function("TK_npc_setting_MISSY")
#Instructions TK_npc_setting_MISSY

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1489d
    set_current_function("TK_npc_setting_ROSIE")
#Instructions TK_npc_setting_ROSIE

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148a6
    set_current_function("TK_mobnpc_setting_0")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15001), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_0

    CallFunction("chr_look_chr", [INT(65534), INT(15001), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148d0
    set_current_function("TK_mobnpc_setting_1")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15000), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_1

    CallFunction("chr_look_chr", [INT(65534), INT(15000), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x148fa
    set_current_function("TK_mobnpc_setting_3")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15004), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_3

    CallFunction("chr_look_chr", [INT(65534), INT(15004), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14924
    set_current_function("TK_mobnpc_setting_4")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_4

    CallFunction("chr_look_chr", [INT(65534), INT(15003), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1494e
    set_current_function("TK_mobnpc_setting_7")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15008), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_7

    CallFunction("chr_look_chr", [INT(65534), INT(15008), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14978
    set_current_function("TK_mobnpc_setting_8")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15007), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_8

    CallFunction("chr_look_chr", [INT(65534), INT(15007), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149a2
    set_current_function("TK_mobnpc_setting_9")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15010), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_9

    CallFunction("chr_look_chr", [INT(65534), INT(15010), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149cc
    set_current_function("TK_mobnpc_setting_10")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15009), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_10

    CallFunction("chr_look_chr", [INT(65534), INT(15009), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x149f6
    set_current_function("TK_mobnpc_setting_14_NIGHT")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15015), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_14_NIGHT

    CallFunction("chr_look_chr", [INT(65534), INT(15015), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14a20
    set_current_function("TK_mobnpc_setting_15_NIGHT")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15014), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_15_NIGHT

    CallFunction("chr_look_chr", [INT(65534), INT(15014), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14a4a
    set_current_function("TK_mobnpc_setting_16_NIGHT")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15017), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_16_NIGHT

    CallFunction("chr_look_chr", [INT(65534), INT(15017), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14a74
    set_current_function("TK_mobnpc_setting_17_NIGHT")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(15016), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions TK_mobnpc_setting_17_NIGHT

    CallFunction("chr_look_chr", [INT(65534), INT(15016), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14a9e
    set_current_function("AnnounceVoice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), 'sound.PlayAnnounceVoiceTrionMall', UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(11900), UNDEF(0x0)],
    )

#Instructions AnnounceVoice

    Command("Cmd_system_03", [INT(65534), INT(0), 'sound.PlayAnnounceVoiceTrionMall', FLOAT(-8.0), INT(11900)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14acb
    set_current_function("TK_CYNDI")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(154), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'According to the Calvard Aerospace Force, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'manned rocket launch is slated to take place the day', UNDEF(0x0), INT(10), UNDEF(0x0), 'after tomorrow.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Unfortunately, the observation deck will be closed', UNDEF(0x0), INT(10), UNDEF(0x0), 'during that time.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Trion Tower did see significant crowds during the', UNDEF(0x0), INT(10), UNDEF(0x0), 'previous two launches...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'But disappointed patrons noted that, at most, they', UNDEF(0x0), INT(10), UNDEF(0x0), 'only managed to catch a faint glimpse of light in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'distance.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'We appreciate your understanding in this matter.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(154), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The observation deck will unfortunately be closed for', UNDEF(0x0), INT(10), UNDEF(0x0), 'the upcoming manned rocket launch.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'We appreciate your understanding in this matter.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(154), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Hello, everyone—and welcome to the Trion Tower', UNDEF(0x0), INT(10), UNDEF(0x0), 'observation deck!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Trion Tower is renowned for being the highest point', UNDEF(0x0), INT(10), UNDEF(0x0), 'in all the Republic.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "As such, it's also that much closer to the hot topic of", UNDEF(0x0), INT(10), UNDEF(0x0), 'the hour: outer space! Really gets the imagination', UNDEF(0x0), INT(10), UNDEF(0x0), "flowing, doesn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(154), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Trion Tower is renowned for being the highest point', UNDEF(0x0), INT(10), UNDEF(0x0), 'in all the Republic.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12616), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "As such, it's also that much closer to the hot topic of", UNDEF(0x0), INT(10), UNDEF(0x0), 'the hour: outer space! Really gets the imagination', UNDEF(0x0), INT(10), UNDEF(0x0), "flowing, doesn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_CYNDI

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_28", LoadResult(0))
    CallFunction("flag", [INT(154)])
    JumpWhenFalse("Loc_29", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'De acordo com a Força Aeroespacial de Calvard, o', INT(10), 'lançamento do foguete tripulado está previsto para acontecer', INT(10), 'depois de amanhã.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Infelizmente, o deck de observação estará fechado', INT(10), 'durante esse período.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'A Torre Trion viu multidões significativas durante os', INT(10), 'dois lançamentos anteriores...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Mas clientes decepcionados notaram que, no máximo, eles', INT(10), 'só conseguiram captar um leve vislumbre de luz à', INT(10), 'distância.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Agradecemos sua compreensão neste assunto.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(154)])
    JUMP('Loc_30')

    Label("Loc_29")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'O deck de observação infelizmente estará fechado para', INT(10), 'o próximo lançamento de foguete tripulado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Agradecemos sua compreensão neste assunto.'])
    CallFunction("wait_prompt", [])

    Label("Loc_30")

    JUMP('Loc_31')

    Label("Loc_28")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_32", LoadResult(0))
    JUMP('Loc_31')

    Label("Loc_32")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_31", LoadResult(0))
    CallFunction("flag", [INT(154)])
    JumpWhenFalse("Loc_33", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Olá, pessoal — e bem-vindos ao deck de observação', INT(10), 'da Torre Trion!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'A Torre Trion é renomada por ser o ponto mais alto', INT(10), 'de toda a República.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Sendo assim, ela também está muito mais perto do assunto', INT(10), 'do momento: o espaço sideral! Realmente faz a imaginação', INT(10), 'fluir, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(154)])
    JUMP('Loc_31')

    Label("Loc_33")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'A Torre Trion é renomada por ser o ponto mais alto', INT(10), 'de toda a República.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12616), '<#E_0#M_0#B_0>', 'Sendo assim, ela também está muito mais perto do assunto', INT(10), 'do momento: o espaço sideral! Realmente faz a imaginação', INT(10), 'fluir, não é?'])
    CallFunction("wait_prompt", [])

    Label("Loc_31")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x14e97
    set_current_function("TK_DENIS")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Did you know there's no real concept of up OR down", UNDEF(0x0), INT(10), UNDEF(0x0), 'in space?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Wonder what that would mean for people with a fear', UNDEF(0x0), INT(10), UNDEF(0x0), 'of heights...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'I mean, not having any ground to plant your feet on is', UNDEF(0x0), INT(10), UNDEF(0x0), 'as terrifying as it gets...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I know it's kinda weird for an acrophobe like me to be", UNDEF(0x0), INT(10), UNDEF(0x0), 'working at Trion Tower...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "But I just love this place so much, man. It's worth it", UNDEF(0x0), INT(10), UNDEF(0x0), 'at the end of the day.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12617), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'All right, Dennis! You got this in the bag!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_DENIS

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_34", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Sabiam que não existe um conceito real de cima OU baixo', INT(10), 'no espaço?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Fico imaginando o que isso significaria para pessoas com medo', INT(10), 'de altura...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Digo, não ter chão nenhum para firmar os pés é', INT(10), 'o ápice do aterrorizante...'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_35')

    Label("Loc_34")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_36", LoadResult(0))
    JUMP('Loc_35')

    Label("Loc_36")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_35", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Eu sei que é meio estranho um acrofóbico como eu estar', INT(10), 'trabalhando na Torre Trion...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Mas eu simplesmente amo esse lugar, cara. Vale a pena', INT(10), 'no final das contas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12617), '<#E_0#M_0#B_0>', 'Isso aí, Dennis! Você tira isso de letra!'])
    CallFunction("wait_prompt", [])

    Label("Loc_35")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15069
    set_current_function("TK_GIULIETTA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32926), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<c457>Mwahaha! What's the matter? You haven't much", UNDEF(0x0), INT(10), UNDEF(0x0), 'time before the rocket launches!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<C2>Ugh! If we don't figure this out, we're—</C>", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Dust, yeah. But which wire do I cut...?</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<C2>You know what? You pick, and I'll snip!</C>", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Fine, fine—the blue one!</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>...All right, here goes!</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "<k>...Kid's putting on a whole one-man show.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<k>With an actual storyline, too. What an imagination...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_4#M_A#B_0>', UNDEF(0x0), "<k>Heehee. It's like we're watching a movie.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), "<k>...Wonder if my agency's looking for child actors.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32926), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Did we...do it?</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C2>Heh. Looks like red was the right choice after all.</C>', UNDEF(0x0), INT(10), UNDEF(0x0), "<C4>...Hey, but that's not the one I—</C>", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "<k>...That's a hell of an ending.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32662), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Come now, princess! Let us descend this tower', UNDEF(0x0), INT(10), UNDEF(0x0), 'together!</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<C2>I'm afraid I lack the courage to do so, good sir...</C>", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Please, have faith! Come rain or war, trust that I will', UNDEF(0x0), INT(10), UNDEF(0x0), 'do everything in my power to protect you!</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C2>Very well... I shall put my faith in you!</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[E]#M_A#B_0>', UNDEF(0x0), "<k>(Wow. She's really getting into it...)", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "<k>(Her acting's better than ever.)", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_4#M_A#B_0>', UNDEF(0x0), "<k>(Heehee. I can't say I've ever seen one person try to", UNDEF(0x0), INT(10), UNDEF(0x0), 'play two roles at once.)', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32662), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C2>So this is it...! The outside world!</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12618), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C4>Beautiful, is it not?</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_GIULIETTA

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_37", LoadResult(0))
    CallFunction("flag", [INT(32926)])
    JumpWhenFalse("Loc_38", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<c457>Mwahaha! Qual é o problema? Você não tem muito', INT(10), 'tempo antes que o foguete seja lançado!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Ugh! Se não descobrirmos isso, nós vamos—</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>Poeira, é. Mas qual fio eu corto...?</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Sabe de uma coisa? Você escolhe, e eu corto!</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>Tá bom, tá bom — o azul!</C>', INT(10), '<C2>...Beleza, lá vou eu!</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("EMO_HIYAASE", [INT(65533), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_A#B_0>', '<k>...A garota tá fazendo um show', INT(10), 'de uma atriz só.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_A#B_0>', '<k>Com um enredo de verdade e tudo. Que imaginação...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_4#M_A#B_0>', '<k>Hihi. Parece que estamos', INT(10), 'assistindo a um filme.'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_39", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(10), '<#E_2#M_A#B_0>', '<k>...Será que a minha agência', INT(10), 'tá procurando atores mirins?'])
    CallFunction("wait_prompt", [])

    Label("Loc_39")

    CallFunction("SET_TALK_FLAG", [INT(32926)])
    JUMP('Loc_40')

    Label("Loc_38")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>A gente... conseguiu?</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Heh. Parece que o vermelho era a escolha certa afinal.</C>', INT(10), '<C4>...Ei, mas não foi esse que eu—</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("flag", [INT(153)])
    JumpWhenFalse("Loc_40", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(0), '<#E_8#M_A#B_0>', '<k>...Que finalzão, hein.'])
    CallFunction("wait_prompt", [])
    CallFunction("set_flag", [INT(153)])

    Label("Loc_40")

    JUMP('Loc_41')

    Label("Loc_37")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_42", LoadResult(0))
    JUMP('Loc_41')

    Label("Loc_42")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_41", LoadResult(0))
    CallFunction("flag", [INT(32662)])
    JumpWhenFalse("Loc_43", isfalse(LoadResult(0)))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>Venha, princesa! Vamos descer', INT(10), 'esta torre juntos!</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Receio não ter coragem para tal, meu bom senhor...</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>Por favor, tenha fé! Faça chuva ou faça guerra, confie', INT(10), 'que farei tudo ao meu alcance para protegê-la!</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Muito bem... Colocarei minha fé em você!</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E[E]#M_A#B_0>', '<k>(Uau. Ela entrou mesmo no personagem...)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_A#B_0>', '<k>(A atuação dela tá melhor do que nunca.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_4#M_A#B_0>', '<k>(Hihi. Não posso dizer que já vi uma pessoa tentar', INT(10), 'fazer dois papéis ao mesmo tempo.)'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(32662)])
    JUMP('Loc_41')

    Label("Loc_43")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C2>Então é isto...! O mundo lá fora!</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12618), '<#E_0#M_0#B_0>', '<C4>Lindo, não é?</C>'])
    CallFunction("wait_prompt", [])

    Label("Loc_41")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x155e9
    set_current_function("TK_MISSY")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32944), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Meeheehee! We're holding a special event today,", UNDEF(0x0), INT(10), UNDEF(0x0), 'right here on the observation deck!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Getting us up here caused quite the hullabaloo,', UNDEF(0x0), INT(10), UNDEF(0x0), 'though! After all, having both me and Mishette on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the elevator makes for a right tight fit!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'We had to slim down just to squish in together! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MISSY

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_44", LoadResult(0))
    CallFunction("flag", [INT(32944)])
    JumpWhenFalse("Loc_45", isfalse(LoadResult(0)))
    CallFunction("TK_02C_2_01_MISSY_MEESH", [])
    JUMP('Loc_44')

    Label("Loc_45")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Mihihi! Estamos fazendo um evento especial hoje,', INT(10), 'bem aqui no deck de observação!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Foi uma confusão danada trazer a gente aqui pra cima,', INT(10), 'no entanto! Afinal, ter eu e a Mishette no', INT(10), 'elevador deixa tudo bem apertadinho!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Tivemos que emagrecer só pra nos espremer juntos! ☆'])
    CallFunction("wait_prompt", [])

    Label("Loc_44")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15702
    set_current_function("TK_MEESH")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32944), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "C'mon, everyone! Let's dance together!", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Let loose and enjoy the moment!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MEESH

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("flag", [INT(32944)])
    JumpWhenFalse("Loc_47", isfalse(LoadResult(0)))
    CallFunction("TK_02C_2_01_MISSY_MEESH", [])
    JUMP('Loc_46')

    Label("Loc_47")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Vamos lá, pessoal! Vamos dançar juntos!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Se soltem e curtam o momento!'])
    CallFunction("wait_prompt", [])

    Label("Loc_46")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x157d0
    set_current_function("TK_02C_2_01_MISSY_MEESH")
    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(12897), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! People look a bit like ants from up here,', UNDEF(0x0), INT(10), UNDEF(0x0), "don't they?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Rich or poor, strong or small—and yet it feels like', UNDEF(0x0), INT(10), UNDEF(0x0), 'they could all fit in the palm of my hand!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "When you're so high up, everyone's equal! Really", UNDEF(0x0), INT(10), UNDEF(0x0), 'helps put things into perspective, meeheehee!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, my! All the people down there look like little', UNDEF(0x0), INT(10), UNDEF(0x0), 'dolls—or perhaps even puppets!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! And I suppose that would make me the', UNDEF(0x0), INT(10), UNDEF(0x0), 'one pulling their strings! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Come to think of it, whenever we dance at shows, our', UNDEF(0x0), INT(10), UNDEF(0x0), 'fans move right along with us. If I go left, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'audience will join me without question!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'I guess humans really are my little playthings, huh? ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0), INT(12897), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "That's, uh...kind of a creepy thing to say, Mishette.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! Oh, I was only kidding around,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you silly goose! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32944), UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(12897), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! People look a bit like ants from up here,', UNDEF(0x0), INT(10), UNDEF(0x0), "don't they?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Rich or poor, strong or small—and yet it feels like', UNDEF(0x0), INT(10), UNDEF(0x0), 'they could all fit in the palm of my hand!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "When you're so high up, everyone's equal! Really", UNDEF(0x0), INT(10), UNDEF(0x0), 'helps put things into perspective, meeheehee!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Oh, my! All the people down there look like little', UNDEF(0x0), INT(10), UNDEF(0x0), 'dolls—or perhaps even puppets!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! And I suppose that would make me the', UNDEF(0x0), INT(10), UNDEF(0x0), 'one pulling their strings! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Come to think of it, whenever we dance at shows, our', UNDEF(0x0), INT(10), UNDEF(0x0), 'fans move right along with us. If I go left, the', UNDEF(0x0), INT(10), UNDEF(0x0), 'audience will join me without question!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'I guess humans really are my little playthings, huh? ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0), INT(12897), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(12621), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12621), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "That's, uh...kind of a creepy thing to say, Mishette.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12897), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Meeheehee! Oh, I was only kidding around,', UNDEF(0x0), INT(10), UNDEF(0x0), 'you silly goose! ☆', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32944), UNDEF(0x0)],
    )

#Instructions TK_02C_2_01_MISSY_MEESH

    CallFunction("talk_entry", [INT(12621), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("talk_entry", [INT(12897), or1(INT(512), INT(1024)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Mihihi! As pessoas parecem formigas daqui de cima,', INT(10), 'não parecem?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Ricos ou pobres, fortes ou pequenos — e ainda assim parece', INT(10), 'que todos caberiam na palma da minha mão!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Quando se está tão alto, todo mundo é igual! Realmente', INT(10), 'ajuda a colocar as coisas em perspectiva, mihihi!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Oh, nossa! Todas as pessoas lá embaixo parecem', INT(10), 'bonequinhas — ou talvez até marionetes!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Mihihi! E suponho que isso faria de mim aquela', INT(10), 'que puxa as cordinhas! ☆'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Pensando bem, sempre que dançamos nos shows, nossos', INT(10), 'fãs se movem junto com a gente. Se vou para a esquerda, a', INT(10), 'plateia me acompanha sem questionar!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Acho que os humanos são mesmo meus brinquedinhos, né? ☆'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(12621), INT(12897), FLOAT(0.19999998807907104)])
    CallFunction("EMO_HIYAASE", [INT(12621), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WAIT", [INT(12621)])
    Command("Cmd_text_06", [INT(12621), '<#E_0#M_0#B_0>', 'Isso é, uh... uma coisa meio assustadora de se dizer, Mishette.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12897), '<#E_0#M_0#B_0>', 'Mihihi! Ah, eu só estava brincando,', INT(10), 'seu bobinho! ☆'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(32944)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15a7b
    set_current_function("TK_MISSY_STAFF")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12898), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "We won't be hosting a Mishy show today, I'm afraid.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Only a meet-and-greet.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12898), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "As there's very little room up here, we figured", UNDEF(0x0), INT(10), UNDEF(0x0), 'dancing might be a bit too dangerous.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12898), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "But don't let that discourage you from meeting", UNDEF(0x0), INT(10), UNDEF(0x0), "Mishy! He's right here and ready for hugs!", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_MISSY_STAFF

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_48", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12898), '<#E_0#M_0#B_0>', 'Receio que não teremos um show do Mishy hoje.', INT(10), 'Apenas um encontro com fãs.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12898), '<#E_0#M_0#B_0>', 'Como tem muito pouco espaço aqui em cima, achamos', INT(10), 'que dançar poderia ser um pouco perigoso demais.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12898), '<#E_0#M_0#B_0>', 'Mas não deixe isso te desanimar de conhecer o', INT(10), 'Mishy! Ele está bem aqui e pronto para abraços!'])
    CallFunction("wait_prompt", [])

    Label("Loc_48")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15b63
    set_current_function("TK_ROSIE")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12622), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yes! Now's my chance...!", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12622), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...But wait a sec. If this is a meet-and-greet, doesn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'that mean ANYONE can hug him...?!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12622), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Grr... That's a privilege that should be reserved for", UNDEF(0x0), INT(10), UNDEF(0x0), "only Mishy's most dedicated fans...", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12622), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'The very thought of such a fluffy-wuffy little guy', UNDEF(0x0), INT(10), UNDEF(0x0), 'becoming a public commodity...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_ROSIE

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_49", LoadResult(0))
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(12622), '<#E_0#M_0#B_0>', 'Sim! Agora é minha chance...!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12622), '<#E_0#M_0#B_0>', '...Mas espera aí. Se é um encontro com fãs, isso não', INT(10), 'significa que QUALQUER UM pode abraçar ele...?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12622), '<#E_0#M_0#B_0>', 'Grr... Esse é um privilégio que deveria ser reservado', INT(10), 'apenas para os fãs mais dedicados do Mishy...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12622), '<#E_0#M_0#B_0>', 'Só de pensar em um carinha tão fofucho', INT(10), 'virando um item público...'])
    CallFunction("wait_prompt", [])

    Label("Loc_49")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15c72
    set_current_function("TK_SASHA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32422), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32228), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32201), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32069), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32704), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'All of the Student Council presidents have been such', UNDEF(0x0), INT(10), UNDEF(0x0), 'talented people. I mean, Renne, Frederica...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Like, even Gramheart was a Student Council', UNDEF(0x0), INT(10), UNDEF(0x0), 'president.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Makes me proud that I'm part of something so big,", UNDEF(0x0), INT(10), UNDEF(0x0), "y'know?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_SASHA

    CallFunction("flag", [INT(32422)])
    JumpWhenFalse("Loc_50", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_50")

    CallFunction("flag", [INT(32228)])
    JumpWhenFalse("Loc_52", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_52")

    CallFunction("flag", [INT(32201)])
    JumpWhenFalse("Loc_53", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_53")

    CallFunction("flag", [INT(32115)])
    JumpWhenFalse("Loc_54", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_54")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_55", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_55")

    CallFunction("flag", [INT(32069)])
    JumpWhenFalse("Loc_56", LoadResult(0))
    JUMP('Loc_51')

    Label("Loc_56")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_51", LoadResult(0))
    CallFunction("flag", [INT(32704)])
    JumpWhenFalse("Loc_57", isfalse(LoadResult(0)))
    CallFunction("TK_02C_2_01_SASHA_ARIYA_FREDERICA", [])
    JUMP('Loc_51')

    Label("Loc_57")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Todos os presidentes do Conselho Estudantil foram pessoas', INT(10), 'tão talentosas. Digo, Renne, Frederica...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Tipo, até o Gramheart foi presidente do', INT(10), 'Conselho Estudantil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Me dá orgulho fazer parte de algo tão grande,', INT(10), 'sabe?'])
    CallFunction("wait_prompt", [])

    Label("Loc_51")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15e51
    set_current_function("TK_02C_2_01_SASHA_ARIYA_FREDERICA")
    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "So, Ariya. You're heading back home tonight, right?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Mhm. Since we're on break, I figured I'd spend some", UNDEF(0x0), INT(10), UNDEF(0x0), 'quality time with my family.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>Oh. You're going back to Tharbad?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yep. Since third years aren't required to partake in", UNDEF(0x0), INT(10), UNDEF(0x0), "educational visitations, I'm taking the time to relax", UNDEF(0x0), INT(10), UNDEF(0x0), 'for once.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I see someone's still working that part-time job", UNDEF(0x0), INT(10), UNDEF(0x0), 'of hers.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), '<k>You caught me.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Heehee. It's nice to see you, Agnès.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>Oh, Frederica! It's been a while!", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>You live in Anchorville now, don't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Indeed I do. A business meeting required me to travel', UNDEF(0x0), INT(10), UNDEF(0x0), 'to the capital, however.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "But once I finish that up, I'll be heading right", UNDEF(0x0), INT(10), UNDEF(0x0), 'on back.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), INT(11909), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You sound so busy. But I suppose that's to be", UNDEF(0x0), INT(10), UNDEF(0x0), "expected when you're the heir to a medical equipment", UNDEF(0x0), INT(10), UNDEF(0x0), 'company.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), INT(11906), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), INT(11909), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, if only I could've mooched off my parents", UNDEF(0x0), INT(10), UNDEF(0x0), 'forever...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...But I SUPPOSE there's merit in hardship. After", UNDEF(0x0), INT(10), UNDEF(0x0), 'all, it makes triumph all the sweeter.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Hah. It's no wonder you were the Student Council", UNDEF(0x0), INT(10), UNDEF(0x0), 'president.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "<k>Heehee. I'll say.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32704), UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "So, Ariya. You're heading back home tonight, right?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Mhm. Since we're on break, I figured I'd spend some", UNDEF(0x0), INT(10), UNDEF(0x0), 'quality time with my family.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>Oh. You're going back to Tharbad?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), INT(65533), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Yep. Since third years aren't required to partake in", UNDEF(0x0), INT(10), UNDEF(0x0), "educational visitations, I'm taking the time to relax", UNDEF(0x0), INT(10), UNDEF(0x0), 'for once.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I see someone's still working that part-time job", UNDEF(0x0), INT(10), UNDEF(0x0), 'of hers.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), '<k>You caught me.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Heehee. It's nice to see you, Agnès.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>Oh, Frederica! It's been a while!", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<k>You live in Anchorville now, don't you?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Indeed I do. A business meeting required me to travel', UNDEF(0x0), INT(10), UNDEF(0x0), 'to the capital, however.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "But once I finish that up, I'll be heading right", UNDEF(0x0), INT(10), UNDEF(0x0), 'on back.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11906), UNDEF(0x0), INT(11909), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "You sound so busy. But I suppose that's to be", UNDEF(0x0), INT(10), UNDEF(0x0), "expected when you're the heir to a medical equipment", UNDEF(0x0), INT(10), UNDEF(0x0), 'company.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(11909), UNDEF(0x0), INT(11906), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(5255), UNDEF(0x0), INT(11909), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Oh, if only I could've mooched off my parents", UNDEF(0x0), INT(10), UNDEF(0x0), 'forever...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "...But I SUPPOSE there's merit in hardship. After", UNDEF(0x0), INT(10), UNDEF(0x0), 'all, it makes triumph all the sweeter.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5255), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Hah. It's no wonder you were the Student Council", UNDEF(0x0), INT(10), UNDEF(0x0), 'president.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "<k>Heehee. I'll say.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(32704), UNDEF(0x0)],
    )

#Instructions TK_02C_2_01_SASHA_ARIYA_FREDERICA

    CallFunction("talk_entry", [INT(5255), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("talk_entry", [INT(11906), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("talk_entry", [INT(11909), or1(INT(1024), INT(512)), INT(0)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Então, Ariya. Você volta pra casa hoje à noite, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Uhum. Já que estamos de folga, pensei em passar', INT(10), 'um tempo de qualidade com a minha família.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<k>Ah. Você vai voltar pra Tharbad?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(5255), INT(65533), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11906), INT(65533), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11909), INT(65533), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Sim. Como o terceiro ano não é obrigado a participar de', INT(10), 'visitas educacionais, vou aproveitar o tempo para relaxar', INT(10), 'pela primeira vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Vejo que alguém ainda está naquele emprego de', INT(10), 'meio período.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[5]#M_0#B_0>', '<k>Você me pegou.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'Hihi. É bom te ver, Agnès.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<k>Ah, Frederica! Faz tempo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<k>Você mora em Anchorville agora, não mora?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'Moro sim. No entanto, uma reunião de negócios exigiu que eu', INT(10), 'viajasse para a capital.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'Mas assim que eu terminar isso, vou voltar', INT(10), 'direto pra lá.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11906), INT(11909), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Você parece tão ocupada. Mas acho que é de se', INT(10), 'esperar quando se é herdeira de uma empresa de', INT(10), 'equipamentos médicos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11909), INT(11906), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5255), INT(11909), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'Ah, se eu pudesse ter vivido às custas dos meus pais', INT(10), 'para sempre...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', '...Mas SUPONHO que haja mérito na dificuldade. Afinal,', INT(10), 'isso torna o triunfo ainda mais doce.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5255), '<#E_0#M_0#B_0>', 'Hah. Não é à toa que você foi presidente do Conselho', INT(10), 'Estudantil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_4#M_4#B_0>', '<k>Hihi. Nem me fale.'])
    CallFunction("wait_prompt", [])
    CallFunction("SET_TALK_FLAG", [INT(32704)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x162bc
    set_current_function("TK_ARIYA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32283), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32171), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32704), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "So, Sasha's looking to become a bureaucrat, and", UNDEF(0x0), INT(10), UNDEF(0x0), "Frederica's taking over the family business...", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Maybe it's about time I started planning for my future", UNDEF(0x0), INT(10), UNDEF(0x0), 'as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "I suppose I'd like to be able to contribute to the", UNDEF(0x0), INT(10), UNDEF(0x0), 'community of Tharbad somehow...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11906), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Hmm... In that case, I think I'll need to consider", UNDEF(0x0), INT(10), UNDEF(0x0), 'attending a university in Valis...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_ARIYA

    CallFunction("flag", [INT(32283)])
    JumpWhenFalse("Loc_58", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_58")

    CallFunction("flag", [INT(32171)])
    JumpWhenFalse("Loc_60", LoadResult(0))
    JUMP('Loc_59')

    Label("Loc_60")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_59", LoadResult(0))
    CallFunction("flag", [INT(32704)])
    JumpWhenFalse("Loc_61", isfalse(LoadResult(0)))
    CallFunction("TK_02C_2_01_SASHA_ARIYA_FREDERICA", [])
    JUMP('Loc_59')

    Label("Loc_61")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Então, a Sasha quer se tornar uma burocrata, e a', INT(10), 'Frederica vai assumir os negócios da família...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Talvez já esteja na hora de eu começar a planejar meu futuro', INT(10), 'também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Acho que eu gostaria de poder contribuir com a', INT(10), 'comunidade de Tharbad de alguma forma...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11906), '<#E_0#M_0#B_0>', 'Hmm... Nesse caso, acho que vou precisar considerar', INT(10), 'frequentar uma universidade em Valis...'])
    CallFunction("wait_prompt", [])

    Label("Loc_59")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1644a
    set_current_function("TK_FREDERICA")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32397), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32392), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32368), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32363), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32345), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32343), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32098), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32087), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32038), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32704), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'My life turned into a complete nightmare after my', UNDEF(0x0), INT(10), UNDEF(0x0), 'father got involved with Senator Griffith.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11909), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'It is what it is, I suppose. After all, hardships make', UNDEF(0x0), INT(10), UNDEF(0x0), 'triumphs all the sweeter.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_FREDERICA

    CallFunction("flag", [INT(32397)])
    JumpWhenFalse("Loc_62", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_62")

    CallFunction("flag", [INT(32392)])
    JumpWhenFalse("Loc_64", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_64")

    CallFunction("flag", [INT(32368)])
    JumpWhenFalse("Loc_65", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_65")

    CallFunction("flag", [INT(32363)])
    JumpWhenFalse("Loc_66", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_66")

    CallFunction("flag", [INT(32345)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_67")

    CallFunction("flag", [INT(32343)])
    JumpWhenFalse("Loc_68", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_68")

    CallFunction("flag", [INT(32098)])
    JumpWhenFalse("Loc_69", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_69")

    CallFunction("flag", [INT(32087)])
    JumpWhenFalse("Loc_70", LoadResult(0))
    JUMP('Loc_63')

    Label("Loc_70")

    CallFunction("flag", [INT(32038)])
    JumpWhenFalse("Loc_63", LoadResult(0))
    CallFunction("flag", [INT(32704)])
    JumpWhenFalse("Loc_71", isfalse(LoadResult(0)))
    CallFunction("TK_02C_2_01_SASHA_ARIYA_FREDERICA", [])
    JUMP('Loc_63')

    Label("Loc_71")

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'Minha vida virou um pesadelo completo depois que meu', INT(10), 'pai se envolveu com o Senador Griffith.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11909), '<#E_0#M_0#B_0>', 'É o que é, eu suponho. Afinal, as dificuldades tornam', INT(10), 'os triunfos ainda mais doces.'])
    CallFunction("wait_prompt", [])

    Label("Loc_63")

    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16638
    set_current_function("EV_04_14_02")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(1069), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.150997161865234), UNDEF(0x0), FLOAT(1.8259997367858887), UNDEF(0x0), FLOAT(2.1419992446899414), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.399999618530273), UNDEF(0x0), FLOAT(178.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4589996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evcetc_020', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/evcetc_024', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), 'event/evcetc_027', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), 'event/evcetc_029', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/evcetc_031', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/evcetc_033', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'event/evcetc_035', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), 'event/evc0333_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), 'event/evcetc_022', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), 'event/evcetc_025', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/evcetc_028', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/evcetc_030', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), 'event/evcetc_032', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), 'event/evcetc_034', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), 'event/evcetc_036', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3016), UNDEF(0x0), 'event/ev3my04_14_01_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3017), UNDEF(0x0), 'event/ev2my00_20_01_28', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), 'event/evcetc_048', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), 'event/ev3chapter03b__34', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3020), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), 'event/evmd40_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), 'event/evmd40_00b', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), 'event/evmd40_00c', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), 'event/evmd40_00d', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), 'event/evmd40_00e', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3026), UNDEF(0x0), 'event/evmd40_00f', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3027), UNDEF(0x0), 'event/evmd40_00g', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3028), UNDEF(0x0), 'event/ev3chapter01__47', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3029), UNDEF(0x0), 'event/ev3final__071', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'equ0301', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'equ0301_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'equ0301_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'equ0301_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'equ0301_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), 'equ0301_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), 'equ0301_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), 'equ0301_c06', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), 'chr8998', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr5001_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr5321', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'equ0300_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), 'chr5315_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), 'chr0305_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3003), UNDEF(0x0), INT(502), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3004), UNDEF(0x0), INT(503), UNDEF(0x0), INT(40804), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(40805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), INT(40806), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(506), UNDEF(0x0), INT(40807), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3008), UNDEF(0x0), INT(507), UNDEF(0x0), INT(40808), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '#L_0#G[5]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(150), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(129), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(12.444999694824219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.220998764038086), UNDEF(0x0), FLOAT(170.84295654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(76.46600341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(11.35799789428711), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.6059999465942383), UNDEF(0x0), FLOAT(12.423999786376953), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(9.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.767999649047852), UNDEF(0x0), FLOAT(80.33798217773438), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(9.106998443603516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.454998016357422), UNDEF(0x0), FLOAT(164.51300048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(11.34000015258789), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.995998382568359), UNDEF(0x0), FLOAT(146.21795654296875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(8.458000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.26200008392334), UNDEF(0x0), FLOAT(45.06599426269531), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(9.277999877929688), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.811999797821045), UNDEF(0x0), FLOAT(36.17498779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(76.46600341796875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), FLOAT(11.830997467041016), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6679999828338623), UNDEF(0x0), FLOAT(6.5019989013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(12.444999694824219), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.220998764038086), UNDEF(0x0), FLOAT(257.1199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(11.3489990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.97599983215332), UNDEF(0x0), FLOAT(77.2979736328125), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(6.092998504638672), UNDEF(0x0), FLOAT(1.109999656677246), UNDEF(0x0), FLOAT(5.341999053955078), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(8.08599853515625), UNDEF(0x0), FLOAT(1.114999771118164), UNDEF(0x0), FLOAT(0.5289998054504395), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(6.73699951171875), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(-4.5019989013671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(2.602999687194824), UNDEF(0x0), FLOAT(1.1180000305175781), UNDEF(0x0), FLOAT(-7.672998428344727), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(-2.6040000915527344), UNDEF(0x0), FLOAT(1.1239995956420898), UNDEF(0x0), FLOAT(-7.670000076293945), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), FLOAT(-6.73699951171875), UNDEF(0x0), FLOAT(1.1129999160766602), UNDEF(0x0), FLOAT(-4.502998352050781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), FLOAT(-8.08199691772461), UNDEF(0x0), FLOAT(1.1180000305175781), UNDEF(0x0), FLOAT(0.5309998989105225), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), FLOAT(-6.093999862670898), UNDEF(0x0), FLOAT(1.109999656677246), UNDEF(0x0), FLOAT(5.340000152587891), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(85.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(125.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(160.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(198.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(236.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(273.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(311.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(12.931999206542969), UNDEF(0x0), FLOAT(1.9989995956420898), UNDEF(0x0), FLOAT(6.459999084472656), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), FLOAT(12.807998657226562), UNDEF(0x0), FLOAT(1.8319997787475586), UNDEF(0x0), FLOAT(6.688999176025391), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40603), UNDEF(0x0), FLOAT(13.043998718261719), UNDEF(0x0), FLOAT(1.8319997787475586), UNDEF(0x0), FLOAT(6.231998443603516), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40604), UNDEF(0x0), FLOAT(12.777999877929688), UNDEF(0x0), FLOAT(1.5920000076293945), UNDEF(0x0), FLOAT(6.782999038696289), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40605), UNDEF(0x0), FLOAT(13.076000213623047), UNDEF(0x0), FLOAT(1.5920000076293945), UNDEF(0x0), FLOAT(6.158998489379883), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40606), UNDEF(0x0), FLOAT(12.830997467041016), UNDEF(0x0), FLOAT(1.366999626159668), UNDEF(0x0), FLOAT(6.675998687744141), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40607), UNDEF(0x0), FLOAT(13.032997131347656), UNDEF(0x0), FLOAT(1.366999626159668), UNDEF(0x0), FLOAT(6.2519989013671875), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(40608), UNDEF(0x0), FLOAT(12.93499755859375), UNDEF(0x0), FLOAT(1.2309999465942383), UNDEF(0x0), FLOAT(6.463998794555664), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.09000015258789), UNDEF(0x0), FLOAT(1.8209996223449707), UNDEF(0x0), FLOAT(2.1389999389648438), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11860), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3016), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 163,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.629997253417969), UNDEF(0x0), FLOAT(1.679999828338623), UNDEF(0x0), FLOAT(2.120999336242676), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.824996948242188), UNDEF(0x0), FLOAT(1.9219999313354492), UNDEF(0x0), FLOAT(2.6409997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.704998016357422), UNDEF(0x0), FLOAT(1.740999698638916), UNDEF(0x0), FLOAT(2.756999969482422), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.29800033569336), UNDEF(0x0), FLOAT(2.0169992446899414), UNDEF(0x0), FLOAT(2.743000030517578), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(5000.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(175), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(175), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), 'July 12th, 2:00PM', UNDEF(0x0)],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40271), UNDEF(0x0), 'Mr. Kincaid...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40272), UNDEF(0x0), 'Took you long enough.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.273998260498047), UNDEF(0x0), FLOAT(1.2119998931884766), UNDEF(0x0), FLOAT(6.205999374389648), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.039997100830078), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.809999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.192996978759766), UNDEF(0x0), FLOAT(1.2819995880126953), UNDEF(0x0), FLOAT(6.185998916625977), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.437999725341797), UNDEF(0x0), FLOAT(-15.280998229980469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.795999526977539), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(699), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.178998947143555), UNDEF(0x0), FLOAT(0.992999792098999), UNDEF(0x0), FLOAT(5.131999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.118000030517578), UNDEF(0x0), FLOAT(-101.260986328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.1399993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.161998748779297), UNDEF(0x0), FLOAT(0.9859998226165771), UNDEF(0x0), FLOAT(5.185998916625977), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.078000068664551), UNDEF(0x0), FLOAT(-101.48098754882812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(350.534912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(350.534912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(40802), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.441999435424805), UNDEF(0x0), FLOAT(0.5559999942779541), UNDEF(0x0), FLOAT(2.1379995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.55999755859375), UNDEF(0x0), FLOAT(0.5969998836517334), UNDEF(0x0), FLOAT(8.897998809814453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.107999801635742), UNDEF(0x0), FLOAT(0.7339999675750732), UNDEF(0x0), FLOAT(1.5959997177124023), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.7189998626708984), UNDEF(0x0), FLOAT(0.873999834060669), UNDEF(0x0), FLOAT(-5.697999954223633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.132999420166016), UNDEF(0x0), FLOAT(1.316999912261963), UNDEF(0x0), FLOAT(-9.953998565673828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.947999954223633), UNDEF(0x0), FLOAT(0.7619998455047607), UNDEF(0x0), FLOAT(-5.196998596191406), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(507), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.977996826171875), UNDEF(0x0), FLOAT(1.3289999961853027), UNDEF(0x0), FLOAT(2.7089996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.364999771118164), UNDEF(0x0), FLOAT(64.72799682617188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.494998931884766), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.031997680664062), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(2.5959997177124023), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41174), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3017), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.5909998416900635), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.90999984741211), UNDEF(0x0), FLOAT(1.6119999885559082), UNDEF(0x0), FLOAT(2.365999221801758), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2749996185302734), UNDEF(0x0), FLOAT(176.60797119140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6099998950958252), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7719998359680176), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E[#50s0]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'Kincaid', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(9), UNDEF(0x0), '<#E[0#160w#70s2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40273), UNDEF(0x0), 'Are you certain about this, young lady?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.414997100830078), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), FLOAT(6.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.20499998331069946), UNDEF(0x0), FLOAT(-19.511993408203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0520000457763672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.368000030517578), UNDEF(0x0), FLOAT(1.3799996376037598), UNDEF(0x0), FLOAT(6.232999801635742), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.004999998956918716), UNDEF(0x0), FLOAT(-21.511993408203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#L[110[autoL0]]#G[1]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#L[1111110]#G[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40274), UNDEF(0x0), "Yes. I'm all prepped and ready.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#E[#20s7]#M[#20sF]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40275), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(40200), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(288.94091796875), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#E[#70s2]#M[#70s2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.398998260498047), UNDEF(0x0), FLOAT(1.5079998970031738), UNDEF(0x0), FLOAT(7.993000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.045000076293945), UNDEF(0x0), FLOAT(-11.791999816894531), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.870999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.428997039794922), UNDEF(0x0), FLOAT(1.4869999885559082), UNDEF(0x0), FLOAT(7.966999053955078), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.924999237060547), UNDEF(0x0), FLOAT(-9.871997833251953), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0190000534057617), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), 'hold', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'close', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(8192), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(40200), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40276), UNDEF(0x0), 'Latoya. Your work is about to pay off.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(9), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40277), UNDEF(0x0), 'Calling in from Creil Hills, is she?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3028), UNDEF(0x0), INT(520), UNDEF(0x0), INT(167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.230998992919922), UNDEF(0x0), FLOAT(1.434999942779541), UNDEF(0x0), FLOAT(5.974998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.314998626708984), UNDEF(0x0), FLOAT(56.24800109863281), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.679999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.859999656677246), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1067), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), INT(517), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(167), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.954998016357422), UNDEF(0x0), FLOAT(1.50600004196167), UNDEF(0x0), FLOAT(5.776998519897461), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.244998931884766), UNDEF(0x0), FLOAT(-85.47198486328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1519999504089355), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.52499771118164), UNDEF(0x0), FLOAT(-93.031982421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(12.444999694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.220998764038086), UNDEF(0x0), FLOAT(257.1199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40278), UNDEF(0x0), '<C1>This is the result of your efforts as well, Dominique.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Kincaid.', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E[1110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(9), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E[#70s9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.05999755859375), UNDEF(0x0), FLOAT(1.3949999809265137), UNDEF(0x0), FLOAT(5.7239990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.39499998092651367), UNDEF(0x0), FLOAT(-106.27200317382812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0669994354248047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.115997314453125), UNDEF(0x0), FLOAT(1.3449997901916504), UNDEF(0x0), FLOAT(5.6529998779296875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.47499990463256836), UNDEF(0x0), FLOAT(-107.552001953125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.328000068664551), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(140), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMae', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#E[#70sQ]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40279), UNDEF(0x0), "<C1>As for Agnès... You're fully aware of what this", UNDEF(0x0), INT(10), UNDEF(0x0), 'procedure entails?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), INT(518), UNDEF(0x0), INT(40302), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.878997802734375), UNDEF(0x0), FLOAT(1.2809996604919434), UNDEF(0x0), FLOAT(6.156999588012695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.244998931884766), UNDEF(0x0), FLOAT(-65.11199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2609996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.3249998092651367), UNDEF(0x0), FLOAT(-72.43197631835938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40447), UNDEF(0x0), '<C8>Your great-grandfather, Professor Epstein, provided', UNDEF(0x0), INT(10), UNDEF(0x0), 'this world with a failsafe for which there is no', UNDEF(0x0), INT(10), UNDEF(0x0), 'substitute.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#40s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40448), UNDEF(0x0), '<C8>However...its primary function can only be performed', UNDEF(0x0), INT(10), UNDEF(0x0), "by way of a certain 'factor' that has been passed down", UNDEF(0x0), INT(10), UNDEF(0x0), 'to you from your mother.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.42599868774414), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(6.220998764038086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.364997863769531), UNDEF(0x0), FLOAT(47.76799011230469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.066999912261963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.204998016357422), UNDEF(0x0), FLOAT(61.12799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.00014999997802078724), UNDEF(0x0), FLOAT(4.999998782295734e-05), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#L[#70s7]#G[#70s5]#M[#70s2+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#40s2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40449), UNDEF(0x0), '<C8>A∵D, and those who call themselves Vestiges, serve', UNDEF(0x0), INT(10), UNDEF(0x0), 'as portents.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#40s2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40450), UNDEF(0x0), '<C8>They are beings who were never meant to appear in', UNDEF(0x0), INT(10), UNDEF(0x0), "this age—proof that Zemuria's current space-time", UNDEF(0x0), INT(10), UNDEF(0x0), 'continuum has begun to fluctuate.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.014999389648438), UNDEF(0x0), FLOAT(1.435999870300293), UNDEF(0x0), FLOAT(6.1269989013671875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.604999542236328), UNDEF(0x0), FLOAT(-125.19198608398438), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.239999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.948997497558594), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(6.106998443603516), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.684999465942383), UNDEF(0x0), FLOAT(-122.83200073242188), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059999942779541), UNDEF(0x0), INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv71550', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv71550', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), '#E[#50s8]#M[#50s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#L[#70s7]#G[#70s5]#M[#70sG+5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#50s8]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40451), UNDEF(0x0), "<C8>Even so, there is a high probability that your father's", UNDEF(0x0), INT(10), UNDEF(0x0), 'plan to drive a blade into the heavens will end up', UNDEF(0x0), INT(10), UNDEF(0x0), 'proving a success.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#L[#40s1]#G[#40s5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40452), UNDEF(0x0), '<C8>If that happens, all my tricks and schemes will end up', UNDEF(0x0), INT(10), UNDEF(0x0), 'pointless, and there will be no need for Professor', UNDEF(0x0), INT(10), UNDEF(0x0), "Epstein's failsafe.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.95699691772461), UNDEF(0x0), FLOAT(1.49399995803833), UNDEF(0x0), FLOAT(6.127998352050781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.9649996757507324), UNDEF(0x0), FLOAT(-50.47200012207031), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.628000020980835), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.944000244140625), UNDEF(0x0), FLOAT(1.489999771118164), UNDEF(0x0), FLOAT(6.112998962402344), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.924999237060547), UNDEF(0x0), FLOAT(-52.75199890136719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8569998741149902), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#50s3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40453), UNDEF(0x0), '<C8>And you, dear girl, will be spared from having to', UNDEF(0x0), INT(10), UNDEF(0x0), 'follow in the footsteps of Lilia and Sophie.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv71550End', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[#50s0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40454), UNDEF(0x0), "<C8>Agnès... If I can make only one request, it's that you", UNDEF(0x0), INT(10), UNDEF(0x0), 'choose for the sake of what matters most to you above', UNDEF(0x0), INT(10), UNDEF(0x0), 'all else.', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.376998901367188), UNDEF(0x0), FLOAT(1.3829998970031738), UNDEF(0x0), FLOAT(6.209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.527000427246094), UNDEF(0x0), FLOAT(45.597991943359375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8450000286102295), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9499998092651367), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), '#L[#30s1]#G[30s5]#M[#30s2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[3]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(517), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#50s1]#M[#50s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40280), UNDEF(0x0), 'Yes. Consider it done.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.46099853515625), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0), FLOAT(6.274999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.470996856689453), UNDEF(0x0), FLOAT(-121.5989990234375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3289995193481445), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.46099853515625), UNDEF(0x0), FLOAT(1.1499996185302734), UNDEF(0x0), FLOAT(6.274999618530273), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.470996856689453), UNDEF(0x0), FLOAT(-121.5989990234375), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.177000045776367), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.699996948242188), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#50s1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(1067), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3029), UNDEF(0x0), INT(528), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5206), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.417999267578125), UNDEF(0x0), FLOAT(1.3579998016357422), UNDEF(0x0), FLOAT(6.1529998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.52499771118164), UNDEF(0x0), FLOAT(105.08798217773438), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2009997367858887), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.409000396728516), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(6.181999206542969), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.444999694824219), UNDEF(0x0), FLOAT(99.5679931640625), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4609999656677246), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#50sP]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40281), UNDEF(0x0), 'I was touched by the truth about my mother and', UNDEF(0x0), INT(10), UNDEF(0x0), 'grandmother. By everything it meant to them.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#50s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40282), UNDEF(0x0), 'And today, the hopes they so dearly inherited have', UNDEF(0x0), INT(10), UNDEF(0x0), 'been placed in my care.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.38399887084961), UNDEF(0x0), FLOAT(1.246999740600586), UNDEF(0x0), FLOAT(6.3489990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.194999694824219), UNDEF(0x0), FLOAT(72.68798828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.185999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(19.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.377998352050781), UNDEF(0x0), FLOAT(1.2039999961853027), UNDEF(0x0), FLOAT(6.302000045776367), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.194999694824219), UNDEF(0x0), FLOAT(73.88800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.446000099182129), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40283), UNDEF(0x0), "I can't honestly say it's sunken in—the idea of doing", UNDEF(0x0), INT(10), UNDEF(0x0), "this for the good of Zemuria's future.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#60s1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#60s1#600w0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40284), UNDEF(0x0), 'But doing it for the sake of those we love and', UNDEF(0x0), INT(10), UNDEF(0x0), "cherish...? That's a motivation I think every one of", UNDEF(0x0), INT(10), UNDEF(0x0), 'us shares.', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.472999572753906), UNDEF(0x0), FLOAT(1.3889999389648438), UNDEF(0x0), FLOAT(8.066997528076172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6749999523162842), UNDEF(0x0), FLOAT(-22.511993408203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.743000030517578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(-12), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#L[#50s1]#G[#50s4]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40285), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.947998046875), UNDEF(0x0), FLOAT(1.50600004196167), UNDEF(0x0), FLOAT(5.8079986572265625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.164997100830078), UNDEF(0x0), FLOAT(-81.1519775390625), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9719998836517334), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.186999797821045), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#L[#50s1]#G[#50s5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40286), UNDEF(0x0), '<C1>Thank you. Truly.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(129), UNDEF(0x0), '<#L_0#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40287), UNDEF(0x0), '<C4>I...see that your mind is made up.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40288), UNDEF(0x0), '<C2>Ahaha! Another set of heart-stopping scenes this go', UNDEF(0x0), INT(10), UNDEF(0x0), "around, wasn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.834999084472656), UNDEF(0x0), FLOAT(0.4239999055862427), UNDEF(0x0), FLOAT(1.74399995803833), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.554999828338623), UNDEF(0x0), FLOAT(107.20797729492188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.48799991607666), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.444999694824219), UNDEF(0x0), FLOAT(1.440999984741211), UNDEF(0x0), FLOAT(1.3859996795654297), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.084999084472656), UNDEF(0x0), FLOAT(172.16796875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4169998168945312), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(276.5909423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(9.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.767999649047852), UNDEF(0x0), FLOAT(160.54400634765625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(140), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteMaeEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(179), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(179), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(179), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(129), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41027), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(129), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3019), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(153), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.767997741699219), UNDEF(0x0), FLOAT(0.503000020980835), UNDEF(0x0), FLOAT(2.0260000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.714999198913574), UNDEF(0x0), FLOAT(-94.031982421875), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8289999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.775997161865234), UNDEF(0x0), FLOAT(1.4129996299743652), UNDEF(0x0), FLOAT(1.985999584197998), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.805000305175781), UNDEF(0x0), FLOAT(-106.75198364257812), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3020), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(179), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3020), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.420997619628906), UNDEF(0x0), FLOAT(1.316999912261963), UNDEF(0x0), FLOAT(5.060998916625977), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.674999237060547), UNDEF(0x0), FLOAT(-6.351999282836914), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.793999671936035), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.474998474121094), UNDEF(0x0), FLOAT(1.315999984741211), UNDEF(0x0), FLOAT(5.066999435424805), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(129), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40289), UNDEF(0x0), "The church and the snakes... I'll warn you up front.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Do not interfere.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(129), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(9), UNDEF(0x0), '<#E[110[autoE0]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40290), UNDEF(0x0), "Now, now. They've done little but sit on their hands", UNDEF(0x0), INT(10), UNDEF(0x0), 'and watch so far.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.329998016357422), UNDEF(0x0), FLOAT(1.4210000038146973), UNDEF(0x0), FLOAT(1.6339998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.434999465942383), UNDEF(0x0), FLOAT(-148.552001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0199999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.5149993896484375), UNDEF(0x0), FLOAT(-153.751953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), 'Saint in White', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(129), UNDEF(0x0), '<#L[#50s1#170w5]#G[#50s1#170w5]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40291), UNDEF(0x0), 'Indeed. Agnès, I have nothing but the utmost respect', UNDEF(0x0), INT(10), UNDEF(0x0), 'for your decision.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '#E[#50s3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.567996978759766), UNDEF(0x0), FLOAT(1.2139997482299805), UNDEF(0x0), FLOAT(1.5169997215270996), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.674999237060547), UNDEF(0x0), FLOAT(156.24798583984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.261999130249023), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.46500015258789), UNDEF(0x0), FLOAT(1.180999755859375), UNDEF(0x0), FLOAT(2.048999786376953), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.314998626708984), UNDEF(0x0), FLOAT(155.0479736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.852998733520508), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(129), UNDEF(0x0), '<#E_K#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40292), UNDEF(0x0), 'The verdict against you, however, Latoya Hamilton,', UNDEF(0x0), INT(10), UNDEF(0x0), 'will not be overturned.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.105998992919922), UNDEF(0x0), FLOAT(1.494999885559082), UNDEF(0x0), FLOAT(5.724998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.754999160766602), UNDEF(0x0), FLOAT(68.40798950195312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8509998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.152000427246094), UNDEF(0x0), FLOAT(1.4779996871948242), UNDEF(0x0), FLOAT(5.679998397827148), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.594999313354492), UNDEF(0x0), FLOAT(70.12799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8179998397827148), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40293), UNDEF(0x0), '<C1>As is only natural.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40294), UNDEF(0x0), 'Nina... Professor...', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[99998[autoE8]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.267997741699219), UNDEF(0x0), FLOAT(1.364999771118164), UNDEF(0x0), FLOAT(1.8779997825622559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.59499740600586), UNDEF(0x0), FLOAT(-115.95199584960938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0749998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.27199935913086), UNDEF(0x0), FLOAT(1.3839998245239258), UNDEF(0x0), FLOAT(1.8629999160766602), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.875), UNDEF(0x0), FLOAT(-125.27200317382812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9909999370574951), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(179), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), '<#E[#60s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40295), UNDEF(0x0), 'Heehee. Well, for us, this is the part where the third', UNDEF(0x0), INT(10), UNDEF(0x0), 'phase really kicks into gear.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(179), UNDEF(0x0), '<#L[#60s7]#G[#60s3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40296), UNDEF(0x0), 'Though I have to say, the buildup to the climax has', UNDEF(0x0), INT(10), UNDEF(0x0), 'never been quite so explosive!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.535999298095703), UNDEF(0x0), FLOAT(1.6369996070861816), UNDEF(0x0), FLOAT(2.283999443054199), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.885000228881836), UNDEF(0x0), FLOAT(-176.71197509765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0039997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.50899887084961), UNDEF(0x0), FLOAT(1.6399998664855957), UNDEF(0x0), FLOAT(2.2739992141723633), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.244998931884766), UNDEF(0x0), FLOAT(-168.6319580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.174999713897705), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(176), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(33572), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#60s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40297), UNDEF(0x0), 'Moreover, my obligations to the professor were met.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#60s0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40298), UNDEF(0x0), "Since this also aligns with the Grandmaster's hopes,", UNDEF(0x0), INT(10), UNDEF(0x0), "let us observe in full the extent of man's potential.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#60s1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40299), UNDEF(0x0), 'Hm. While I do wonder what unfolded on the', UNDEF(0x0), INT(10), UNDEF(0x0), "professor's end, these events played out in precisely", UNDEF(0x0), INT(10), UNDEF(0x0), 'the way our Grandmaster hoped.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E[#60s0]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40300), UNDEF(0x0), "Let us observe in full the extent of man's potential.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(179), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(150), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40301), UNDEF(0x0), "<C1>My word... I'm loath to leave a similar impression to", UNDEF(0x0), INT(10), UNDEF(0x0), 'your ilk, but, so it goes.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.779998779296875), UNDEF(0x0), FLOAT(0.8179998397827148), UNDEF(0x0), FLOAT(8.506999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.708999633789062), UNDEF(0x0), FLOAT(1.7549996376037598), UNDEF(0x0), FLOAT(1.3940000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.141998291015625), UNDEF(0x0), FLOAT(1.116999626159668), UNDEF(0x0), FLOAT(8.494998931884766), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(20.9219970703125), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41542), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3018), UNDEF(0x0), INT(518), UNDEF(0x0), INT(150), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(518), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.118999481201172), UNDEF(0x0), FLOAT(1.5769996643066406), UNDEF(0x0), FLOAT(8.43499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.606998443603516), UNDEF(0x0), FLOAT(-46.35099792480469), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1009998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.68699836730957), UNDEF(0x0), FLOAT(-50.430999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(9), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(11.337997436523438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.995998382568359), UNDEF(0x0), FLOAT(271.43994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(12.930000305175781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.3559999465942383), UNDEF(0x0), FLOAT(326.5609130859375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(150), UNDEF(0x0), '<#E[998]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40302), UNDEF(0x0), '<C1>The presidential aide pulled quite a fast one.', UNDEF(0x0), INT(10), UNDEF(0x0), "Although I suppose I'm not one to talk.", UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), '#E[#60s1]#M[00[autoM0]]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(9), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40303), UNDEF(0x0), 'Quite so, in light of your own secret correspondence', UNDEF(0x0), INT(10), UNDEF(0x0), 'with the professor.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.39999771118164), UNDEF(0x0), FLOAT(1.3399996757507324), UNDEF(0x0), FLOAT(6.540998458862305), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.672998428344727), UNDEF(0x0), FLOAT(-155.990966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7179994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.527999877929688), UNDEF(0x0), FLOAT(1.3629999160766602), UNDEF(0x0), FLOAT(6.48499870300293), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.352998733520508), UNDEF(0x0), FLOAT(-158.43096923828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(167), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40304), UNDEF(0x0), "Hmph... Something to do with Professor Epstein's", UNDEF(0x0), INT(10), UNDEF(0x0), 'place of origin, was it?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(140), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40305), UNDEF(0x0), '<C1>Yes. He sought permission to be here in the event', UNDEF(0x0), INT(10), UNDEF(0x0), 'that these circumstances came to pass.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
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
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(19), UNDEF(0x0), INT(16), UNDEF(0x0), INT(13), UNDEF(0x0), INT(11), UNDEF(0x0), INT(40306), UNDEF(0x0), '<C4>Three minutes to Grand Reset...', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(50), UNDEF(0x0), INT(-10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.16299819946289), UNDEF(0x0), FLOAT(1.5939998626708984), UNDEF(0x0), FLOAT(6.304998397827148), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-44.24699401855469), UNDEF(0x0), FLOAT(-128.31097412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2809996604919434), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5529999732971191), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), 'Tower Control Holo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40307), UNDEF(0x0), '<C1>Hacking of Grand Reset via Oct-Geneses embedded', UNDEF(0x0), INT(10), UNDEF(0x0), 'in Trion Tower initiated.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(62.93598937988281), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.375999450683594), UNDEF(0x0), FLOAT(1.3489999771118164), UNDEF(0x0), FLOAT(6.224998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.205997467041016), UNDEF(0x0), FLOAT(1.316999912261963), UNDEF(0x0), FLOAT(7.202999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.477996826171875), UNDEF(0x0), FLOAT(1.3509998321533203), UNDEF(0x0), FLOAT(6.24799919128418), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.399993896484375), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 149,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(179), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09160', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), 'Tower Control Holo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(176), UNDEF(0x0), '<#E_0#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40308), UNDEF(0x0), '<C1>Compatible Successor: Type Claudel. Please release', UNDEF(0x0), INT(10), UNDEF(0x0), 'Tuner-Diva Mode.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(176), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[#50s2]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40309), UNDEF(0x0), '...Right!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv09161', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2468), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.493000030517578), UNDEF(0x0), FLOAT(1.2749996185302734), UNDEF(0x0), FLOAT(6.22599983215332), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.86699676513672), UNDEF(0x0), FLOAT(65.31298828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4860000610351562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.908999443054199), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.699996948242188), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(528), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42006), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(42151), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.069999694824219), UNDEF(0x0), FLOAT(1.1119999885559082), UNDEF(0x0), FLOAT(5.318998336791992), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3729991912841797), UNDEF(0x0), FLOAT(-129.44696044921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9049999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9779999256134033), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.699996948242188), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(140), UNDEF(0x0), FLOAT(9.930000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.767999649047852), UNDEF(0x0), FLOAT(80.968994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), FLOAT(11.337997436523438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(7.995998382568359), UNDEF(0x0), FLOAT(160.5999755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0), FLOAT(9.106998443603516), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.454998016357422), UNDEF(0x0), FLOAT(125.06097412109375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(167), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3009), UNDEF(0x0), INT(508), UNDEF(0x0), INT(40801), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-24.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(42151), UNDEF(0x0), FLOAT(-24.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.768999099731445), UNDEF(0x0), FLOAT(1.1519999504089355), UNDEF(0x0), FLOAT(-2.687999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.871999740600586), UNDEF(0x0), FLOAT(1.6039996147155762), UNDEF(0x0), FLOAT(-7.531000137329102), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.993999481201172), UNDEF(0x0), FLOAT(0.9089999198913574), UNDEF(0x0), FLOAT(-2.7669992446899414), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.167999267578125), UNDEF(0x0), FLOAT(1.4989995956420898), UNDEF(0x0), FLOAT(-7.649999618530273), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(153), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(129), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(167), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3010), UNDEF(0x0), INT(509), UNDEF(0x0), INT(40802), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(509), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(510), UNDEF(0x0), INT(40803), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9549999237060547), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(-7.425998687744141), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.48699951171875), UNDEF(0x0), FLOAT(0.23399996757507324), UNDEF(0x0), FLOAT(-11.632999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4440000057220459), UNDEF(0x0), FLOAT(0.7689998149871826), UNDEF(0x0), FLOAT(-8.049999237060547), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.658998489379883), UNDEF(0x0), FLOAT(0.3869999647140503), UNDEF(0x0), FLOAT(-11.395999908447266), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0), INT(40804), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3013), UNDEF(0x0), INT(512), UNDEF(0x0), INT(40805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.052997589111328), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(-1.4930000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.935997009277344), UNDEF(0x0), FLOAT(0.24699997901916504), UNDEF(0x0), FLOAT(3.0450000762939453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.469999313354492), UNDEF(0x0), FLOAT(1.0139999389648438), UNDEF(0x0), FLOAT(-0.8249998092651367), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.147998809814453), UNDEF(0x0), FLOAT(0.22200000286102295), UNDEF(0x0), FLOAT(2.8439998626708984), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(502), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(510), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(503), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(512), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(506), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3014), UNDEF(0x0), INT(513), UNDEF(0x0), INT(40806), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(513), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), INT(514), UNDEF(0x0), INT(40807), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(514), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.055999755859375), UNDEF(0x0), FLOAT(1.1419997215270996), UNDEF(0x0), FLOAT(5.297998428344727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-23.47100067138672), UNDEF(0x0), FLOAT(131.22900390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5239996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.055999755859375), UNDEF(0x0), FLOAT(1.0869998931884766), UNDEF(0x0), FLOAT(5.297998428344727), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.190999984741211), UNDEF(0x0), FLOAT(131.948974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6479997634887695), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.899993896484375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41147), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3015), UNDEF(0x0), INT(515), UNDEF(0x0), INT(40808), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.01499999687075615), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(515), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.420997619628906), UNDEF(0x0), FLOAT(1.364999771118164), UNDEF(0x0), FLOAT(6.201000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.986000061035156), UNDEF(0x0), FLOAT(-117.65399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1969995498657227), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.43899917602539), UNDEF(0x0), FLOAT(1.2769999504089355), UNDEF(0x0), FLOAT(6.211999893188477), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.32899475097656), UNDEF(0x0), FLOAT(-117.53799438476562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8119993209838867), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(22.699996948242188), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(42011), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(42151), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(508), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3021), UNDEF(0x0), INT(520), UNDEF(0x0), INT(40601), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(521), UNDEF(0x0), INT(40602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3023), UNDEF(0x0), INT(522), UNDEF(0x0), INT(40603), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3024), UNDEF(0x0), INT(523), UNDEF(0x0), INT(40604), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3025), UNDEF(0x0), INT(524), UNDEF(0x0), INT(40605), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3026), UNDEF(0x0), INT(525), UNDEF(0x0), INT(40606), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3027), UNDEF(0x0), INT(526), UNDEF(0x0), INT(40607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3022), UNDEF(0x0), INT(527), UNDEF(0x0), INT(40608), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(520), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(521), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(522), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(523), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(524), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(525), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(526), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(527), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.281000137329102), UNDEF(0x0), FLOAT(4.559000015258789), UNDEF(0x0), FLOAT(3.7639999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.252998352050781), UNDEF(0x0), FLOAT(-116.1309814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.100997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.640998840332031), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.199996948242188), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_02

    CallFunction("EVENT_BEGIN", [INT(1069)])
    CallFunction("camera_lookat", [FLOAT(13.150997161865234), FLOAT(1.8259997367858887), FLOAT(2.1419992446899414), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.399999618530273), FLOAT(178.199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4589996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evcetc_020', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/evcetc_024', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3003), 'event/evcetc_027', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3004), 'event/evcetc_029', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3005), 'event/evcetc_031', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3006), 'event/evcetc_033', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'event/evcetc_035', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3008), 'event/evc0333_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3009), 'event/evcetc_022', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3010), 'event/evcetc_025', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/evcetc_028', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3012), 'event/evcetc_030', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3013), 'event/evcetc_032', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3014), 'event/evcetc_034', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3015), 'event/evcetc_036', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3016), 'event/ev3my04_14_01_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3017), 'event/ev2my00_20_01_28', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3018), 'event/evcetc_048', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3019), 'event/ev3chapter03b__34', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3020), 'event/evcetc_045', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3021), 'event/evmd40_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3022), 'event/evmd40_00b', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3023), 'event/evmd40_00c', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3024), 'event/evmd40_00d', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3025), 'event/evmd40_00e', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3026), 'event/evmd40_00f', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3027), 'event/evmd40_00g', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3028), 'event/ev3chapter01__47', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3029), 'event/ev3final__071', INT(1)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(9), '', '', INT(0)])
    CallFunction("chr_create", [INT(140), '', '', INT(0)])
    CallFunction("chr_create", [INT(150), '', '', INT(0)])
    CallFunction("chr_create", [INT(167), '', '', INT(0)])
    CallFunction("chr_create", [INT(179), '', '', INT(0)])
    CallFunction("chr_create", [INT(129), '', '', INT(0)])
    CallFunction("chr_create", [INT(176), '', '', INT(0)])
    CallFunction("chr_create", [INT(153), '', '', INT(0)])
    CallFunction("chr_create", [INT(175), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'equ0301', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'equ0301_c00', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'equ0301_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40804), 'equ0301_c02', '', INT(0)])
    CallFunction("chr_create", [INT(40805), 'equ0301_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40806), 'equ0301_c04', '', INT(0)])
    CallFunction("chr_create", [INT(40807), 'equ0301_c05', '', INT(0)])
    CallFunction("chr_create", [INT(40808), 'equ0301_c06', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40602), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40603), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40604), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40605), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40606), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40607), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40608), 'chr8998', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr5001_c03', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr5321', '', INT(0)])
    CallFunction("chr_attach_load_model", [INT(167), INT(2), 'equ0300_c07', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(9), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(140), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(150), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(167), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(179), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(129), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(176), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(153), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(175), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40804), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40805), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40806), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40807), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40808), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40602), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40603), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40604), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40605), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40606), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40607), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40608), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(129), 'chr5315_c15', INT(0)])
    CallFunction("chr_change_skin", [INT(153), 'chr0305_c01', INT(0)])
    CallFunction("chr_set_flag", [INT(40801), INT(8)])
    CallFunction("chr_set_flag", [INT(40802), INT(8)])
    CallFunction("chr_set_flag", [INT(40803), INT(8)])
    CallFunction("chr_set_flag", [INT(40804), INT(8)])
    CallFunction("chr_set_flag", [INT(40805), INT(8)])
    CallFunction("chr_set_flag", [INT(40806), INT(8)])
    CallFunction("chr_set_flag", [INT(40807), INT(8)])
    CallFunction("chr_set_flag", [INT(40808), INT(8)])
    CallFunction("chr_set_flag", [INT(40601), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40602), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40603), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40604), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40605), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40606), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40607), or1(INT(8), INT(2))])
    CallFunction("chr_set_flag", [INT(40608), or1(INT(8), INT(2))])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3001), INT(500), INT(40801), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3002), INT(501), INT(40802), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3003), INT(502), INT(40803), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3004), INT(503), INT(40804), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3005), INT(504), INT(40805), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3006), INT(505), INT(40806), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3007), INT(506), INT(40807), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3008), INT(507), INT(40808), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(167), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(129), '#L_0#G[5]#M_2#B_0'])
    CallFunction("chr_face", [INT(140), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(150), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(9), '#E[1]#M_2#B_0'])
    Command("SetAnimation", [INT(150), INT(2), 'AniEvRyoteSiriLoop', INT(0)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosiLoop', INT(0)])
    CallFunction("chr_set_alpha", [INT(9), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(129), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(140), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(150), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(176), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(179), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(153), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(175), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(175), INT(16)])
    Command("SetAnimation", [INT(167), INT(2), 'AniEvUdegumiFLoop', INT(0)])
    Command("SetAnimation", [INT(129), INT(2), 'AniEvRyoteMaeLoop', INT(0)])
    CallFunction("chr_set_specular", [INT(140), INT(0), multiply(FLOAT(2.0), FLOAT(0.6599998474121094)), multiply(FLOAT(5.0), FLOAT(0.6599998474121094)), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(140), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_set_alpha", [INT(140), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(150), INT(0), multiply(FLOAT(2.0), FLOAT(0.6599998474121094)), multiply(FLOAT(5.0), FLOAT(0.6599998474121094)), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(150), FLOAT(1.0), INT(0), INT(2)])
    CallFunction("chr_set_alpha", [INT(150), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(40302), INT(0), multiply(FLOAT(2.0), FLOAT(0.6599998474121094)), multiply(FLOAT(5.0), FLOAT(0.6599998474121094)), INT(0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_stealth", [INT(40302), FLOAT(0.5), INT(0), INT(2)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("chr_face", [INT(40301), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(40302), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvRyoteMae'])
    CallFunction("chr_set_pos", [INT(1), FLOAT(12.444999694824219), FLOAT(0.0), FLOAT(6.220998764038086), FLOAT(170.84295654296875)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(12.930000305175781), FLOAT(0.0), FLOAT(2.3559999465942383), FLOAT(76.46600341796875)])
    CallFunction("chr_set_pos", [INT(129), FLOAT(11.35799789428711), FLOAT(0.0), FLOAT(1.6059999465942383), FLOAT(12.423999786376953)])
    CallFunction("chr_set_pos", [INT(140), FLOAT(9.930000305175781), FLOAT(0.0), FLOAT(5.767999649047852), FLOAT(80.33798217773438)])
    CallFunction("chr_set_pos", [INT(150), FLOAT(9.106998443603516), FLOAT(0.0), FLOAT(8.454998016357422), FLOAT(164.51300048828125)])
    CallFunction("chr_set_pos", [INT(167), FLOAT(11.34000015258789), FLOAT(0.0), FLOAT(7.995998382568359), FLOAT(146.21795654296875)])
    CallFunction("chr_set_pos", [INT(176), FLOAT(8.458000183105469), FLOAT(0.0), FLOAT(2.26200008392334), FLOAT(45.06599426269531)])
    CallFunction("chr_set_pos", [INT(179), FLOAT(9.277999877929688), FLOAT(0.0), FLOAT(1.811999797821045), FLOAT(36.17498779296875)])
    CallFunction("chr_set_pos", [INT(175), FLOAT(12.930000305175781), FLOAT(0.0), FLOAT(2.3559999465942383), FLOAT(76.46600341796875)])
    CallFunction("chr_set_pos", [INT(153), FLOAT(11.830997467041016), FLOAT(0.0), FLOAT(0.6679999828338623), FLOAT(6.5019989013671875)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(12.444999694824219), FLOAT(0.0), FLOAT(6.220998764038086), FLOAT(257.1199951171875)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(11.3489990234375), FLOAT(0.0), FLOAT(5.97599983215332), FLOAT(77.2979736328125)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(6.092998504638672), FLOAT(1.109999656677246), FLOAT(5.341999053955078), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(8.08599853515625), FLOAT(1.114999771118164), FLOAT(0.5289998054504395), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(6.73699951171875), FLOAT(1.119999885559082), FLOAT(-4.5019989013671875), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(2.602999687194824), FLOAT(1.1180000305175781), FLOAT(-7.672998428344727), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(-2.6040000915527344), FLOAT(1.1239995956420898), FLOAT(-7.670000076293945), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40806), FLOAT(-6.73699951171875), FLOAT(1.1129999160766602), FLOAT(-4.502998352050781), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40807), FLOAT(-8.08199691772461), FLOAT(1.1180000305175781), FLOAT(0.5309998989105225), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40808), FLOAT(-6.093999862670898), FLOAT(1.109999656677246), FLOAT(5.340000152587891), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40801), FLOAT(90.0), FLOAT(50.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40802), FLOAT(90.0), FLOAT(85.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40803), FLOAT(90.0), FLOAT(125.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40804), FLOAT(90.0), FLOAT(160.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40805), FLOAT(90.0), FLOAT(198.5), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40806), FLOAT(90.0), FLOAT(236.0), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40807), FLOAT(90.0), FLOAT(273.5), FLOAT(0.0)])
    CallFunction("chr_set_rot", [INT(40808), FLOAT(90.0), FLOAT(311.25), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40601), FLOAT(12.931999206542969), FLOAT(1.9989995956420898), FLOAT(6.459999084472656), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40602), FLOAT(12.807998657226562), FLOAT(1.8319997787475586), FLOAT(6.688999176025391), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40603), FLOAT(13.043998718261719), FLOAT(1.8319997787475586), FLOAT(6.231998443603516), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40604), FLOAT(12.777999877929688), FLOAT(1.5920000076293945), FLOAT(6.782999038696289), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40605), FLOAT(13.076000213623047), FLOAT(1.5920000076293945), FLOAT(6.158998489379883), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40606), FLOAT(12.830997467041016), FLOAT(1.366999626159668), FLOAT(6.675998687744141), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40607), FLOAT(13.032997131347656), FLOAT(1.366999626159668), FLOAT(6.2519989013671875), FLOAT(62.93598937988281)])
    CallFunction("chr_set_pos", [INT(40608), FLOAT(12.93499755859375), FLOAT(1.2309999465942383), FLOAT(6.463998794555664), FLOAT(62.93598937988281)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(40301), INT(40302), INT(0)])
    CallFunction("chr_look_chr", [INT(40302), INT(40301), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(13.09000015258789), FLOAT(1.8209996223449707), FLOAT(2.1389999389648438), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11860)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3016), INT(-2), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait_f", [INT(3)])
    CallFunction("chr_set_alpha", [INT(175), INT(1), FLOAT(0.04999999701976776), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.629997253417969), FLOAT(1.679999828338623), FLOAT(2.120999336242676), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(11.824996948242188), FLOAT(1.9219999313354492), FLOAT(2.6409997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.704998016357422), FLOAT(1.740999698638916), FLOAT(2.756999969482422), INT(5), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(11.29800033569336), FLOAT(2.0169992446899414), FLOAT(2.743000030517578), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(2), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [FLOAT(1.0), FLOAT(5000.0), FLOAT(4.0), INT(3)])
    CallFunction("chr_look_chr", [INT(1), INT(175), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(175), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [multiply(INT(500), FLOAT(0.75)), '12 de Julho, 14:00'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(1), 'Voz'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', INT(11), INT(40271), 'Sr. Kincaid...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(1), ''])
    CallFunction("chr_set_display_name", [INT(167), 'Voz'])
    Command("Cmd_text_06", [INT(167), '<#E_2#M_2#B_0>', INT(11), INT(40272), 'Demorou, hein.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(167), ''])
    CallFunction("chr_look_chr", [INT(175), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(1), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.273998260498047), FLOAT(1.2119998931884766), FLOAT(6.205999374389648), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.039997100830078), FLOAT(-11.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.809999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.192996978759766), FLOAT(1.2819995880126953), FLOAT(6.185998916625977), INT(3), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.437999725341797), FLOAT(-15.280998229980469), FLOAT(-0.0), INT(3), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.795999526977539), INT(3), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    CallFunction("SOUND_PLAY_BGM", [INT(699), FLOAT(0.5), INT(0), FLOAT(2.0), INT(0), INT(0), INT(244)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(6.178998947143555), FLOAT(0.992999792098999), FLOAT(5.131999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.118000030517578), FLOAT(-101.260986328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.1399993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.161998748779297), FLOAT(0.9859998226165771), FLOAT(5.185998916625977), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.078000068664551), FLOAT(-101.48098754882812), FLOAT(-0.0), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(175), FLOAT(12.930000305175781), FLOAT(-0.0), FLOAT(2.3559999465942383), FLOAT(350.534912109375)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(12.930000305175781), FLOAT(-0.0), FLOAT(2.3559999465942383), FLOAT(350.534912109375)])
    CallFunction("chr_look_chr", [INT(175), INT(40802), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(40802), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(175), FLOAT(0.2999999523162842), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(9), FLOAT(0.2999999523162842), FLOAT(0.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.441999435424805), FLOAT(0.5559999942779541), FLOAT(2.1379995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.55999755859375), FLOAT(0.5969998836517334), FLOAT(8.897998809814453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.107999801635742), FLOAT(0.7339999675750732), FLOAT(1.5959997177124023), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(3.7189998626708984), FLOAT(0.873999834060669), FLOAT(-5.697999954223633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.132999420166016), FLOAT(1.316999912261963), FLOAT(-9.953998565673828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.947999954223633), FLOAT(0.7619998455047607), FLOAT(-5.196998596191406), INT(3), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(507), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.977996826171875), FLOAT(1.3289999961853027), FLOAT(2.7089996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.364999771118164), FLOAT(64.72799682617188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.494998931884766), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(13.031997680664062), FLOAT(1.3319997787475586), FLOAT(2.5959997177124023), INT(4), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_look_chr", [INT(175), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(1), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(175), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(9), FLOAT(0.5), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("sound_play_se", [INT(41174), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3017), INT(-2), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.5909998416900635), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_alpha", [INT(175), FLOAT(0.0), FLOAT(0.7999999523162842), INT(0)])
    CallFunction("chr_set_alpha", [INT(9), FLOAT(1.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_specular", [INT(9), FLOAT(2.0), FLOAT(5.0), FLOAT(5.0), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(9), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(12.90999984741211), FLOAT(1.6119999885559082), FLOAT(2.365999221801758), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.2749996185302734), FLOAT(176.60797119140625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6099998950958252), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7719998359680176), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(9), '#E[#50s0]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(9), 'Kincaid'])
    Command("Cmd_text_06", [INT(9), '<#E[0#160w#70s2]#M_2#B_0>', INT(11), INT(40273), 'Você tem certeza disso, jovem?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.414997100830078), FLOAT(1.3839998245239258), FLOAT(6.25), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.20499998331069946), FLOAT(-19.511993408203125), FLOAT(4.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0520000457763672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.368000030517578), FLOAT(1.3799996376037598), FLOAT(6.232999801635742), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.004999998956918716), FLOAT(-21.511993408203125), FLOAT(4.0), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    CallFunction("chr_face", [INT(167), '#L[110[autoL0]]#G[1]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(167), INT(1), FLOAT(0.5)])
    CallFunction("CHR_HEAD_YES", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(1), '<#L[1111110]#G[5]#M_0#B_0>', INT(11), INT(40274), 'Sim. Estou totalmente preparada e pronta.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(167), INT(-25), INT(15), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(167), '<#E[#20s7]#M[#20sF]#B_0>', INT(11), INT(40275), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(167), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(167), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(288.94091796875), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_face", [INT(167), '#E[#70s2]#M[#70s2]#B_0'])
    CallFunction("chr_look_reset", [INT(167), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(167), INT(-15), INT(-10), FLOAT(0.5)])
    Command("SetAnimation", [INT(167), INT(2), 'AniEvUdegumiFEnd'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(11.398998260498047), FLOAT(1.5079998970031738), FLOAT(7.993000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.045000076293945), FLOAT(-11.791999816894531), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.870999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.428997039794922), FLOAT(1.4869999885559082), FLOAT(7.966999053955078), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.924999237060547), FLOAT(-9.871997833251953), FLOAT(-2.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0190000534057617), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(167), INT(0), INT(0), FLOAT(0.8999998569488525)])
    CallFunction("chr_attach_obj", [INT(167), INT(2), 'RightHand_Point', 'hold'])
    CallFunction("chr_attach_play_animeclip", [INT(167), INT(2), 'close', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(167), INT(2), 'AniEvPhoneLook', INT(-1), INT(1), INT(8192)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(40200), FLOAT(0.09999999403953552)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(167), '<#E_2#M_2#B_0>', INT(11), INT(40276), 'Latoya. Seu trabalho está prestes a valer a pena.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(9), '<#E_0#M_2#B_0>', INT(11), INT(40277), 'Ligando de Creil Hills, é?'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3028), INT(520), INT(167), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'RightHand_Point', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(10.230998992919922), FLOAT(1.434999942779541), FLOAT(5.974998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.314998626708984), FLOAT(56.24800109863281), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.679999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.859999656677246), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(2.0)])
    CallFunction("chr_set_stealth", [INT(140), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_set_alpha", [INT(140), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(1067), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3018), INT(517), INT(140), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(1), FLOAT(0.5), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(1), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(140), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(140), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(140), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_look_chr", [INT(140), INT(167), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(9.954998016357422), FLOAT(1.50600004196167), FLOAT(5.776998519897461), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.244998931884766), FLOAT(-85.47198486328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1519999504089355), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.52499771118164), FLOAT(-93.031982421875), FLOAT(-0.0), INT(25), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("effect_stop", [INT(65535), INT(520), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(167), INT(2), 'AniWait', INT(0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(12.444999694824219), FLOAT(-0.0), FLOAT(6.220998764038086), FLOAT(257.1199951171875)])
    Command("Cmd_text_06", [INT(140), '<#E_0#M_0#B_0>', INT(11), INT(40278), '<C1>Este também é o resultado dos seus esforços, Dominique.', INT(10), 'Kincaid.'])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("chr_face", [INT(140), '#E[1110[autoE0]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(140), INT(9), FLOAT(0.6999998092651367)])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(167), INT(3), 'AniDetachPhone'])
    CallFunction("chr_look_chr", [INT(140), INT(1), FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(140), '#E[#70s9]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(10.05999755859375), FLOAT(1.3949999809265137), FLOAT(5.7239990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.39499998092651367), FLOAT(-106.27200317382812), FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0669994354248047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.115997314453125), FLOAT(1.3449997901916504), FLOAT(5.6529998779296875), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.47499990463256836), FLOAT(-107.552001953125), FLOAT(3.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.328000068664551), INT(10), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(2.0)])
    Command("SetAnimation", [INT(140), INT(2), 'AniEvRyoteMae', FLOAT(0.3999999761581421)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(140), INT(3), INT(0)])
    Command("Cmd_text_06", [INT(140), '<#E[#70sQ]#M_0#B_0>', INT(11), INT(40279), '<C1>Quanto à Agnès... Você está ciente do que esse', INT(10), 'procedimento implica?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-2.0), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(0.6999998092651367), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_ERASE", [INT(40801)])
    CallFunction("CHR_ERASE", [INT(40802)])
    CallFunction("CHR_ERASE", [INT(40803)])
    CallFunction("CHR_ERASE", [INT(40804)])
    CallFunction("CHR_ERASE", [INT(40805)])
    CallFunction("CHR_ERASE", [INT(40806)])
    CallFunction("CHR_ERASE", [INT(40807)])
    CallFunction("CHR_ERASE", [INT(40808)])
    CallFunction("CHR_ERASE", [INT(9)])
    CallFunction("CHR_ERASE", [INT(167)])
    CallFunction("CHR_ERASE", [INT(1)])
    CallFunction("CHR_ERASE", [INT(140)])
    CallFunction("CHR_SHOW", [INT(40301)])
    CallFunction("CHR_SHOW", [INT(40302)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3018), INT(518), INT(40302), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(1), FLOAT(0.5), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(1), INT(1), INT(0)])
    CallFunction("map_change_env", [INT(3)])
    CallFunction("screen_monotone_set_preset", [INT(2), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(11.878997802734375), FLOAT(1.2809996604919434), FLOAT(6.156999588012695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.244998931884766), FLOAT(-65.11199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2609996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.3249998092651367), FLOAT(-72.43197631835938), FLOAT(-0.0), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("chr_set_flag", [INT(40301), INT(16)])
    CallFunction("fade_in", [FLOAT(0.6999998092651367), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(40302), '<#E_2#M_2#B_0>', INT(11), INT(40447), '<C8>Seu bisavô, o Professor Epstein, forneceu a este', INT(10), 'mundo uma salvaguarda para a qual não há', INT(10), 'substituto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40302), '<#E[#40s3]#M_2#B_0>', INT(11), INT(40448), '<C8>No entanto... sua função primária só pode ser realizada', INT(10), "através de um certo 'fator' que foi passado", INT(10), 'a você pela sua mãe.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.42599868774414), FLOAT(1.3999996185302734), FLOAT(6.220998764038086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.364997863769531), FLOAT(47.76799011230469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.066999912261963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-14.204998016357422), FLOAT(61.12799072265625), FLOAT(-0.0), INT(20), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_start_eye_dart", [INT(40301), FLOAT(0.00014999997802078724), FLOAT(4.999998782295734e-05), FLOAT(0.1499999761581421), FLOAT(0.18000000715255737)])
    CallFunction("chr_face", [INT(40301), '#L[#70s7]#G[#70s5]#M[#70s2+5]#B_0'])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvRyoteMaeEnd', INT(-1), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(40302), '<#E[#40s2]#M_2#B_0>', INT(11), INT(40449), '<C8>O A∵D, e aqueles que se chamam de Vestígios, servem', INT(10), 'como presságios.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40302), '<#E[#40s2]#M_0#B_0>', INT(11), INT(40450), '<C8>Eles são seres que nunca deveriam ter aparecido nesta', INT(10), 'era — prova de que o atual contínuo espaço-tempo', INT(10), 'de Zemuria começou a flutuar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.014999389648438), FLOAT(1.435999870300293), FLOAT(6.1269989013671875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.604999542236328), FLOAT(-125.19198608398438), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.239999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.948997497558594), FLOAT(1.4719996452331543), FLOAT(6.106998443603516), INT(15), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.684999465942383), FLOAT(-122.83200073242188), FLOAT(6.0), INT(15), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.059999942779541), INT(15), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(7.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("CHR_SET_POS_REL", [INT(40302), INT(40301), INT(0), INT(0), FLOAT(0.5999999046325684), INT(180)])
    CallFunction("chr_look_chr", [INT(40301), INT(40302), INT(0)])
    CallFunction("chr_look_chr", [INT(40302), INT(40301), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(40301), INT(10), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(40302), INT(10), INT(1)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEv71550', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEv71550', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(40302), '#E[#50s8]#M[#50s0]#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(40301), '#L[#70s7]#G[#70s5]#M[#70sG+5]#B_0'])
    Command("Cmd_text_06", [INT(40302), '<#E[#50s8]#M_0#B_0>', INT(11), INT(40451), '<C8>Mesmo assim, há uma alta probabilidade de que o plano do seu', INT(10), 'pai de cravar uma lâmina nos céus acabe', INT(10), 'sendo um sucesso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40302), INT(-8), INT(0), FLOAT(1.0999999046325684)])
    Command("Cmd_text_06", [INT(40302), '<#L[#40s1]#G[#40s5]#M_0#B_0>', INT(11), INT(40452), '<C8>Se isso acontecer, todos os meus truques e esquemas acabarão', INT(10), 'sendo inúteis, e não haverá necessidade da salvaguarda', INT(10), 'do Professor Epstein.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(11.95699691772461), FLOAT(1.49399995803833), FLOAT(6.127998352050781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.9649996757507324), FLOAT(-50.47200012207031), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.628000020980835), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.944000244140625), FLOAT(1.489999771118164), FLOAT(6.112998962402344), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.924999237060547), FLOAT(-52.75199890136719), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8569998741149902), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.899993896484375), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(40302), '<#E[#50s3]#M_2#B_0>', INT(11), INT(40453), '<C8>E você, querida garota, será poupada de ter que', INT(10), 'seguir os passos de Lilia e Sophie.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(40302), INT(0), INT(0), FLOAT(1.0999999046325684)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEv71550End'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(40301), INT(2), 'AniWait', FLOAT(0.5)])
    Command("Cmd_text_06", [INT(40302), '<#E[#50s0]#M_0#B_0>', INT(11), INT(40454), '<C8>Agnès... Se eu puder fazer apenas um pedido, é que você', INT(10), 'escolha pelo bem do que mais importa para você, acima', INT(10), 'de tudo.'])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(12.376998901367188), FLOAT(1.3829998970031738), FLOAT(6.209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.527000427246094), FLOAT(45.597991943359375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8450000286102295), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9499998092651367), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(15), INT(2), INT(-1)])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(40301), '#L[#30s1]#G[30s5]#M[#30s2]#B_0'])
    CallFunction("chr_look_reset", [INT(40301), FLOAT(1.1999998092651367)])
    CallFunction("chr_look_dir", [INT(40301), INT(-10), INT(0), FLOAT(1.1999998092651367)])
    CallFunction("chr_face", [INT(1), '#E[3]#M[2]#B_0'])
    CallFunction("chr_look_reset", [INT(1), FLOAT(1.1999998092651367)])
    CallFunction("chr_look_dir", [INT(1), INT(-10), INT(0), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("fade_out", [FLOAT(0.6999998092651367), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_SHOW", [INT(40801)])
    CallFunction("CHR_SHOW", [INT(40802)])
    CallFunction("CHR_SHOW", [INT(40803)])
    CallFunction("CHR_SHOW", [INT(40804)])
    CallFunction("CHR_SHOW", [INT(40805)])
    CallFunction("CHR_SHOW", [INT(40806)])
    CallFunction("CHR_SHOW", [INT(40807)])
    CallFunction("CHR_SHOW", [INT(40808)])
    CallFunction("CHR_SHOW", [INT(9)])
    CallFunction("CHR_SHOW", [INT(167)])
    CallFunction("CHR_SHOW", [INT(1)])
    CallFunction("CHR_SHOW", [INT(140)])
    CallFunction("CHR_ERASE", [INT(40301)])
    CallFunction("CHR_ERASE", [INT(40302)])
    CallFunction("screen_monotone_set_preset", [INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(517), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(518), INT(0), FLOAT(0.0)])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(140), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(1), '#E[#50s1]#M[#50s0]#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemune', INT(-1), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', INT(11), INT(40280), 'Sim. Considere feito.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(12.46099853515625), FLOAT(1.1499996185302734), FLOAT(6.274999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.470996856689453), FLOAT(-121.5989990234375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3289995193481445), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.46099853515625), FLOAT(1.1499996185302734), FLOAT(6.274999618530273), INT(4), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.470996856689453), FLOAT(-121.5989990234375), FLOAT(7.0), INT(4), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.177000045776367), INT(4), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(22.699996948242188), INT(4), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(167), INT(1), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E[#50s1]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(1), INT(-25), INT(0), FLOAT(1.1999998092651367)])
    CallFunction("sound_play_se", [INT(1067), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41166), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3029), INT(528), INT(1), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(528), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_rim_power", [INT(1), INT(5), FLOAT(3.0), INT(3), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(1), INT(2), INT(2), INT(2), FLOAT(3.0), INT(3), INT(0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("SOUND_PLAY_BGM", [INT(5206), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(12.417999267578125), FLOAT(1.3579998016357422), FLOAT(6.1529998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.52499771118164), FLOAT(105.08798217773438), FLOAT(-5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2009997367858887), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.409000396728516), FLOAT(1.3329997062683105), FLOAT(6.181999206542969), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.444999694824219), FLOAT(99.5679931640625), FLOAT(-2.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4609999656677246), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(1), '<#E[#50sP]#M_0#B_0>', INT(11), INT(40281), 'Fiquei tocada com a verdade sobre minha mãe e', INT(10), 'avó. Com tudo o que significava para elas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E[#50s1]#M_0#B_0>', INT(11), INT(40282), 'E hoje, as esperanças que elas herdaram com tanto carinho', INT(10), 'foram colocadas sob meus cuidados.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(1), INT(0), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(12.38399887084961), FLOAT(1.246999740600586), FLOAT(6.3489990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.194999694824219), FLOAT(72.68798828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.185999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(19.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.377998352050781), FLOAT(1.2039999961853027), FLOAT(6.302000045776367), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.194999694824219), FLOAT(73.88800048828125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.446000099182129), INT(15), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', INT(11), INT(40283), 'Honestamente, não posso dizer que a ficha caiu — a ideia de fazer', INT(10), 'isso pelo bem do futuro de Zemuria.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E[#60s1]#M_0#B_0'])
    CallFunction("chr_look_dir", [INT(1), INT(-12), INT(0), FLOAT(1.1999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(1), '<#E[#60s1#600w0]#M_0#B_0>', INT(11), INT(40284), 'Mas fazer isso por aqueles que amamos e', INT(10), 'queremos bem...? Essa é uma motivação que acho que cada um de', INT(10), 'nós compartilha.'])
    CallFunction("wait", [INT(6)])
    CallFunction("chr_look_dir", [INT(1), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(11.472999572753906), FLOAT(1.3889999389648438), FLOAT(8.066997528076172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.6749999523162842), FLOAT(-22.511993408203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.743000030517578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_dir", [INT(167), INT(-20), INT(-12), FLOAT(1.1999998092651367)])
    Command("SetAnimation", [INT(167), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(167), '<#L[#50s1]#G[#50s4]#M[2]#B_0>', INT(11), INT(40285), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(9.947998046875), FLOAT(1.50600004196167), FLOAT(5.8079986572265625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.164997100830078), FLOAT(-81.1519775390625), FLOAT(-3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9719998836517334), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.186999797821045), INT(12), INT(2), INT(-1)])
    CallFunction("chr_look_dir", [INT(140), INT(-15), INT(0), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(140), '<#L[#50s1]#G[#50s5]#M_0#B_0>', INT(11), INT(40286), '<C1>Obrigada. De verdade.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_look_chr", [INT(176), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(179), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(129), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(153), INT(1), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(129), 'Voz'])
    Command("Cmd_text_06", [INT(129), '<#L_0#G[4]#M_2#B_0>', INT(11), INT(40287), '<C4>Eu... vejo que sua mente está decidida.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(129), ''])
    CallFunction("chr_set_display_name", [INT(179), 'Voz'])
    Command("Cmd_text_06", [INT(179), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(40288), '<C2>Ahaha! Mais uma série de cenas de parar o coração', INT(10), 'desta vez, não foi?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(179), ''])
    CallFunction("camera_lookat", [FLOAT(11.834999084472656), FLOAT(0.4239999055862427), FLOAT(1.74399995803833), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.554999828338623), FLOAT(107.20797729492188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.48799991607666), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.444999694824219), FLOAT(1.440999984741211), FLOAT(1.3859996795654297), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.084999084472656), FLOAT(172.16796875), FLOAT(3.0), INT(4), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4169998168945312), INT(4), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(12.930000305175781), FLOAT(0.0), FLOAT(2.3559999465942383), FLOAT(276.5909423828125)])
    CallFunction("chr_set_pos", [INT(140), FLOAT(9.930000305175781), FLOAT(0.0), FLOAT(5.767999649047852), FLOAT(160.54400634765625)])
    Command("SetAnimation", [INT(140), INT(2), 'AniEvRyoteMaeEnd'])
    CallFunction("chr_face", [INT(167), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(9), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(140), '#E_8#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(140), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(167), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(179), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(179), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(179), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(140), INT(129), FLOAT(0.5)])
    CallFunction("chr_look_dir", [INT(167), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41027), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3019), INT(-2), INT(129), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3019), INT(-2), INT(153), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(129), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    CallFunction("chr_set_alpha", [INT(153), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("camera_lookat", [FLOAT(8.767997741699219), FLOAT(0.503000020980835), FLOAT(2.0260000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.714999198913574), FLOAT(-94.031982421875), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8289999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.775997161865234), FLOAT(1.4129996299743652), FLOAT(1.985999584197998), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.805000305175781), FLOAT(-106.75198364257812), FLOAT(-2.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.299999237060547), INT(3), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3020), INT(-2), INT(179), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3020), INT(-2), INT(176), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(-2), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(-2), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_set_alpha", [INT(179), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_alpha", [INT(176), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_lookat", [FLOAT(12.420997619628906), FLOAT(1.316999912261963), FLOAT(5.060998916625977), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.674999237060547), FLOAT(-6.351999282836914), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.793999671936035), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.474998474121094), FLOAT(1.315999984741211), FLOAT(5.066999435424805), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_look_chr", [INT(167), INT(129), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(167), '<#E_2#M_2#B_0>', INT(11), INT(40289), 'A igreja e as cobras... Vou avisar logo de cara.', INT(10), 'Não interfiram.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(9), INT(129), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(9), '<#E[110[autoE0]]#M_2#B_0>', INT(11), INT(40290), 'Ora, ora. Eles não fizeram nada além de ficar de braços cruzados', INT(10), 'e assistir até agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(11.329998016357422), FLOAT(1.4210000038146973), FLOAT(1.6339998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.434999465942383), FLOAT(-148.552001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0199999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.5149993896484375), FLOAT(-153.751953125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    CallFunction("CHR_HEAD_YES", [INT(129), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_display_name", [INT(129), 'Santa de Branco'])
    Command("Cmd_text_06", [INT(129), '<#L[#50s1#170w5]#G[#50s1#170w5]#M_2#B_0>', INT(11), INT(40291), 'De fato. Agnès, não tenho nada além do maior respeito', INT(10), 'pela sua decisão.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(129), '#E[#50s3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(129), INT(140), FLOAT(0.6999998092651367)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(11.567996978759766), FLOAT(1.2139997482299805), FLOAT(1.5169997215270996), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.674999237060547), FLOAT(156.24798583984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.261999130249023), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(11.46500015258789), FLOAT(1.180999755859375), FLOAT(2.048999786376953), INT(10), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.314998626708984), FLOAT(155.0479736328125), FLOAT(-0.0), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.852998733520508), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("chr_set_flag", [INT(140), INT(16)])
    Command("Cmd_text_06", [INT(129), '<#E_K#M_2#B_0>', INT(11), INT(40292), 'O veredito contra você, no entanto, Latoya Hamilton,', INT(10), 'não será revogado.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(10.105998992919922), FLOAT(1.494999885559082), FLOAT(5.724998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.754999160766602), FLOAT(68.40798950195312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8509998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.152000427246094), FLOAT(1.4779996871948242), FLOAT(5.679998397827148), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.594999313354492), FLOAT(70.12799072265625), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8179998397827148), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    CallFunction("chr_look_chr", [INT(179), INT(140), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(129), FLOAT(0.6999998092651367)])
    CallFunction("chr_look_dir", [INT(140), INT(-12), INT(0), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(140), '<#E[9]#M_0#B_0>', INT(11), INT(40293), '<C1>Como é natural.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', INT(11), INT(40294), 'Nina... Professora...'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(1), '#E[99998[autoE8]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(140), FLOAT(0.6999998092651367)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(9.267997741699219), FLOAT(1.364999771118164), FLOAT(1.8779997825622559), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(15.59499740600586), FLOAT(-115.95199584960938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0749998092651367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.27199935913086), FLOAT(1.3839998245239258), FLOAT(1.8629999160766602), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.875), FLOAT(-125.27200317382812), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9909999370574951), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.5), FLOAT(0.5)])
    Command("SetAnimation", [INT(179), INT(2), 'AniEvTekosiRyote'])
    CallFunction("chr_look_chr", [INT(179), INT(1), FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(179), '<#E[#60s1]#M_0#B_0>', INT(11), INT(40295), 'Hihi. Bem, para nós, é aqui que a terceira', INT(10), 'fase engata de vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(179), '<#L[#60s7]#G[#60s3]#M_0#B_0>', INT(11), INT(40296), 'Embora eu tenha que dizer, a construção para o clímax nunca', INT(10), 'foi tão explosiva!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(8.535999298095703), FLOAT(1.6369996070861816), FLOAT(2.283999443054199), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.885000228881836), FLOAT(-176.71197509765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0039997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.50899887084961), FLOAT(1.6399998664855957), FLOAT(2.2739992141723633), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.244998931884766), FLOAT(-168.6319580078125), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.174999713897705), INT(15), INT(2), INT(-1)])
    Command("SetAnimation", [INT(176), INT(2), 'AniEvTekosiEnd'])
    CallFunction("flag", [INT(33572)])
    JumpWhenFalse("Loc_72", LoadResult(0))
    Command("Cmd_text_06", [INT(176), '<#E[#60s1]#M_0#B_0>', INT(11), INT(40297), 'Além disso, minhas obrigações com o professor foram cumpridas.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[#60s0]#M_0#B_0>', INT(11), INT(40298), 'Já que isso também se alinha com as esperanças do Grão-Mestre,', INT(10), 'vamos observar na íntegra a extensão do potencial humano.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_73')

    Label("Loc_72")

    Command("Cmd_text_06", [INT(176), '<#E[#60s1]#M_0#B_0>', INT(11), INT(40299), 'Hm. Embora eu me pergunte o que se desenrolou do lado', INT(10), 'do professor, esses eventos ocorreram precisamente', INT(10), 'da maneira que nosso Grão-Mestre esperava.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(176), '<#E[#60s0]#M_0#B_0>', INT(11), INT(40300), 'Vamos observar na íntegra a extensão do potencial humano.'])
    CallFunction("wait_prompt", [])

    Label("Loc_73")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_look_chr", [INT(150), INT(179), FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(150), 'Voz'])
    Command("Cmd_text_06", [INT(150), '<#E_8#M_0#B_0>', INT(11), INT(40301), '<C1>Minha nossa... Detesto deixar uma impressão parecida com a da', INT(10), 'sua laia, mas, fazer o quê.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(150), ''])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.779998779296875), FLOAT(0.8179998397827148), FLOAT(8.506999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.708999633789062), FLOAT(1.7549996376037598), FLOAT(1.3940000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.141998291015625), FLOAT(1.116999626159668), FLOAT(8.494998931884766), FLOAT(2.1999998092651367), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(167), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(129), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(179), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(9), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(140), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(167), INT(2), 'AniEvTekosiEnd', FLOAT(0.3999999761581421), FLOAT(0.7999999523162842)])
    CallFunction("chr_turn_to", [INT(140), FLOAT(20.9219970703125), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_look_reset", [INT(140), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(140), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(129), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(153), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(179), INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(176), INT(150), FLOAT(0.5)])
    CallFunction("chr_set_stealth", [INT(150), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_set_alpha", [INT(150), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41542), FLOAT(-12.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3018), INT(518), INT(150), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(1), FLOAT(0.5), FLOAT(0.0), '', or1(INT(3), INT(1))])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(518), INT(1), INT(1), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(9.118999481201172), FLOAT(1.5769996643066406), FLOAT(8.43499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.606998443603516), FLOAT(-46.35099792480469), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1009998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.68699836730957), FLOAT(-50.430999755859375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_chr", [INT(150), INT(9), FLOAT(0.7999999523162842)])
    CallFunction("chr_set_pos", [INT(167), FLOAT(11.337997436523438), FLOAT(0.0), FLOAT(7.995998382568359), FLOAT(271.43994140625)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(12.930000305175781), FLOAT(-0.0), FLOAT(2.3559999465942383), FLOAT(326.5609130859375)])
    Command("Cmd_text_06", [INT(150), '<#E[998]#M_0#B_0>', INT(11), INT(40302), '<C1>O assessor presidencial foi bem espertinho.', INT(10), 'Embora eu suponha que não tenho moral pra falar.'])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("chr_face", [INT(150), '#E[#60s1]#M[00[autoM0]]#B_0'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(9), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(9), '<#E_0#M_2#B_0>', INT(11), INT(40303), 'Exatamente, considerando sua própria correspondência secreta', INT(10), 'com o professor.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(10.39999771118164), FLOAT(1.3399996757507324), FLOAT(6.540998458862305), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.672998428344727), FLOAT(-155.990966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7179994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(10.527999877929688), FLOAT(1.3629999160766602), FLOAT(6.48499870300293), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.352998733520508), FLOAT(-158.43096923828125), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(2.0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    Command("Cmd_text_06", [INT(167), '<#E_2#M_2#B_0>', INT(11), INT(40304), 'Hmph... Algo a ver com o local de origem do', INT(10), 'Professor Epstein, não foi?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(140), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(140), INT(167), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(140), '<#E_0#M_0#B_0>', INT(11), INT(40305), '<C1>Sim. Ele buscou permissão para estar aqui no caso', INT(10), 'de essas circunstâncias acontecerem.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_08", [INT(65535), INT(19), INT(16), INT(13), INT(11), INT(40306), '<C4>Três minutos para o Grande Reset...'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(140), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(9), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(153), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(150), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(176), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(179), '#E_2#M_0#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvTemuneEnd'])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(1), INT(50), INT(-10), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(140), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(140), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(167), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(167), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(9), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(9), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(129), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(129), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(153), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(153), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(179), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(179), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(176), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_look_reset", [INT(150), FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(150), INT(50), INT(0), FLOAT(0.7999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(12.16299819946289), FLOAT(1.5939998626708984), FLOAT(6.304998397827148), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-44.24699401855469), FLOAT(-128.31097412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2809996604919434), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5529999732971191), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(3.0)])
    CallFunction("sound_stop_bgm", [INT(10), INT(0)])
    CallFunction("chr_set_display_name", [INT(176), 'Tower Control Holo'])
    Command("Cmd_text_06", [INT(176), '<#E_0#M[0]#B_0>', INT(11), INT(40307), '<C1>Hacking do Grande Reset via Oct-Gênesis embutida', INT(10), 'na Torre Trion iniciado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(176), ''])
    CallFunction("chr_face", [INT(1), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_reset", [INT(1), FLOAT(0.5)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(62.93598937988281), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.375999450683594), FLOAT(1.3489999771118164), FLOAT(6.224998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(12.205997467041016), FLOAT(1.316999912261963), FLOAT(7.202999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.477996826171875), FLOAT(1.3509998321533203), FLOAT(6.24799919128418), INT(5), INT(2), INT(-1)])
    CallFunction("camera_fov", [FLOAT(16.399993896484375), INT(15), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(167), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(9), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(140), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(129), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(153), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(179), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(176), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(150), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(167), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(9), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(140), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(129), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(153), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(179), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(176), INT(1), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(150), INT(1), FLOAT(0.5)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09160', INT(-1)])
    CallFunction("chr_set_display_name", [INT(176), 'Tower Control Holo'])
    Command("Cmd_text_06", [INT(176), '<#E_0#M[0]#B_0>', INT(11), INT(40308), '<C1>Sucessor Compatível: Tipo Claudel. Por favor, libere o', INT(10), 'Modo Tuner-Diva.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(176), ''])
    Command("Cmd_text_06", [INT(1), '<#E[#50s2]#M_2#B_0>', INT(11), INT(40309), '...Certo!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv09161', FLOAT(0.3999999761581421)])
    CallFunction("wait", [INT(1)])
    CallFunction("SOUND_PLAY_BGM", [INT(2468), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.493000030517578), FLOAT(1.2749996185302734), FLOAT(6.22599983215332), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.86699676513672), FLOAT(65.31298828125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4860000610351562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.908999443054199), INT(5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(21.699996948242188), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(528), FLOAT(1.0), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_specular", [INT(1), INT(5), INT(5), INT(5), FLOAT(1.5), INT(3), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(42006), FLOAT(-8.0), INT(1), FLOAT(0.0), FLOAT(0.7999999523162842), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42011), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42151), FLOAT(-14.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_lookat", [FLOAT(6.069999694824219), FLOAT(1.1119999885559082), FLOAT(5.318998336791992), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.3729991912841797), FLOAT(-129.44696044921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9049999713897705), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9779999256134033), INT(2), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(22.699996948242188), INT(2), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(140), FLOAT(9.930000305175781), FLOAT(0.0), FLOAT(5.767999649047852), FLOAT(80.968994140625)])
    CallFunction("chr_set_pos", [INT(167), FLOAT(11.337997436523438), FLOAT(0.0), FLOAT(7.995998382568359), FLOAT(160.5999755859375)])
    CallFunction("chr_set_pos", [INT(150), FLOAT(9.106998443603516), FLOAT(0.0), FLOAT(8.454998016357422), FLOAT(125.06097412109375)])
    Command("SetAnimation", [INT(167), INT(2), 'AniWait', INT(0)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3009), INT(508), INT(40801), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42011), FLOAT(-24.0), FLOAT(0.19999998807907104)])
    CallFunction("sound_set_se_volume", [INT(42151), FLOAT(-24.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.768999099731445), FLOAT(1.1519999504089355), FLOAT(-2.687999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(7.871999740600586), FLOAT(1.6039996147155762), FLOAT(-7.531000137329102), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(22.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.993999481201172), FLOAT(0.9089999198913574), FLOAT(-2.7669992446899414), INT(3), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.167999267578125), FLOAT(1.4989995956420898), FLOAT(-7.649999618530273), INT(3), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(8.0), FLOAT(2.0)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(9), INT(16)])
    CallFunction("chr_set_flag", [INT(153), INT(16)])
    CallFunction("chr_set_flag", [INT(129), INT(16)])
    CallFunction("chr_set_flag", [INT(167), INT(16)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3010), INT(509), INT(40802), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(509), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(510), INT(40803), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.9549999237060547), FLOAT(1.0399999618530273), FLOAT(-7.425998687744141), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.48699951171875), FLOAT(0.23399996757507324), FLOAT(-11.632999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.4440000057220459), FLOAT(0.7689998149871826), FLOAT(-8.049999237060547), INT(3), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(5.658998489379883), FLOAT(0.3869999647140503), FLOAT(-11.395999908447266), INT(3), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3012), INT(511), INT(40804), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3013), INT(512), INT(40805), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-8.052997589111328), FLOAT(0.6999998092651367), FLOAT(-1.4930000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.935997009277344), FLOAT(0.24699997901916504), FLOAT(3.0450000762939453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.469999313354492), FLOAT(1.0139999389648438), FLOAT(-0.8249998092651367), INT(3), INT(0), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.147998809814453), FLOAT(0.22200000286102295), FLOAT(2.8439998626708984), INT(3), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(502), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(510), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(503), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(511), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(512), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(506), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3014), INT(513), INT(40806), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(513), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(513), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3015), INT(514), INT(40807), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(514), INT(1), FLOAT(1.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.055999755859375), FLOAT(1.1419997215270996), FLOAT(5.297998428344727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-23.47100067138672), FLOAT(131.22900390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5239996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.055999755859375), FLOAT(1.0869998931884766), FLOAT(5.297998428344727), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.190999984741211), FLOAT(131.948974609375), FLOAT(-0.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6479997634887695), INT(3), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(18.899993896484375), INT(3), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41147), FLOAT(-10.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3015), INT(515), INT(40808), INT(0), INT(0), FLOAT(-0.01499999687075615), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(515), INT(2), FLOAT(2.5), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(515), INT(1), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.420997619628906), FLOAT(1.364999771118164), FLOAT(6.201000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(30.986000061035156), FLOAT(-117.65399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.1969995498657227), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(12.43899917602539), FLOAT(1.2769999504089355), FLOAT(6.211999893188477), INT(8), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(32.32899475097656), FLOAT(-117.53799438476562), FLOAT(-0.0), INT(8), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8119993209838867), INT(8), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(22.699996948242188), INT(8), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42011), FLOAT(-14.0), FLOAT(0.19999998807907104)])
    CallFunction("sound_set_se_volume", [INT(42151), FLOAT(-14.0), FLOAT(0.19999998807907104)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(508), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3021), INT(520), INT(40601), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3022), INT(521), INT(40602), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3023), INT(522), INT(40603), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3024), INT(523), INT(40604), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3025), INT(524), INT(40605), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3026), INT(525), INT(40606), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3027), INT(526), INT(40607), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(3)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3022), INT(527), INT(40608), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_color", [INT(65535), INT(527), FLOAT(0.6999998092651367), FLOAT(0.2999999523162842), FLOAT(0.2999999523162842), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(522), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(523), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(524), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(525), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(526), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(527), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(520), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(521), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(522), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(523), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(524), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(525), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(526), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("effect_set_alpha", [INT(65535), INT(527), INT(1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_lookat", [FLOAT(7.281000137329102), FLOAT(4.559000015258789), FLOAT(3.7639999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.252998352050781), FLOAT(-116.1309814453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.100997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.640998840332031), INT(10), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(29.199996948242188), INT(10), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("map_set_light_color", [FLOAT(3.0), FLOAT(3.0), FLOAT(3.0), FLOAT(3.0), INT(0), INT(-1)])
    CallFunction("map_set_shadow_color", [FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(3.0), INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2165d
    set_current_function("EV_04_14_02_END")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_02_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21681
    set_current_function("CN_05_00_03")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(3083), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.076999664306641), UNDEF(0x0), FLOAT(2.48699951171875), UNDEF(0x0), FLOAT(10.621997833251953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.0), UNDEF(0x0), FLOAT(2.0289993286132812), UNDEF(0x0), FLOAT(12.27199935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-5.788000106811523), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.612998962402344), UNDEF(0x0), FLOAT(302.8719482421875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-6.487998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.451000213623047), UNDEF(0x0), FLOAT(305.969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0), FLOAT(-7.427000045776367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.9739990234375), UNDEF(0x0), FLOAT(323.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0), FLOAT(-7.067998886108398), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.018997192382812), UNDEF(0x0), FLOAT(336.2860107421875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0), FLOAT(-7.448999404907227), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.483997344970703), UNDEF(0x0), FLOAT(348.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(15004), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.838998794555664), UNDEF(0x0), FLOAT(0.6419999599456787), UNDEF(0x0), FLOAT(12.558998107910156), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyote', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11900), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.239999771118164), UNDEF(0x0), FLOAT(1.2760000228881836), UNDEF(0x0), FLOAT(12.657997131347656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.665998458862305), UNDEF(0x0), FLOAT(177.5570068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.171999931335449), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "Wow, we're so high up! If only it wasn't raining.", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E_4#M_4#B[3]>', UNDEF(0x0), 'Though, I have to admit, it adds to the ambience.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Quatre, come on, take a look!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8120), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "Haha. I'm good. I've been here before, anyway, so—", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.312999725341797), UNDEF(0x0), FLOAT(1.2760000228881836), UNDEF(0x0), FLOAT(12.770999908447266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.191997528076172), UNDEF(0x0), FLOAT(-80.0479736328125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9600000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0), FLOAT(124.89797973632812), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E[2]#M_4#B_0>', UNDEF(0x0), "Aww, don't be like that! The fun is in looking", UNDEF(0x0), INT(10), UNDEF(0x0), 'together!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), 'Come on!', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0), FLOAT(-6.099998474121094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.173999786376953), UNDEF(0x0), FLOAT(308.4158935546875), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0), FLOAT(-7.105998992919922), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.402000427246094), UNDEF(0x0), FLOAT(320.833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0), FLOAT(-6.812999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.43899917602539), UNDEF(0x0), FLOAT(336.2860107421875), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-7.5709991455078125), UNDEF(0x0), FLOAT(0.28600001335144043), UNDEF(0x0), FLOAT(13.044998168945312), UNDEF(0x0), FLOAT(340.73193359375), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50026', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<KR>Ah...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.599998474121094), UNDEF(0x0), FLOAT(1.175999641418457), UNDEF(0x0), FLOAT(12.60799789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.252998352050781), UNDEF(0x0), FLOAT(-164.573974609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.045999526977539), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), 'Well? What do you think?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.20800018310547), UNDEF(0x0), FLOAT(-0.312999963760376), UNDEF(0x0), FLOAT(28.249000549316406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.161998748779297), UNDEF(0x0), FLOAT(2.1519994735717773), UNDEF(0x0), FLOAT(14.381999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.329998016357422), UNDEF(0x0), FLOAT(2.296999931335449), UNDEF(0x0), FLOAT(29.31999969482422), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[4]#M[2]#B_0>', UNDEF(0x0), '<K>...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[4]#M_4#B_0>', UNDEF(0x0), "<K>...The view's really nice. I'm glad we all got to see this", UNDEF(0x0), INT(10), UNDEF(0x0), 'together.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8120), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), '<KR>Riiight?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.439998626708984), UNDEF(0x0), FLOAT(1.307999610900879), UNDEF(0x0), FLOAT(12.031997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.495994567871094), UNDEF(0x0), FLOAT(-43.2659912109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.663999557495117), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-7.602998733520508), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.28799819946289), UNDEF(0x0), FLOAT(89.5889892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8120), UNDEF(0x0), FLOAT(-6.965000152587891), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(12.372997283935547), UNDEF(0x0), FLOAT(281.4349365234375), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8121), UNDEF(0x0), INT(8120), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8121), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<KR>Nika never was one to take no for an answer.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0), INT(8120), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8122), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Haha... But that's part of what makes her so", UNDEF(0x0), INT(10), UNDEF(0x0), 'charming.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(8122), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8122), UNDEF(0x0), '<#E_0#M_0#B[7]>', UNDEF(0x0), '<K>Say, can we see your office from here?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(8122), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), "<K>Sure, I don't see why not. It's only drizzling. Should", UNDEF(0x0), INT(10), UNDEF(0x0), 'be somewhere in that direction...', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_05_00_03

    CallFunction("EVENT_BEGIN", [INT(3083)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-5.076999664306641), FLOAT(2.48699951171875), FLOAT(10.621997833251953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.0), FLOAT(2.0289993286132812), FLOAT(12.27199935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(39.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(8120), '', '', INT(0)])
    CallFunction("chr_create", [INT(8121), '', '', INT(0)])
    CallFunction("chr_create", [INT(8122), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8120), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8121), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8122), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-5.788000106811523), FLOAT(-0.0), FLOAT(12.612998962402344), FLOAT(302.8719482421875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-6.487998962402344), FLOAT(0.0), FLOAT(12.451000213623047), FLOAT(305.969970703125)])
    CallFunction("chr_set_pos", [INT(8120), FLOAT(-7.427000045776367), FLOAT(0.0), FLOAT(12.9739990234375), FLOAT(323.8399658203125)])
    CallFunction("chr_set_pos", [INT(8121), FLOAT(-7.067998886108398), FLOAT(0.0), FLOAT(12.018997192382812), FLOAT(336.2860107421875)])
    CallFunction("chr_set_pos", [INT(8122), FLOAT(-7.448999404907227), FLOAT(0.0), FLOAT(11.483997344970703), FLOAT(348.614990234375)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(4), FLOAT(0.2999999523162842)])
    CallFunction("CHR_DISABLE", [INT(15002)])
    CallFunction("CHR_DISABLE", [INT(15003)])
    CallFunction("CHR_DISABLE", [INT(15004)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(-4.838998794555664), FLOAT(0.6419999599456787), FLOAT(12.558998107910156), INT(3), INT(3), INT(-1)])
    Command("SetAnimation", [INT(8120), INT(2), 'AniEvTekosiRyote', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(8120), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(8120), INT(0)])
    CallFunction("chr_look_chr", [INT(8122), INT(8120), INT(0)])
    CallFunction("chr_look_chr", [INT(8121), INT(8120), INT(0)])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11900)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.239999771118164), FLOAT(1.2760000228881836), FLOAT(12.657997131347656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.665998458862305), FLOAT(177.5570068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.171999931335449), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(8120), '<#E_4#M_4#B_0>', 'Uau, estamos tão alto! Se ao menos não estivesse chovendo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8120), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8120), '<#E_4#M_4#B[3]>', 'Embora, tenho que admitir, dá um clima legal.', INT(10), 'Quatre, vem cá, dá uma olhada!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(4), INT(8120), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_A#B_0>', 'Haha. Tô de boa. Já estive aqui antes, de qualquer forma, então—'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.312999725341797), FLOAT(1.2760000228881836), FLOAT(12.770999908447266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.191997528076172), FLOAT(-80.0479736328125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.9600000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_turn_to", [INT(8120), FLOAT(124.89797973632812), FLOAT(170.0), INT(0), INT(3)])
    Command("Cmd_text_06", [INT(8120), '<#E[2]#M_4#B_0>', 'Ahh, não seja assim! A graça é olharmos', INT(10), 'juntos!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8120), INT(2), 'AniEvTeburi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8120), '<#E[5]#M_4#B_0>', 'Vamos lá!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_turn", [INT(8120)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_set_pos", [INT(8122), FLOAT(-6.099998474121094), FLOAT(0.0), FLOAT(12.173999786376953), FLOAT(308.4158935546875)])
    CallFunction("chr_set_pos", [INT(8120), FLOAT(-7.105998992919922), FLOAT(0.0), FLOAT(12.402000427246094), FLOAT(320.833984375)])
    CallFunction("chr_set_pos", [INT(8121), FLOAT(-6.812999725341797), FLOAT(0.0), FLOAT(11.43899917602539), FLOAT(336.2860107421875)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("CHR_LOOK_RESET", [INT(4), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_flag", [INT(4), INT(8)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-7.5709991455078125), FLOAT(0.28600001335144043), FLOAT(13.044998168945312), FLOAT(340.73193359375)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEv50026', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0>', '<KR>Ah...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-7.599998474121094), FLOAT(1.175999641418457), FLOAT(12.60799789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.252998352050781), FLOAT(-164.573974609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.045999526977539), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(8120), '<#E_4#M_4#B_0>', 'E aí? O que acha?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-16.20800018310547), FLOAT(-0.312999963760376), FLOAT(28.249000549316406), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-7.161998748779297), FLOAT(2.1519994735717773), FLOAT(14.381999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.329998016357422), FLOAT(2.296999931335449), FLOAT(29.31999969482422), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(4), '<#E[4]#M[2]#B_0>', '<K>...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E[4]#M_4#B_0>', '<K>...A vista é muito bonita. Fico feliz que todos pudemos ver isso', INT(10), 'juntos.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8120), INT(2), 'AniEvTekosi', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8120), '<#E[5]#M_0#B_0>', '<KR>Nééé?'])
    CallFunction("wait_prompt", [])
    CallFunction("CROSS_FADE", [FLOAT(0.25)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-6.439998626708984), FLOAT(1.307999610900879), FLOAT(12.031997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(16.495994567871094), FLOAT(-43.2659912109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.663999557495117), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvWait', INT(0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-7.602998733520508), FLOAT(0.0), FLOAT(12.28799819946289), FLOAT(89.5889892578125)])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_set_pos", [INT(8120), FLOAT(-6.965000152587891), FLOAT(0.009999997913837433), FLOAT(12.372997283935547), FLOAT(281.4349365234375)])
    CallFunction("chr_look_chr", [INT(8121), INT(8120), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(8121), '<#E_8#M_0#B_0>', '<KR>A Nika nunca foi de aceitar um não como resposta.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8122), INT(8120), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8122), '<#E_0#M_0#B_0>', '<K>Haha... Mas isso faz parte do que a torna tão', INT(10), 'encantadora.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(8122), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(8122), '<#E_0#M_0#B[7]>', '<K>Diga, dá pra ver o seu escritório daqui?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(8122), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B[3]>', '<K>Claro, não vejo por que não. Só tá garoando. Deve', INT(10), 'estar em algum lugar naquela direção...'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22677
    set_current_function("CN_05_00_03_END")
    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_05_00_03_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x226c8
    set_current_function("QSV212_04_00")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(7365), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.621999740600586), UNDEF(0x0), FLOAT(1.24399995803833), UNDEF(0x0), FLOAT(5.724998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.264999389648438), UNDEF(0x0), FLOAT(94.24398803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.298999786376953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(2.1059999465942383), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(6.185998916625977), UNDEF(0x0), FLOAT(123.90399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(11900), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), '<KR>(The source of the inserted subliminal images, the', UNDEF(0x0), INT(10), UNDEF(0x0), "tower's control room, is just beyond this point.)", UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), "<KR>(We ain't got time to ask for permission. Should we", UNDEF(0x0), INT(10), UNDEF(0x0), 'head in?)', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV212_04_00

    CallFunction("EVENT_BEGIN", [INT(7365)])
    CallFunction("camera_lookat", [FLOAT(2.621999740600586), FLOAT(1.24399995803833), FLOAT(5.724998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.264999389648438), FLOAT(94.24398803710938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.298999786376953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(2.1059999465942383), FLOAT(-0.0), FLOAT(6.185998916625977), FLOAT(123.90399169921875)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(-10.0), FLOAT(0.0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(11900)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0>', '<KR>(A fonte das imagens subliminares inseridas, a sala de', INT(10), 'controle da torre, fica logo depois deste ponto.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0>', '<KR>(A gente não tem tempo pra pedir permissão. Vamos', INT(10), 'entrar?)'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSV212_04_00_SELECT_00", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x229e6
    set_current_function("QSV212_04_00_END")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [INT(34620), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(2.2529993057250977), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.81199836730957), UNDEF(0x0), FLOAT(123.90399169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV212_04_00_END

    CallFunction("QSV212_04_00_SELECT_00", [])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_74", equal(LoadResult(0), INT(0)))
    CallFunction("sound_play_se", [INT(40066), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    JUMP('Loc_75')

    Label("Loc_74")

    CallFunction("reset_flag", [INT(34620)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(2.2529993057250977), FLOAT(0.0), FLOAT(5.81199836730957), FLOAT(123.90399169921875)])
    CallFunction("EVENT_END", [])

    Label("Loc_75")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22ae6
    set_current_function("QSV212_04_00_SELECT_00")
    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Head to the Control Room', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off for Now', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Head to the Control Room', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Hold Off for Now', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions QSV212_04_00_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_76", equal(LoadResult(0), INT(-1)))
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Ir para a Sala de Controle', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Deixar para Depois', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_77", LoadResult(0))
    CallFunction("set_global_work", [INT(0), INT(1)])
    JUMP('Loc_78')

    Label("Loc_77")

    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])

    Label("Loc_78")

    POP(4)

    Label("Loc_76")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22c37
    set_current_function("LP_Control_Room")
    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(34619), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(34621), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(32205), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(7365), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>This door leads to the upper control room.', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_Control_Room

    CallFunction("flag", [INT(34619)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(34621)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(32205)])
    JumpWhenFalse("Loc_79", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_NEXT", [INT(7365), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_79")

    CallFunction("LP_BEGIN", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Esta porta leva à sala de controle superior.'])
    CallFunction("wait_prompt", [])
    CallFunction("LP_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x22d42
    set_current_function("LP_To_C1800")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Head to the Trion Mall?', UNDEF(0x0)],
    )

    add_struct(
	id = 164,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Head to the Trion Mall', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Not now', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(19703), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'c1800', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions LP_To_C1800

    CallFunction("LP_BEGIN", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Ir para o Shopping Trion?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(1), INT(1), INT(0), INT(28)])
    CallFunction("menu_additem", [INT(1), 'Ir para o Shopping Trion', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Agora não', INT(1)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_80", isfalse(LoadResult(0)))
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    JUMP('Loc_81')

    Label("Loc_80")

    CallFunction("set_global_work", [INT(0), INT(1)])

    Label("Loc_81")

    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_82", equal(LoadResult(0), INT(0)))
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("set_flag", [INT(19703)])
    Command("Cmd_map_00", ['c1800'])
    JUMP('Loc_82')

    Label("Loc_82")

    CallFunction("LP_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2302b
    set_current_function("Gaya_A_079")
    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(25001), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_079

    CallFunction("sound_play_voice3D", [INT(65534), INT(25001), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x230a0
    set_current_function("Gaya_A_080")
    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(25412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_080

    CallFunction("sound_play_voice3D", [INT(65534), INT(25412), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x23115
    set_current_function("Gaya_A_081")
    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(25022), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-10), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions Gaya_A_081

    CallFunction("sound_play_voice3D", [INT(65534), INT(25022), INT(0), INT(0), INT(0), INT(0), INT(-10), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    CallFunction("sound_wait_voice", [INT(65534), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()