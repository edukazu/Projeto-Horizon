from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1010",
	varin= [['chrNum', UNDEF(0x0)],['chrX', UNDEF(0x0)],['chrY', UNDEF(0x0)],['chrZ', UNDEF(0x0)],['standardX', UNDEF(0x0)],['standardZ', UNDEF(0x0)],['lastMenuSel', UNDEF(0x0)],['lastMotSel', UNDEF(0x0)],['lastBtlMotSel', UNDEF(0x0)],['moveOnFlag', UNDEF(0x0)],['lastDadaChr', UNDEF(0x1)]],
	varout= [],
    )
    add_function(
	name= "DadaPlay0424",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0502",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0523",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlayMotion",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa)],
	output_args = [INT(0), INT(0), '', '', '', '', '', '', '', ''],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "GatyaTestMenu",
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
	name= "MO_Front",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MO_Gatya",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestBattleMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveLoop",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(1.299999713897705)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MovieTest",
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
	name= "SkinCheckMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SpeechMouthTestMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "TK_Front",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_MonsterSelectMenu",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestBlur",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestDof",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMapMask",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMayaSelect",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMonoToneFilter",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestNegaPosi",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestPauseFilter",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestScreenFilter",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestTimeChange",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "camera_lookat_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat_chr2",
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
	name= "camera_rotate2",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "chr_info",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_set_animeclip_frame",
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
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "debug_monster_select_menu",
	input_args  = [UNDEF(0x2)],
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
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "knockDownEndWait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "landWait",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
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
	name= "menu_get_cursor_pos",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "menu_set_cursor_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "party_clear",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "poseTest",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(0), INT(0), INT(1), INT(-1), INT(0), ''],
	b0= 0x0,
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
	name= "screen_blur_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
	name= "screen_blur_set_default",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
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
	name= "screen_map_mask_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_map_mask_set_intensity",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "screen_negaposi_set_intensity",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_pause_filter_off",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_pause_filter_on",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_pause_filter_wait",
	input_args  = [],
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
	name= "sound_play_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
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
	name= "terminate",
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

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x17ea0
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
#original file addr: 0x17eb6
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
#original file addr: 0x17ecc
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
#original file addr: 0x17ee7
    set_current_function("wait_terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_terminate

    Command("Cmd_system_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x17f02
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
#original file addr: 0x17f18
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
#original file addr: 0x17f2e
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
#original file addr: 0x17f58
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
#original file addr: 0x17f73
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
#original file addr: 0x17f8e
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
#original file addr: 0x17fb8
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
#original file addr: 0x17fe2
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
#original file addr: 0x1800c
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
#original file addr: 0x1802c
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
#original file addr: 0x1805b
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
#original file addr: 0x18080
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
#original file addr: 0x1809b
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
#original file addr: 0x180a8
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
#original file addr: 0x180bf
    set_current_function("debug_monster_select_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions debug_monster_select_menu

    Command("Cmd_unknown_4_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x180d5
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
#original file addr: 0x180eb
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
#original file addr: 0x18101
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
#original file addr: 0x18126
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
#original file addr: 0x1813c
    set_current_function("chr_info")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_info

    Command("Cmd_characters_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18153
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
#original file addr: 0x18174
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
#original file addr: 0x18194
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
#original file addr: 0x181b4
    set_current_function("chr_set_talk_event")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_talk_event

    Command("Cmd_characters_6C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x181cf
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
#original file addr: 0x181e5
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
#original file addr: 0x18205
    set_current_function("party_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_clear

    Command("Cmd_party_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1821b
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
#original file addr: 0x1823b
    set_current_function("camera_rotate2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate2

    Command("Cmd_camera_0C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1826a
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
#original file addr: 0x182a3
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x182dc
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
#original file addr: 0x18306
    set_current_function("TALK_END")
    add_struct(
	id = 54,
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
#original file addr: 0x1834f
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
#original file addr: 0x18358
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
#original file addr: 0x1837d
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
#original file addr: 0x1839d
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
#original file addr: 0x183c7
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
#original file addr: 0x183dd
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
#original file addr: 0x183ef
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
#original file addr: 0x18401
    set_current_function("menu_set_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_set_cursor_pos

    Command("Cmd_menu_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1841c
    set_current_function("menu_get_cursor_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(15), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions menu_get_cursor_pos

    Command("Cmd_menu_08", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1842e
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
#original file addr: 0x18453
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
#original file addr: 0x18482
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
#original file addr: 0x184d9
    set_current_function("sound_play_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_bgm

    Command("Cmd_sound_1D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18508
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
#original file addr: 0x18523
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
#original file addr: 0x18548
    set_current_function("screen_blur_set_default")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_default

    Command("Cmd_unknown_8_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18563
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
#original file addr: 0x185a1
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
#original file addr: 0x185fd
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
#original file addr: 0x18659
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
#original file addr: 0x1866f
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
#original file addr: 0x1868f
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
#original file addr: 0x186c8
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
#original file addr: 0x186f2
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
#original file addr: 0x18717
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
#original file addr: 0x18740
    set_current_function("screen_negaposi_set_intensity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_negaposi_set_intensity

    Command("Cmd_unknown_8_0F", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18760
    set_current_function("screen_map_mask_set_intensity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_map_mask_set_intensity

    Command("Cmd_unknown_8_10", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18780
    set_current_function("screen_map_mask_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_map_mask_set_color

    Command("Cmd_unknown_8_11", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x187a0
    set_current_function("screen_pause_filter_on")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_pause_filter_on

    Command("Cmd_unknown_8_12", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x187b6
    set_current_function("screen_pause_filter_off")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_pause_filter_off

    Command("Cmd_unknown_8_13", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x187cc
    set_current_function("screen_pause_filter_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

#Instructions screen_pause_filter_wait

    Command("Cmd_unknown_8_14", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x187d9
    set_current_function("Init")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1010', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(21), INT(-1), INT(0)])
    CallFunction("map_load_mons_table", ['t_mon_a1010'])
    AssignVar("VAR_0", INT(0))
    STORE32(1)
    AssignVar("VAR_0", INT(0))
    STORE32(2)
    AssignVar("VAR_0", INT(0))
    STORE32(3)
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    AssignVar("VAR_0", INT(-20))
    STORE32(4)
    AssignVar("VAR_0", INT(-10))
    STORE32(5)
    AssignVar("VAR_0", INT(0))
    STORE32(6)
    AssignVar("VAR_0", INT(0))
    STORE32(7)
    AssignVar("VAR_0", INT(12))
    STORE32(8)
    AssignVar("VAR_0", INT(1))
    STORE32(9)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1889b
    set_current_function("Reinit")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(5206), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(5206), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.555000305175781), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'chr0000_c15', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'a1010.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'chr5001_c15', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'a1010.TK_MonsterSelectMenu', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'chr0011', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'a1010.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'chr5120_c03', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'a1010.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), 'chr0126', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), 'a1010.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), 'chr0009', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), 'a1010.MO_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'chr5122_c70', UNDEF(0x0), 'butler', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'a1010.MO_Gatya', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'chr5001_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr5001_c74', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr5003_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr5005_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'chr5007_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr5121_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'chr5112_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr5327_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'chr5117_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(-11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'chr5110_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'chr5114_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'chr5119_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(-14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'chr5122_c72', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '東部屋です')
    POP2(1)
    CallFunction("sound_stop_bgm", [FLOAT(0.0), INT(0)])
    CallFunction("sound_play_bgm", [INT(5206), FLOAT(0.25), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("sound_play_battle_bgmset", [INT(5206), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("MovieTest", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(13.555000305175781), INT(180)])
    CallFunction("chr_create", [INT(40024), 'chr0000_c15', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40024), INT(0), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40024), 'a1010.TK_Front'])
    CallFunction("chr_create", [INT(40025), 'chr5001_c15', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40025), INT(2), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40025), 'a1010.TK_MonsterSelectMenu'])
    CallFunction("chr_create", [INT(40026), 'chr0011', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40026), INT(4), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40026), 'a1010.MO_Front'])
    CallFunction("chr_create", [INT(40027), 'chr5120_c03', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40027), INT(6), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40027), 'a1010.MO_Front'])
    CallFunction("chr_create", [INT(40028), 'chr0126', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40028), INT(8), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40028), 'a1010.MO_Front'])
    CallFunction("chr_create", [INT(40029), 'chr0009', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40029), INT(10), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40029), 'a1010.MO_Front'])
    CallFunction("chr_create", [INT(40030), 'chr5122_c70', 'butler', INT(0)])
    CallFunction("chr_set_pos", [INT(40030), INT(15), INT(0), INT(2), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40030), 'a1010.MO_Gatya'])
    CallFunction("chr_create", [INT(40013), 'chr5001_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40013), INT(-3), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40001), 'chr5001_c74', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40001), INT(-4), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40002), 'chr5003_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40002), INT(-5), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40003), 'chr5005_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40003), INT(-6), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40004), 'chr5007_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40004), INT(-7), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40005), 'chr5121_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40005), INT(-8), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40006), 'chr5112_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40006), INT(-9), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40007), 'chr5327_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40007), INT(-10), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40008), 'chr5117_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40008), INT(-11), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40009), 'chr5110_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40009), INT(-12), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40010), 'chr5114_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40010), INT(-13), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40011), 'chr5119_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40011), INT(-14), INT(0), INT(10), INT(0)])
    CallFunction("chr_create", [INT(40012), 'chr5122_c72', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40012), INT(-15), INT(0), INT(10), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190b9
    set_current_function("TK_Front")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Screen Filter-type Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Change environment.', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'in preparation', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'For Dada Sink 04/24/2013', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 02', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 23', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Front

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Teste do tipo Filtro de Tela', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Mudar ambiente.', INT(1)])
    CallFunction("menu_additem", [INT(0), 'em preparação', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Para Sinc. de Dados 24/04/2013', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 02 de Maio', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 23 de Maio', INT(5)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_2", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_3", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_4", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_5", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_6", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_7", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_8", equal(LoadResult(0), INT(5)))
    JUMP('Loc_2')

    Label("Loc_3")

    CallFunction("TestScreenFilter", [])
    JUMP('Loc_2')

    Label("Loc_4")

    CallFunction("TestTimeChange", [])
    JUMP('Loc_2')

    Label("Loc_5")

    CallFunction("TestMayaSelect", [])
    JUMP('Loc_2')

    Label("Loc_6")

    CallFunction("DadaPlay0424", [])
    JUMP('Loc_2')

    Label("Loc_7")

    CallFunction("DadaPlay0502", [])
    JUMP('Loc_2')

    Label("Loc_8")

    CallFunction("DadaPlay0523", [])
    JUMP('Loc_2')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x19334
    set_current_function("MovieTest")
#Instructions MovieTest

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1933d
    set_current_function("TestScreenFilter")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Blur Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Depth of Field Test', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Monotone Filter Test', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Negative/Positive Invert Test', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Map Mask Test', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Pose Filter Test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Blur Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Depth of Field Test', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Monotone Filter Test', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Negative/Positive Invert Test', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Map Mask Test', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Pose Filter Test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TestScreenFilter


    Label("Loc_19")

    JumpWhenFalse("Loc_9", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Teste de Desfoque', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Teste de Profundidade de Campo', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de Filtro Monotônico', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Teste de Inversão Negativo/Positivo', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Teste de Máscara de Mapa', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Teste de Filtro de Pose', INT(5)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_10", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_11", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_12", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_13", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_14", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_15", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_16", equal(LoadResult(0), INT(5)))
    JUMP('Loc_17')

    Label("Loc_11")

    CallFunction("TestBlur", [])
    JUMP('Loc_17')

    Label("Loc_12")

    CallFunction("TestDof", [])
    JUMP('Loc_17')

    Label("Loc_13")

    CallFunction("TestMonoToneFilter", [])
    JUMP('Loc_17')

    Label("Loc_14")

    CallFunction("TestNegaPosi", [])
    JUMP('Loc_17')

    Label("Loc_15")

    CallFunction("TestMapMask", [])
    JUMP('Loc_17')

    Label("Loc_16")

    CallFunction("TestPauseFilter", [])
    JUMP('Loc_17')

    Label("Loc_17")

    JUMP('Loc_18')

    Label("Loc_10")

    POP(4)
    JUMP('Loc_9')

    Label("Loc_18")

    POP(4)
    JUMP('Loc_19')

    Label("Loc_9")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x195aa
    set_current_function("TestBlur")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Camera Blur', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Screen coordinates)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Field Coordinates)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Attach to character)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Camera Blur', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Screen coordinates)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(960), UNDEF(0x0), INT(540), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Field Coordinates)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Lightray Blur (Attach to character)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TestBlur

    Command("Cmd_text_06", [INT(65534), 'Desfoque de Câmera'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_blur_set_camera", [INT(600), FLOAT(1.0), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_rotate2", [INT(0), INT(180), INT(0), FLOAT(1.0), INT(1), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_rotate2", [INT(0), INT(180), INT(0), FLOAT(1.0), INT(2), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("reset_flag", [INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Raio de Luz (Coords da Tela)'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_blur_set_radial", [INT(960), INT(540), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Raio de Luz (Coords de Campo)'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_blur_set_radial", [INT(0), INT(1), INT(0), INT(1), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Raio de Luz (Anexar ao char)'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_blur_attach_chr", [INT(65534), 'Head', INT(0), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(0.5), FLOAT(0.19999998807907104), INT(0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("screen_blur_set_default", [FLOAT(0.0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x198d7
    set_current_function("TestDof")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field On', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of field range ', UNDEF(0x0), INT(10), UNDEF(0x0), 'inner 5.0 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'outer 10.0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of field range ', UNDEF(0x0), INT(10), UNDEF(0x0), 'inner 0.0 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'outer 2.0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 1', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 5', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 30', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Fix Depth of Field Center to Player Head', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Fix Depth of Field Center to (0.0f, 0.0f, 0.0f)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Off', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field On', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of field range ', UNDEF(0x0), INT(10), UNDEF(0x0), 'inner 5.0 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'outer 10.0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of field range ', UNDEF(0x0), INT(10), UNDEF(0x0), 'inner 0.0 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'outer 2.0', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 1', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 5', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Blur Level 30', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Fix Depth of Field Center to Player Head', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), 'Head', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Fix Depth of Field Center to (0.0f, 0.0f, 0.0f)', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), 'Depth of Field Off', UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

#Instructions TestDof

    Command("Cmd_text_06", [INT(65534), 'Profundidade de Campo Ligada'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_enable", [INT(1)])
    Command("Cmd_text_06", [INT(65534), 'Alcance da prof. de campo ', INT(10), 'interno 5.0 ', INT(10), 'externo 10.0'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_range", [FLOAT(5.0), FLOAT(10.0), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Alcance da prof. de campo ', INT(10), 'interno 0.0 ', INT(10), 'externo 2.0'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_range", [FLOAT(0.0), FLOAT(2.0), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Prof. de Campo Nível 1'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Prof. de Campo Nível 5'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Desfoque de Prof. de Campo Nível 30'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_blur_level", [INT(30), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Fixar Centro da Prof. de Campo na Cabeça do Player'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_chr", [INT(65533), 'Head', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Fixar Centro da Prof. de Campo em (0.0f, 0.0f, 0.0f)'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(65534), 'Profundidade de Campo Desligada'])
    CallFunction("wait_prompt", [])
    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19b80
    set_current_function("TestMonoToneFilter")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'None', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Black and White', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sepia', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'None', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Black and White', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sepia', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

#Instructions TestMonoToneFilter


    Label("Loc_27")

    JumpWhenFalse("Loc_20", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Nenhum', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Preto e Branco', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Sépia', INT(2)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_21", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_22", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_23", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_24", equal(LoadResult(0), INT(2)))
    JUMP('Loc_25')

    Label("Loc_22")

    CallFunction("screen_monotone_set_preset", [INT(0), FLOAT(0.0), INT(0)])
    JUMP('Loc_25')

    Label("Loc_23")

    CallFunction("screen_monotone_set_preset", [INT(1), FLOAT(0.0), INT(0)])
    JUMP('Loc_25')

    Label("Loc_24")

    CallFunction("screen_monotone_set_preset", [INT(2), FLOAT(0.0), INT(0)])
    JUMP('Loc_25')

    Label("Loc_25")

    JUMP('Loc_26')

    Label("Loc_21")

    POP(4)
    JUMP('Loc_20')

    Label("Loc_26")

    POP(4)
    JUMP('Loc_27')

    Label("Loc_20")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19d5a
    set_current_function("TestNegaPosi")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Negative/Positive Invert', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Negative/Positive Invert', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions TestNegaPosi


    Label("Loc_34")

    JumpWhenFalse("Loc_28", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Resetar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Inversão Negativo/Positivo', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_29", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_30", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_31", equal(LoadResult(0), INT(1)))
    JUMP('Loc_32')

    Label("Loc_30")

    CallFunction("screen_negaposi_set_intensity", [FLOAT(0.0), FLOAT(0.5), INT(0)])
    JUMP('Loc_32')

    Label("Loc_31")

    CallFunction("screen_negaposi_set_intensity", [FLOAT(1.0), FLOAT(0.5), INT(0)])
    JUMP('Loc_32')

    Label("Loc_32")

    JUMP('Loc_33')

    Label("Loc_29")

    POP(4)
    JUMP('Loc_28')

    Label("Loc_33")

    POP(4)
    JUMP('Loc_34')

    Label("Loc_28")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19edf
    set_current_function("TestMapMask")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whiten Map', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Blacken Map', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Redden Map', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whiten Map', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Blacken Map', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Redden Map', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions TestMapMask


    Label("Loc_43")

    JumpWhenFalse("Loc_35", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Resetar', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Branquear Mapa', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Escurecer Mapa', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Avermelhar Mapa', INT(3)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_36", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_37", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_38", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_39", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_40", equal(LoadResult(0), INT(3)))
    JUMP('Loc_41')

    Label("Loc_37")

    CallFunction("screen_map_mask_set_intensity", [FLOAT(0.0), FLOAT(0.5), INT(0)])
    JUMP('Loc_41')

    Label("Loc_38")

    CallFunction("screen_map_mask_set_intensity", [FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("screen_map_mask_set_color", [FLOAT(1.0), FLOAT(1.0), FLOAT(1.0)])
    JUMP('Loc_41')

    Label("Loc_39")

    CallFunction("screen_map_mask_set_intensity", [FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("screen_map_mask_set_color", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    JUMP('Loc_41')

    Label("Loc_40")

    CallFunction("screen_map_mask_set_intensity", [FLOAT(1.0), FLOAT(0.5), INT(0)])
    CallFunction("screen_map_mask_set_color", [FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    JUMP('Loc_41')

    Label("Loc_41")

    JUMP('Loc_42')

    Label("Loc_36")

    POP(4)
    JUMP('Loc_35')

    Label("Loc_42")

    POP(4)
    JUMP('Loc_43')

    Label("Loc_35")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a171
    set_current_function("TestPauseFilter")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ON', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'OFF', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ON', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'OFF', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TestPauseFilter


    Label("Loc_50")

    JumpWhenFalse("Loc_44", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'LIGADO', INT(0)])
    CallFunction("menu_additem", [INT(0), 'DESLIGADO', INT(1)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_45", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_46", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_47", equal(LoadResult(0), INT(1)))
    JUMP('Loc_48')

    Label("Loc_46")

    CallFunction("screen_pause_filter_on", [FLOAT(0.5)])
    CallFunction("screen_pause_filter_wait", [])
    JUMP('Loc_48')

    Label("Loc_47")

    CallFunction("screen_pause_filter_off", [FLOAT(0.5)])
    CallFunction("screen_pause_filter_wait", [])
    JUMP('Loc_48')

    Label("Loc_48")

    JUMP('Loc_49')

    Label("Loc_45")

    POP(4)
    JUMP('Loc_44')

    Label("Loc_49")

    POP(4)
    JUMP('Loc_50')

    Label("Loc_44")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a2fc
    set_current_function("TK_MonsterSelectMenu")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = ['MonsterArea', UNDEF(0x0)],
    )

#Instructions TK_MonsterSelectMenu

    CallFunction("debug_monster_select_menu", ['MonsterArea'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a31a
    set_current_function("TestTimeChange")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Normal', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'before dusk', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Evening', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Night', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Morning', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Normal', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'before dusk', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Evening', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Night', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Morning', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

#Instructions TestTimeChange


    Label("Loc_60")

    JumpWhenFalse("Loc_51", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Normal', INT(0)])
    CallFunction("menu_additem", [INT(0), 'antes do crepúsculo', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Entardecer', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Noite', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Manhã', INT(4)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_52", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_53", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_54", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_55", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_56", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_57", equal(LoadResult(0), INT(4)))
    JUMP('Loc_58')

    Label("Loc_53")

    CallFunction("map_change_env", [INT(0)])
    JUMP('Loc_58')

    Label("Loc_54")

    CallFunction("map_change_env", [INT(1)])
    JUMP('Loc_58')

    Label("Loc_55")

    CallFunction("map_change_env", [INT(2)])
    JUMP('Loc_58')

    Label("Loc_56")

    CallFunction("map_change_env", [INT(3)])
    JUMP('Loc_58')

    Label("Loc_57")

    CallFunction("map_change_env", [INT(4)])
    JUMP('Loc_58')

    Label("Loc_58")

    JUMP('Loc_59')

    Label("Loc_52")

    POP(4)
    JUMP('Loc_51')

    Label("Loc_59")

    POP(4)
    JUMP('Loc_60')

    Label("Loc_51")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a562
    set_current_function("TestMayaSelect")
    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0)],
    )

#Instructions TestMayaSelect

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_change_skin", [INT(11), 'chr5110_c10', INT(0)])
    AssignVar("VAR_2", INT(1))
    POP2(1)
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1a5a2
    set_current_function("poseTest")
    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number01', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number02', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number03', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number04', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number05', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number06', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number07', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number08', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number09', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number10', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number11', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number12', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number13', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number14', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number15', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number16', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions poseTest

    AssignVar("VAR_10", UNDEF(0x0))
    AssignVar("VAR_11", INT(0))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")

    Label("Loc_84")

    JumpWhenFalse("Loc_61", lowerthan(LoadVar("VAR_10"), LoadVar("PARAM_6")))
    AssignVar("VAR_11", UNDEF(0x0))
    AssignVar("VAR_12", add(LoadVar("PARAM_9"), LoadVar("VAR_10")))
    SetVarToAnotherVarValue("VAR_11", input="VAR_12")
    JumpWhenFalse("Loc_62", equal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [LoadVar("VAR_11"), LoadVar("PARAM_8"), '', INT(0)])
    JUMP('Loc_63')

    Label("Loc_62")

    CallFunction("chr_create", [LoadVar("VAR_11"), '', LoadVar("PARAM_0"), INT(0)])

    Label("Loc_63")

    CallFunction("chr_reset_flag", [LoadVar("VAR_11"), INT(256)])
    AssignVar("VAR_12", UNDEF(0x0))
    AssignVar("VAR_13", INT(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    JumpWhenFalse("Loc_64", equal(LoadVar("VAR_10"), subtract(LoadVar("PARAM_2"), INT(1))))
    AssignVar("VAR_13", INT(1))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")

    Label("Loc_64")

    CallFunction("chr_set_pos", [LoadVar("VAR_11"), add(add(INT(-10), multiply(LoadVar("VAR_10"), INT(4))), LoadVar("PARAM_5")), INT(0), add(add(INT(-4), LoadVar("VAR_12")), LoadVar("PARAM_4")), INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_11"), LoadVar("PARAM_7"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("VAR_11"), add(LoadVar("VAR_10"), LoadVar("PARAM_1")), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_11"), INT(0), INT(0)])
    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_10"), INT(0)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number01', INT(0)])

    Label("Loc_65")

    JumpWhenFalse("Loc_66", equal(LoadVar("VAR_10"), INT(1)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number02', INT(0)])

    Label("Loc_66")

    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_10"), INT(2)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number03', INT(0)])

    Label("Loc_67")

    JumpWhenFalse("Loc_68", equal(LoadVar("VAR_10"), INT(3)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number04', INT(0)])

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_10"), INT(4)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number05', INT(0)])

    Label("Loc_69")

    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_10"), INT(5)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number06', INT(0)])

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_10"), INT(6)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number07', INT(0)])

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_10"), INT(7)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number08', INT(0)])

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("VAR_10"), INT(8)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number09', INT(0)])

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("VAR_10"), INT(9)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number10', INT(0)])

    Label("Loc_74")

    JumpWhenFalse("Loc_75", equal(LoadVar("VAR_10"), INT(10)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number11', INT(0)])

    Label("Loc_75")

    JumpWhenFalse("Loc_76", equal(LoadVar("VAR_10"), INT(11)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number12', INT(0)])

    Label("Loc_76")

    JumpWhenFalse("Loc_77", equal(LoadVar("VAR_10"), INT(12)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number13', INT(0)])

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_10"), INT(13)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number14', INT(0)])

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("VAR_10"), INT(14)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number15', INT(0)])

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("VAR_10"), INT(15)))
    CallFunction("effect_load", [LoadVar("VAR_11"), INT(5030), 'system/number16', INT(0)])

    Label("Loc_80")

    JumpWhenFalse("Loc_81", lowerthan(LoadVar("VAR_10"), INT(16)))
    CallFunction("effect_play", [LoadVar("VAR_11"), INT(5030), INT(16), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("VAR_11"), INT(16), LoadVar("VAR_11"), INT(0), FLOAT(2.299999237060547), INT(0), INT(0), INT(0), INT(0), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), '', INT(3)])

    Label("Loc_81")

    JumpWhenFalse("Loc_82", equal(LoadVar("PARAM_3"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_11"), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    JUMP('Loc_83')

    Label("Loc_82")

    JumpWhenFalse("Loc_83", equal(LoadVar("PARAM_3"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_11"), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_83")

    AssignVar("VAR_13", add(LoadVar("VAR_10"), INT(1)))
    SetVarToAnotherVarValue("VAR_10", input="VAR_13")
    POP(8)
    JUMP('Loc_84')

    Label("Loc_61")

    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1abd9
    set_current_function("MO_Front")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Lip Synchronization Test', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (no weapon)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (with weapon)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attach local axis for testing', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Skin Check Motion', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Movement OFF in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Move ON in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachAxis', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions MO_Front

    CallFunction("TALK_BEGIN", [or1(INT(512), INT(1024)), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_99")

    JumpWhenFalse("Loc_85", INT(1))
    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste de Sincronia Labial', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (sem arma)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (com arma)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Anexar eixo local para teste', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Movimento de Checagem de Pele', INT(4)])
    JumpWhenFalse("Loc_87", Load32(9))
    CallFunction("menu_additem", [INT(0), 'Movimento DESLIGADO no teste de movimento', INT(5)])
    JUMP('Loc_88')

    Label("Loc_87")

    CallFunction("menu_additem", [INT(0), 'Movimento LIGADO no teste de movimento', INT(5)])

    Label("Loc_88")

    CallFunction("menu_set_cursor_pos", [INT(0), Load32(6)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_89", LoadResult(0))
    JUMP('Loc_85')

    Label("Loc_89")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_2"))
    STORE32(6)

    Label("Loc_86")

    JumpWhenFalse("Loc_90", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("MotionTestMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_90")

    JumpWhenFalse("Loc_91", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("MotionTestBattleMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_91")

    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_94")

    JumpWhenFalse("Loc_93", lowerthan(LoadVar("VAR_3"), Load32(0)))
    Command("SetAnimation", [add(INT(40000), LoadVar("VAR_3")), INT(2), 'AniAttachAxis', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_94')

    Label("Loc_93")

    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_4")
    AssignVar("VAR_4", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    POP(4)

    Label("Loc_92")

    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("SkinCheckMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_95")

    JumpWhenFalse("Loc_96", equal(LoadVar("VAR_0"), INT(5)))
    AssignVar("VAR_3", subtract(INT(1), Load32(9)))
    STORE32(9)
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_96")

    JumpWhenFalse("Loc_97", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("SpeechMouthTestMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_97")

    JumpWhenFalse("Loc_98", equal(LoadVar("VAR_1"), INT(1)))
    JUMP('Loc_85')

    Label("Loc_98")

    JUMP('Loc_99')

    Label("Loc_85")

    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("terminate", [INT(65534), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1b000
    set_current_function("MotionTestMenu")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

#Instructions MotionTestMenu

    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Standby 1', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Standby 2', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Andar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Rodar', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Disparar', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Parar', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Dano (desarmado)', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Sentando numa cadeira', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Queda', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 35 graus', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 35 graus', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 140 graus', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 140 graus', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(7)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_close", [INT(0)])
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_100", or2(or2(or2(nonequal(LoadVar("VAR_3"), INT(5)), nonequal(LoadVar("VAR_3"), INT(6))), nonequal(LoadVar("VAR_3"), INT(7))), or3(or3(equal(Load32(7), INT(2)), equal(Load32(7), INT(3))), equal(Load32(7), INT(4)))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0)])
    CallFunction("chr_update", [INT(65534)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_100")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(7)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_101", or3(LoadResult(0), equal(LoadVar("VAR_3"), INT(100))))
    AssignVar("VAR_6", INT(0))
    STORE32(6)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    POP(24)
    Return()

    Label("Loc_101")

    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_3"), INT(0)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2End', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_102")

    JumpWhenFalse("Loc_103", equal(LoadVar("VAR_3"), INT(1)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_103")

    JumpWhenFalse("Loc_104", equal(LoadVar("VAR_3"), INT(2)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWalk', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_104")

    JumpWhenFalse("Loc_105", equal(LoadVar("VAR_3"), INT(3)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvRun', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_105")

    JumpWhenFalse("Loc_106", equal(LoadVar("VAR_3"), INT(4)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvDash', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', INT(12)])

    Label("Loc_106")

    JumpWhenFalse("Loc_107", equal(LoadVar("VAR_3"), INT(5)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_107")

    JumpWhenFalse("Loc_108", equal(LoadVar("VAR_3"), INT(6)))
    CallFunction("chr_turn_to", [INT(65534), INT(-90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_108")

    JumpWhenFalse("Loc_109", equal(LoadVar("VAR_3"), INT(7)))
    CallFunction("chr_turn_to", [INT(65534), INT(90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_109")

    JumpWhenFalse("Loc_110", equal(LoadVar("VAR_3"), INT(8)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_110")

    JumpWhenFalse("Loc_111", equal(LoadVar("VAR_3"), INT(9)))
    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_387"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_387")

    Command("SetAnimation", [INT(65534), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    JUMP('Loc_112')

    Label("Loc_111")

    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_112"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_112")

    JumpWhenFalse("Loc_113", equal(LoadVar("VAR_3"), INT(10)))
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(5))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_6"), LoadVar("VAR_8"), LoadVar("VAR_7"), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniFall', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(2), 'landWait', INT(65534), LoadVar("VAR_8")])
    CallFunction("wait_terminate", [INT(65534), INT(2)])
    POP(12)

    Label("Loc_113")

    JumpWhenFalse("Loc_114", equal(LoadVar("VAR_3"), INT(11)))
    CallFunction("chr_turn_to", [INT(65534), INT(-35), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_114")

    JumpWhenFalse("Loc_115", equal(LoadVar("VAR_3"), INT(12)))
    CallFunction("chr_turn_to", [INT(65534), INT(35), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_115")

    JumpWhenFalse("Loc_116", equal(LoadVar("VAR_3"), INT(13)))
    CallFunction("chr_turn_to", [INT(65534), INT(-140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_116")

    JumpWhenFalse("Loc_117", equal(LoadVar("VAR_3"), INT(14)))
    CallFunction("chr_turn_to", [INT(65534), INT(140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_117")

    AssignVar("VAR_6", INT(0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x1baa4
    set_current_function("MoveLoop")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions MoveLoop

    JumpWhenFalse("Loc_118", equal(Load32(9), INT(0)))
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_118")

    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_flag", [INT(65534), INT(4)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", multiply(LoadVar("PARAM_0"), FLOAT(7.5)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_120")

    JumpWhenFalse("Loc_119", INT(1))
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), INT(0), INT(0), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(65534), LoadVar("VAR_1"), LoadVar("PARAM_0"), INT(0), INT(128)])
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), LoadVar("VAR_1"), divide(LoadVar("VAR_1"), LoadVar("PARAM_0")), INT(0), INT(-1)])
    CallFunction("wait", [divide(LoadVar("VAR_1"), LoadVar("PARAM_0"))])
    CallFunction("chr_move_forward", [INT(65534), negative(LoadVar("VAR_1")), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(1), INT(1)])
    JUMP('Loc_120')

    Label("Loc_119")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bc37
    set_current_function("landWait")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniLand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions landWait


    Label("Loc_122")

    JumpWhenFalse("Loc_121", greaterthan(LoadVar("PARAM_0"), INT(1)))
    CallFunction("chr_info", [LoadVar("PARAM_1"), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("PARAM_0", input="VAR_2")
    CallFunction("wait_f", [INT(1)])
    JUMP('Loc_122')

    Label("Loc_121")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniLand', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bcb7
    set_current_function("MotionTestBattleMenu")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Up_Point', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(46), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(47), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 4', UNDEF(0x0), INT(48), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 5', UNDEF(0x0), INT(49), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 6', UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 7', UNDEF(0x0), INT(51), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 8', UNDEF(0x0), INT(52), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Previous step', UNDEF(0x0), INT(53), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back step', UNDEF(0x0), INT(54), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Left step', UNDEF(0x0), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right step', UNDEF(0x0), INT(56), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack5', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack7', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack8', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlFieldDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlRightStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlLeftStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Up_Point', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(46), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(47), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 4', UNDEF(0x0), INT(48), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 5', UNDEF(0x0), INT(49), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 6', UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 7', UNDEF(0x0), INT(51), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 8', UNDEF(0x0), INT(52), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Previous step', UNDEF(0x0), INT(53), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back step', UNDEF(0x0), INT(54), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Left step', UNDEF(0x0), INT(55), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right step', UNDEF(0x0), INT(56), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack5', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack7', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFieldAttack8', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlFieldDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlRightStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlLeftStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MotionTestBattleMenu

    CallFunction("camera_lookat_chr2", [INT(65534), 'Up_Point', FLOAT(-1.0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Sacar arma', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Standby de combate', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Guardar arma', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Guardar arma (rápido)', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Ação enquanto espera batalha', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Carregando arma', INT(17)])
    CallFunction("menu_additem", [INT(0), 'Recuar com arma', INT(18)])
    CallFunction("menu_additem", [INT(0), 'Andar pra esquerda com arma', INT(19)])
    CallFunction("menu_additem", [INT(0), 'Andar pra direita com arma', INT(20)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 1', INT(21)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 2', INT(22)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 3', INT(23)])
    CallFunction("menu_additem", [INT(0), 'Carga de ataque de campo', INT(24)])
    CallFunction("menu_additem", [INT(0), 'Pulo de ataque de campo', INT(25)])
    CallFunction("menu_additem", [INT(0), 'Passo pra trás', INT(26)])
    CallFunction("menu_additem", [INT(0), 'Passo pra frente', INT(27)])
    CallFunction("menu_additem", [INT(0), 'Dano', INT(28)])
    CallFunction("menu_additem", [INT(0), 'Incapacidade de lutar', INT(29)])
    CallFunction("menu_additem", [INT(0), 'Morrendo', INT(30)])
    CallFunction("menu_additem", [INT(0), 'Morrendo dano médio', INT(31)])
    CallFunction("menu_additem", [INT(0), 'Sendo arremessado', INT(32)])
    CallFunction("menu_additem", [INT(0), 'Esquiva com rolamento pra frente', INT(33)])
    CallFunction("menu_additem", [INT(0), 'Esquiva com mortal pra trás', INT(34)])
    CallFunction("menu_additem", [INT(0), 'Conjurando', INT(35)])
    CallFunction("menu_additem", [INT(0), 'Dano durante conjuração', INT(36)])
    CallFunction("menu_additem", [INT(0), 'Ativação de Arts', INT(37)])
    CallFunction("menu_additem", [INT(0), 'Usar item', INT(38)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita com arma', INT(39)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda com arma', INT(40)])
    CallFunction("menu_additem", [INT(0), 'Correr com arma', INT(41)])
    CallFunction("menu_additem", [INT(0), 'Disparada com arma', INT(42)])
    CallFunction("menu_additem", [INT(0), 'Parar de correr com arma', INT(43)])
    CallFunction("menu_additem", [INT(0), 'Ataque com arma', INT(44)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 1', INT(45)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 2', INT(46)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 3', INT(47)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 4', INT(48)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 5', INT(49)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 6', INT(50)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 7', INT(51)])
    CallFunction("menu_additem", [INT(0), 'Ataque de campo 8', INT(52)])
    CallFunction("menu_additem", [INT(0), 'Passo anterior', INT(53)])
    CallFunction("menu_additem", [INT(0), 'Passo para trás', INT(54)])
    CallFunction("menu_additem", [INT(0), 'Passo para esquerda', INT(55)])
    CallFunction("menu_additem", [INT(0), 'Passo para direita', INT(56)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(8)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_123", or2(or2(nonequal(LoadVar("VAR_3"), INT(39)), nonequal(LoadVar("VAR_3"), INT(40))), nonequal(LoadVar("VAR_3"), INT(43))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_123")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(8)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_124", or3(LoadResult(0), equal(LoadVar("VAR_3"), INT(100))))
    CallFunction("menu_close", [INT(0)])
    AssignVar("VAR_6", INT(0))
    STORE32(6)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    POP(24)
    Return()

    Label("Loc_124")

    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_125", equal(LoadVar("VAR_3"), INT(12)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_125")

    JumpWhenFalse("Loc_126", equal(LoadVar("VAR_3"), INT(13)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_126")

    JumpWhenFalse("Loc_127", equal(LoadVar("VAR_3"), INT(14)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_127")

    JumpWhenFalse("Loc_128", equal(LoadVar("VAR_3"), INT(15)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDisarmShort', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_128")

    JumpWhenFalse("Loc_129", equal(LoadVar("VAR_3"), INT(16)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWaitAction', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_129")

    JumpWhenFalse("Loc_130", equal(LoadVar("VAR_3"), INT(17)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalk', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_130")

    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_3"), INT(18)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkBack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_131")

    JumpWhenFalse("Loc_132", equal(LoadVar("VAR_3"), INT(19)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkLeft', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_132")

    JumpWhenFalse("Loc_133", equal(LoadVar("VAR_3"), INT(20)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlWalkRight', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_133")

    JumpWhenFalse("Loc_134", equal(LoadVar("VAR_3"), INT(21)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack1', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_134")

    JumpWhenFalse("Loc_135", equal(LoadVar("VAR_3"), INT(22)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_135")

    JumpWhenFalse("Loc_136", equal(LoadVar("VAR_3"), INT(23)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattack3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_136")

    JumpWhenFalse("Loc_137", equal(LoadVar("VAR_3"), INT(24)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvFattackCharge', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_137")

    JumpWhenFalse("Loc_138", equal(LoadVar("VAR_3"), INT(25)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvJumpAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_138")

    JumpWhenFalse("Loc_139", equal(LoadVar("VAR_3"), INT(26)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlBackStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_139")

    JumpWhenFalse("Loc_140", equal(LoadVar("VAR_3"), INT(27)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlFrontStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_140")

    JumpWhenFalse("Loc_141", equal(LoadVar("VAR_3"), INT(28)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_141")

    JumpWhenFalse("Loc_142", equal(LoadVar("VAR_3"), INT(29)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDead', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_142")

    JumpWhenFalse("Loc_143", equal(LoadVar("VAR_3"), INT(30)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_143")

    JumpWhenFalse("Loc_144", equal(LoadVar("VAR_3"), INT(31)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDamageWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_144")

    JumpWhenFalse("Loc_145", equal(LoadVar("VAR_3"), INT(32)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlKnockDown', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(2), 'knockDownEndWait', INT(65534)])

    Label("Loc_145")

    JumpWhenFalse("Loc_146", equal(LoadVar("VAR_3"), INT(33)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_146")

    JumpWhenFalse("Loc_147", equal(LoadVar("VAR_3"), INT(34)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlBackRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_147")

    JumpWhenFalse("Loc_148", equal(LoadVar("VAR_3"), INT(35)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_148")

    JumpWhenFalse("Loc_149", equal(LoadVar("VAR_3"), INT(36)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlDamageAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_149")

    JumpWhenFalse("Loc_150", equal(LoadVar("VAR_3"), INT(37)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlArts', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_150")

    JumpWhenFalse("Loc_151", equal(LoadVar("VAR_3"), INT(38)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlItem', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_151")

    JumpWhenFalse("Loc_152", equal(LoadVar("VAR_3"), INT(39)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlTurnR', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [INT(65534), INT(-90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_152")

    JumpWhenFalse("Loc_153", equal(LoadVar("VAR_3"), INT(40)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlTurnL', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [INT(65534), INT(90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_153")

    JumpWhenFalse("Loc_154", equal(LoadVar("VAR_3"), INT(41)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlRun', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_154")

    JumpWhenFalse("Loc_155", equal(LoadVar("VAR_3"), INT(42)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlDash', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(12.0)])

    Label("Loc_155")

    JumpWhenFalse("Loc_156", equal(LoadVar("VAR_3"), INT(43)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_156")

    JumpWhenFalse("Loc_157", equal(LoadVar("VAR_3"), INT(44)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvBtlAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_157")

    JumpWhenFalse("Loc_158", equal(LoadVar("VAR_3"), INT(45)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_158")

    JumpWhenFalse("Loc_159", equal(LoadVar("VAR_3"), INT(46)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_159")

    JumpWhenFalse("Loc_160", equal(LoadVar("VAR_3"), INT(47)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_160")

    JumpWhenFalse("Loc_161", equal(LoadVar("VAR_3"), INT(48)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_161")

    JumpWhenFalse("Loc_162", equal(LoadVar("VAR_3"), INT(49)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack5', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_162")

    JumpWhenFalse("Loc_163", equal(LoadVar("VAR_3"), INT(50)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack6', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_163")

    JumpWhenFalse("Loc_164", equal(LoadVar("VAR_3"), INT(51)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack7', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_164")

    JumpWhenFalse("Loc_165", equal(LoadVar("VAR_3"), INT(52)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniFieldAttack8', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_165")

    JumpWhenFalse("Loc_166", equal(LoadVar("VAR_3"), INT(53)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlFrontStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_166")

    JumpWhenFalse("Loc_167", equal(LoadVar("VAR_3"), INT(54)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlFieldDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_167")

    JumpWhenFalse("Loc_168", equal(LoadVar("VAR_3"), INT(55)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlRightStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_168")

    JumpWhenFalse("Loc_169", equal(LoadVar("VAR_3"), INT(56)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniBtlLeftStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_169")

    AssignVar("VAR_6", INT(0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x1d119
    set_current_function("knockDownEndWait")
    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions knockDownEndWait

    CallFunction("wait_f", [INT(100)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniEvBtlKnockDownEnd', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d162
    set_current_function("SkinCheckMenu")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions SkinCheckMenu

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Confirmação de Corpo Inteiro', INT(1)])
    CallFunction("menu_additem", [INT(0), 'CW', INT(2)])
    CallFunction("menu_additem", [INT(0), 'rotação do ombro esquerdo', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(800), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_170", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(6)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_170")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_171", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck2'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_171")

    JumpWhenFalse("Loc_172", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck3'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_172")

    JumpWhenFalse("Loc_173", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65534), 'AniWeightCheck4'])
    Command("SetAnimation", [INT(65534), INT(2), 'AniWeightCheck4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_173")

    AssignVar("VAR_2", INT(0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1d403
    set_current_function("SpeechMouthTestMenu")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions SpeechMouthTestMenu

    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Head_Point', FLOAT(0.0), FLOAT(-0.04999999701976776), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [INT(0), FLOAT(180.0), FLOAT(-0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6710000038146973), FLOAT(0.5), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'expressão padrão', INT(1)])
    CallFunction("menu_additem", [INT(0), 'espada real (oposto de arma de treino sem fio ou de madeira) (prática)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'risada', INT(3)])
    CallFunction("menu_additem", [INT(0), 'grito', INT(4)])
    CallFunction("menu_additem", [INT(0), 'surpresa', INT(5)])
    CallFunction("menu_additem", [INT(0), 'sorriso', INT(6)])
    CallFunction("menu_additem", [INT(0), 'sorriso irônico', INT(7)])
    CallFunction("menu_additem", [INT(0), 'angústia', INT(8)])
    CallFunction("menu_additem", [INT(0), 'suspiro', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(100), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_174", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(6)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_174")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", 'jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu-jyu')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", 'where you eat where you sleep where you live bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush, bush')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", "Schuringan's Gourindai, Gourindai's Pompocopy of Gourindai.")
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", "Pompoconer's Chokusuke of Chokusuke Life")
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_175", LoadResult(0))
    AssignVar("VAR_5", 'Ceccheccoli Cecchecorissa Lisa Samangan')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'Sansa manganese Houman chech')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_1"))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_2"))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_175")

    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_176", LoadResult(0))
    AssignVar("VAR_5", 'Patchon Bo Mooi Noi Noi Chakareta Patong Pangkoraketong')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'nora lattu ture ley loton pola pola peton puro lattu tan tan')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'Phap lak Moi Noi Noi Chakareta Patton Pangkoraket Thong')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", 'Auracco porchettino popolattanso.')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_176")

    JumpWhenFalse("Loc_177", equal(LoadVar("VAR_0"), INT(1)))
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_177")

    JumpWhenFalse("Loc_178", equal(LoadVar("VAR_0"), INT(2)))
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_178")

    JumpWhenFalse("Loc_179", equal(LoadVar("VAR_0"), INT(3)))
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_179")

    JumpWhenFalse("Loc_180", equal(LoadVar("VAR_0"), INT(4)))
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_180")

    JumpWhenFalse("Loc_181", equal(LoadVar("VAR_0"), INT(5)))
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_181")

    JumpWhenFalse("Loc_182", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_182")

    JumpWhenFalse("Loc_183", equal(LoadVar("VAR_0"), INT(7)))
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_183")

    JumpWhenFalse("Loc_184", equal(LoadVar("VAR_0"), INT(8)))
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_184")

    JumpWhenFalse("Loc_185", equal(LoadVar("VAR_0"), INT(9)))
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_185")

    CallFunction("reset_flag", [INT(3)])
    AssignVar("VAR_5", INT(0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x1dd65
    set_current_function("DadaPlayMotion")
    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions DadaPlayMotion

    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), or1(INT(2), INT(4))])
    AssignVar("VAR_12", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_13", LoadResult(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    AssignVar("VAR_13", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_14", LoadResult(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    AssignVar("VAR_14", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_15", LoadResult(0))
    SetVarToAnotherVarValue("VAR_14", input="VAR_15")
    AssignVar("VAR_15", UNDEF(0x0))
    AssignVar("VAR_16", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_15", input="VAR_16")
    JumpWhenFalse("Loc_186", nonequal(Load32(10), LoadVar("PARAM_11")))
    JumpWhenFalse("Loc_187", nonequal(Load32(10), ''))
    CallFunction("chr_release", [LoadVar("VAR_15")])

    Label("Loc_187")

    CallFunction("chr_create", [LoadVar("VAR_15"), LoadVar("PARAM_11"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_15"), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_15"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_15"), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])
    AssignVar("VAR_16", LoadVar("PARAM_11"))
    STORE32(10)

    Label("Loc_186")

    JumpWhenFalse("Loc_188", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(1)), LoadVar("PARAM_2"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(1)), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])

    Label("Loc_188")

    JumpWhenFalse("Loc_189", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(2)), LoadVar("PARAM_1"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(2)), LoadVar("VAR_12"), LoadVar("VAR_13"), subtract(LoadVar("VAR_14"), FLOAT(0.7999999523162842)), INT(0)])

    Label("Loc_189")

    JumpWhenFalse("Loc_190", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(3)), LoadVar("PARAM_0"), '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(3)), LoadVar("VAR_12"), add(LoadVar("VAR_13"), FLOAT(0.7799999713897705)), subtract(LoadVar("VAR_14"), FLOAT(0.44999992847442627)), INT(0)])

    Label("Loc_190")

    AssignVar("VAR_16", LoadVar("PARAM_10"))
    AssignVar("VAR_17", ' ')
    AssignVar("VAR_18", LoadVar("PARAM_8"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_191", nonequal(LoadVar("PARAM_7"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_7")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_7"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_191")

    JumpWhenFalse("Loc_192", nonequal(LoadVar("PARAM_6"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_6")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), INT(1)])

    Label("Loc_192")

    JumpWhenFalse("Loc_193", nonequal(LoadVar("PARAM_4"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_4")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_4"), INT(-1), INT(1), INT(1)])

    Label("Loc_193")

    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_10")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_10"), INT(-1), INT(1), or1(LoadVar("PARAM_9"), INT(1))])
    AssignVar("VAR_16", UNDEF(0x0))
    AssignVar("VAR_17", INT(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Próximo', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Novamente', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Fim', INT(3)])
    CallFunction("menu_open", [INT(0), INT(0), INT(800), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_17", LoadResult(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_194", LoadResult(0))
    AssignVar("VAR_17", INT(3))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")

    Label("Loc_194")

    JumpWhenFalse("Loc_195", nonequal(LoadVar("PARAM_5"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_5")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_5")])

    Label("Loc_195")

    JumpWhenFalse("Loc_196", nonequal(LoadVar("PARAM_3"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_3")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_3")])

    Label("Loc_196")

    CallFunction("chr_reset_flag", [INT(65533), or1(INT(2), INT(4))])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    JumpWhenFalse("Loc_197", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(1))])

    Label("Loc_197")

    JumpWhenFalse("Loc_198", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(2))])

    Label("Loc_198")

    JumpWhenFalse("Loc_199", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(3))])

    Label("Loc_199")

    AssignVar("VAR_17", LoadVar("VAR_16"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1e477
    set_current_function("DadaPlay0424")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv39110 ： 少し体をたわめる(chr0455_c00 ジェフリー(フード))', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0455_c00', UNDEF(0x0), 'AniEv39110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv39111 ： 拳銃を取り出しながらのけぞって哄笑する(chr0455_c00 ジェフリー(フード))', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0455_c00', UNDEF(0x0), 'AniEv39111', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42035 ： トイカメラを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt03', UNDEF(0x0), 'AniDetachE48evt03', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42036 ： トイカメラで写真を撮る(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42036', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt03', UNDEF(0x0), 'AniDetachE48evt03', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42545 ： フォークを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42550 ： フォークで何かを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42550', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42585_2 ： スプーンを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42585_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0), 'AniDetachE09eat10', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42590_2 ： スプーンで一口食べる(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42590_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0), 'AniDetachE09eat10', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42645 ： お盆を脇に抱えて立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv42645', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), 'AniDetachG03kag17', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42665 ： アイスを持っている（立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42665', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat32', UNDEF(0x0), 'AniDetachE09eat32', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42685 ： 切り分ける前のティラミスを持っている(chr5417 シャノン（リゼットの祖母18歳）)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5409', UNDEF(0x0), 'AniEv42685', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat05', UNDEF(0x0), 'AniDetachE40eat05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44040 ： 看病用の濡れタオルと洗面桶を持って立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0474', UNDEF(0x0), 'AniDetachEqu0474', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv44050 ： ボウルの生地をかき混ぜる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv44050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48eat02E48eat01', UNDEF(0x0), 'AniDetachE48eat02E48eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv44515s ： 風鈴づくりをしている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv44515s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0349', UNDEF(0x0), 'AniDetachEqu0349', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv44515s ： 風鈴づくりをしている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv44515s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0349', UNDEF(0x0), 'AniDetachEqu0349', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44540 ： スケッチ道具を持って立つ(chr5410 キサラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5410_c01', UNDEF(0x0), 'AniEv44540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo21', UNDEF(0x0), 'AniDetachE09kmo21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44540w ： スケッチ道具を持って歩く(chr5410 キサラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5410_c01', UNDEF(0x0), 'AniEv44540w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo21', UNDEF(0x0), 'AniDetachE09kmo21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： AniEv45095 ： マイクを持って立っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv45095', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326', UNDEF(0x0), 'AniDetachEqu0326', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv47045 ： 松葉杖で立っている(chr0428 リロイ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0428', UNDEF(0x0), 'AniEv47045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0475', UNDEF(0x0), 'AniDetachEqu0475', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv48016 ： 座って仏像を持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0), 'AniDetachEqu0262', UNDEF(0x0), 'AniAttachEqu0476', UNDEF(0x0), 'AniDetachEqu0476', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv50030 ： デッキチェアに寝そべっている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c01', UNDEF(0x0), 'AniEv50030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv39110 ： 少し体をたわめる(chr0455_c00 ジェフリー(フード))', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0455_c00', UNDEF(0x0), 'AniEv39110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv39111 ： 拳銃を取り出しながらのけぞって哄笑する(chr0455_c00 ジェフリー(フード))', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0455_c00', UNDEF(0x0), 'AniEv39111', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42035 ： トイカメラを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt03', UNDEF(0x0), 'AniDetachE48evt03', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42036 ： トイカメラで写真を撮る(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42036', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt03', UNDEF(0x0), 'AniDetachE48evt03', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42545 ： フォークを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42550 ： フォークで何かを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42550', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42585_2 ： スプーンを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42585_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0), 'AniDetachE09eat10', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42590_2 ： スプーンで一口食べる(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv42590_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0), 'AniDetachE09eat10', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42645 ： お盆を脇に抱えて立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv42645', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), 'AniDetachG03kag17', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42665 ： アイスを持っている（立ち）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42665', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat32', UNDEF(0x0), 'AniDetachE09eat32', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv42685 ： 切り分ける前のティラミスを持っている(chr5417 シャノン（リゼットの祖母18歳）)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5409', UNDEF(0x0), 'AniEv42685', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat05', UNDEF(0x0), 'AniDetachE40eat05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44040 ： 看病用の濡れタオルと洗面桶を持って立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0474', UNDEF(0x0), 'AniDetachEqu0474', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv44050 ： ボウルの生地をかき混ぜる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv44050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48eat02E48eat01', UNDEF(0x0), 'AniDetachE48eat02E48eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv44515s ： 風鈴づくりをしている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv44515s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0349', UNDEF(0x0), 'AniDetachEqu0349', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv44515s ： 風鈴づくりをしている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv44515s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0349', UNDEF(0x0), 'AniDetachEqu0349', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44540 ： スケッチ道具を持って立つ(chr5410 キサラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5410_c01', UNDEF(0x0), 'AniEv44540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo21', UNDEF(0x0), 'AniDetachE09kmo21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44540w ： スケッチ道具を持って歩く(chr5410 キサラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5410_c01', UNDEF(0x0), 'AniEv44540w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09kmo21', UNDEF(0x0), 'AniDetachE09kmo21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リオン ： AniEv45095 ： マイクを持って立っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0), 'AniEv45095', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326', UNDEF(0x0), 'AniDetachEqu0326', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv47045 ： 松葉杖で立っている(chr0428 リロイ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0428', UNDEF(0x0), 'AniEv47045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0475', UNDEF(0x0), 'AniDetachEqu0475', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv48016 ： 座って仏像を持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv48016', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0262', UNDEF(0x0), 'AniDetachEqu0262', UNDEF(0x0), 'AniAttachEqu0476', UNDEF(0x0), 'AniDetachEqu0476', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv50030 ： デッキチェアに寝そべっている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c01', UNDEF(0x0), 'AniEv50030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv55240', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv55241', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0424

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(13))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(10)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_231")

    JumpWhenFalse("Loc_200", lowerthan(LoadVar("VAR_0"), INT(27)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_201", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv39110 ： 少し体をたわめる(chr0455_c00 ジェフリー(フード))'])
    CallFunction("DadaPlayMotion", ['chr0455_c00', 'AniEv39110', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_201")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_202", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv39111 ： 拳銃を取り出しながらのけぞって哄笑する(chr0455_c00 ジェフリー(フード))'])
    CallFunction("DadaPlayMotion", ['chr0455_c00', 'AniEv39111', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0211', 'AniDetachEqu0211', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_202")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_203", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42035 ： トイカメラを持っている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv42035', INT(0), LoadVar("VAR_1"), '', 'AniAttachE48evt03', 'AniDetachE48evt03', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_203")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_204", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42036 ： トイカメラで写真を撮る(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv42036', INT(0), LoadVar("VAR_1"), '', 'AniAttachE48evt03', 'AniDetachE48evt03', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_204")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_205", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ルーファス ： AniEv42545 ： フォークを持っている'])
    CallFunction("DadaPlayMotion", ['chr0125', 'AniEv42545', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11', 'AniDetachE09eat11', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_205")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_206", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ルーファス ： AniEv42550 ： フォークで何かを食べる'])
    CallFunction("DadaPlayMotion", ['chr0125', 'AniEv42550', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11', 'AniDetachE09eat11', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_206")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_207", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42585_2 ： スプーンを持っている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv42585_2', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat10', 'AniDetachE09eat10', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_207")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_208", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42590_2 ： スプーンで一口食べる(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv42590_2', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat10', 'AniDetachE09eat10', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_208")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_209", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42645 ： お盆を脇に抱えて立っている(chr5310 ポーレット)'])
    CallFunction("DadaPlayMotion", ['chr5310', 'AniEv42645', INT(0), LoadVar("VAR_1"), '', 'AniAttachG03kag17', 'AniDetachG03kag17', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_209")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_210", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv42665 ： アイスを持っている（立ち）'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv42665', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat32', 'AniDetachE09eat32', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_210")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_211", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv42685 ： 切り分ける前のティラミスを持っている(chr5417 シャノン（リゼットの祖母18歳）)'])
    CallFunction("DadaPlayMotion", ['chr5409', 'AniEv42685', INT(0), LoadVar("VAR_1"), '', 'AniAttachE40eat05', 'AniDetachE40eat05', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_211")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_212", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv44040 ： 看病用の濡れタオルと洗面桶を持って立っている(chr5310 ポーレット)'])
    CallFunction("DadaPlayMotion", ['chr5310', 'AniEv44040', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0474', 'AniDetachEqu0474', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_212")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_213", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： AniEv44050 ： ボウルの生地をかき混ぜる'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv44050', INT(0), LoadVar("VAR_1"), '', 'AniAttachE48eat02E48eat01', 'AniDetachE48eat02E48eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_213")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_214", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv44515s ： 風鈴づくりをしている'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv44515s', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0349', 'AniDetachEqu0349', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_214")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_215", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : トワ ： AniEv44515s ： 風鈴づくりをしている'])
    CallFunction("DadaPlayMotion", ['chr5327', 'AniEv44515s', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0349', 'AniDetachEqu0349', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_215")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_216", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv44540 ： スケッチ道具を持って立つ(chr5410 キサラ)'])
    CallFunction("DadaPlayMotion", ['chr5410_c01', 'AniEv44540', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09kmo21', 'AniDetachE09kmo21', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_216")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_217", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv44540w ： スケッチ道具を持って歩く(chr5410 キサラ)'])
    CallFunction("DadaPlayMotion", ['chr5410_c01', 'AniEv44540w', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09kmo21', 'AniDetachE09kmo21', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_217")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_218", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リオン ： AniEv45095 ： マイクを持って立っている'])
    CallFunction("DadaPlayMotion", ['chr0306', 'AniEv45095', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0326', 'AniDetachEqu0326', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_218")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_219", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv47045 ： 松葉杖で立っている(chr0428 リロイ)'])
    CallFunction("DadaPlayMotion", ['chr0428', 'AniEv47045', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0475', 'AniDetachEqu0475', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_219")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_220", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ベルガルド ： AniEv48016 ： 座って仏像を持っている'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv48016', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0262', 'AniDetachEqu0262', 'AniAttachEqu0476', 'AniDetachEqu0476', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_220")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_221", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ルーファス ： AniEv50030 ： デッキチェアに寝そべっている'])
    CallFunction("DadaPlayMotion", ['chr0125_c01', 'AniEv50030', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_221")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_222", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リィン ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている'])
    CallFunction("DadaPlayMotion", ['chr0123', 'AniEv55240', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_222")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_223", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フィー ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている'])
    CallFunction("DadaPlayMotion", ['chr5112', 'AniEv55240', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_223")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_224", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv55240 ： ティルフィングＳのコックピットに無理のある体勢で乗っている'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv55240', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_224")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_225", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : クロウ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている'])
    CallFunction("DadaPlayMotion", ['chr0124', 'AniEv55241', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_225")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_226", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : トワ ： AniEv55241 ： ティルフィングＸのコックピットに無理のある体勢で乗っている'])
    CallFunction("DadaPlayMotion", ['chr5327', 'AniEv55241', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_226")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_227", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_227")

    JumpWhenFalse("Loc_228", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_229')

    Label("Loc_228")

    JumpWhenFalse("Loc_230", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_231')
    JUMP('Loc_229')

    Label("Loc_230")

    JumpWhenFalse("Loc_232", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_233", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_233")

    JUMP('Loc_229')

    Label("Loc_232")

    JUMP('Loc_200')

    Label("Loc_229")

    JUMP('Loc_231')

    Label("Loc_200")

    JumpWhenFalse("Loc_234", nonequal(Load32(10), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_234")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1f45e
    set_current_function("DadaPlay0502")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv00315 ： 右手を眉くらいに置く（身長を表すジェスチャー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv00315', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv00320 ： 右手を差し伸べる（握手を求める感じ）(chr0335 ハーリング)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv00320', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv00325s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv00360 ： 扉をノックする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv00360', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00410 ： ワナワナと震える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00410', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00435', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv01125 ： 伸ばした手を下ろして呆然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv01125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv01126 ： 伸ばした手を下ろして呆然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv01126', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv01130 ： 指を前にビシリと指す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv01130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジータ ： AniEv01540 ： 手で制する（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5324', UNDEF(0x0), 'AniEv01540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv03050 ： 中空に浮いている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv03050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv03645 ： 神経を切断されたような痛みで身体を抱きしめつつ膝をつく(倒れはしない)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv03645', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv31045Start ： 構えを解いて武器持ち自然体になる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv31045Start', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv31045 ： 武器持ち自然体', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv31170 ： 武器持ち状態で右眼に左手を当てる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv31170', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv31185 ： ハンドサインをする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniDissapearMantAllLoop', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv31185', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv31190', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv31225 ： ライフルを構える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv31225', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴィオーラ ： AniEv33150 ： グレンデル＝シャダイの攻撃で吹き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5115_c10', UNDEF(0x0), 'AniEv33150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40065 ： 出品物に掛けられた布をつまもうとしている(chr0710_c01 オークショニア)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0710_c01', UNDEF(0x0), 'AniEv40065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326', UNDEF(0x0), 'AniDetachEqu0326', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40066 ： 出品物に掛けられた布を取り払う(chr0710_c01 オークショニア)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0710_c01', UNDEF(0x0), 'AniEv40066', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326Equ0463', UNDEF(0x0), 'AniDetachEqu0326Equ0463', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003_c15', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003_c15', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv42650 ： 白パンを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv42650', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE32eat00', UNDEF(0x0), 'AniDetachE32eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv42651 ： 白パンを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv42651', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE32eat00', UNDEF(0x0), 'AniDetachE32eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42675 ： フムスを付けるパンを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42675', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42675 ： フムスを付けるパンを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42675', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42676 ： パンでフムスを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42676', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42676 ： パンでフムスを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42676', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： AniEv42680 ： 千切ったパンを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv42680', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat04', UNDEF(0x0), 'AniDetachE40eat04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： AniEv42681 ： 千切ったパンをスープに浸して食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv42681', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat04', UNDEF(0x0), 'AniDetachE40eat04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42690 ： フォークを持ちながらもう片方の手で親指を立てる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42690', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv42700 ： レンゲを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv42700', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG04eat51b', UNDEF(0x0), 'AniDetachG04eat51b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv42701 ： レンゲで粥を食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv42701', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG04eat51b', UNDEF(0x0), 'AniDetachG04eat51b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42740 ： 皿とフォーク（スプーン）を持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv43570 ： 幻夜のコンパクトを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv43570', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0452', UNDEF(0x0), 'AniDetachEqu0452', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44030 ： 打ち水用の柄杓と桶を持って立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0472Equ0473', UNDEF(0x0), 'AniDetachEqu0472Equ0473', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44035 ： 打ち水をする(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0472Equ0473', UNDEF(0x0), 'AniDetachEqu0472Equ0473', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv45515 ： ビーチボールを構える（ウォーターバレー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv45516 ： ビーチボールを弾く（ウォーターバレー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45516', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv45520 ： ビーチボールの落下予想地点に移動して本気のスパイクの構えをする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c01', UNDEF(0x0), 'AniEv45520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv45521 ： 落ちてきたボールをナーディアの方にスパイクする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c01', UNDEF(0x0), 'AniEv45521', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv45525 ： ビーチボールを受け止めて弾こうと構えている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122_c01', UNDEF(0x0), 'AniEv45525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv45526 ： 後ろに飛んでいくビーチボールを追いかけつつ何とか弾くがコケて水に顔をつける', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122_c01', UNDEF(0x0), 'AniEv45526', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ミント ： AniEv46035 ： 色とりどりの宝石を懐orオーバーオールの胸ポケットから取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5329', UNDEF(0x0), 'AniEv46035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0464', UNDEF(0x0), 'AniDetachEqu0464', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ミント ： AniEv46036 ： 色とりどりの宝石を中空に投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5329', UNDEF(0x0), 'AniEv46036', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0464', UNDEF(0x0), 'AniDetachEqu0464', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv50025 ： 大望遠鏡をのぞいている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv50025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv50028 ： 大望遠鏡から目を離す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv50028', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59016 ： 車体にしなだれかかって腰かけ、手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59016', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59017 ： 車体にしなだれかかって腰かけ、拳を握る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59017', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59018 ： 車体にしなだれかかって腰かけ、バイザーをずらしつつ手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59018', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv00315 ： 右手を眉くらいに置く（身長を表すジェスチャー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv00315', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv00320 ： 右手を差し伸べる（握手を求める感じ）(chr0335 ハーリング)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv00320', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv00325s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv00360 ： 扉をノックする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv00360', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00410 ： ワナワナと震える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00410', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00435', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv01125 ： 伸ばした手を下ろして呆然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv01125', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv01126 ： 伸ばした手を下ろして呆然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv01126', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv01130 ： 指を前にビシリと指す(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv01130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジータ ： AniEv01540 ： 手で制する（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5324', UNDEF(0x0), 'AniEv01540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv03050 ： 中空に浮いている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv03050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヨルダ ： AniEv03645 ： 神経を切断されたような痛みで身体を抱きしめつつ膝をつく(倒れはしない)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5120', UNDEF(0x0), 'AniEv03645', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv31045Start ： 構えを解いて武器持ち自然体になる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv31045Start', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv31045 ： 武器持ち自然体', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv31170 ： 武器持ち状態で右眼に左手を当てる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv31170', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv31185 ： ハンドサインをする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniDissapearMantAllLoop', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv31185', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv31190', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv31225 ： ライフルを構える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv31225', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴィオーラ ： AniEv33150 ： グレンデル＝シャダイの攻撃で吹き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5115_c10', UNDEF(0x0), 'AniEv33150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40065 ： 出品物に掛けられた布をつまもうとしている(chr0710_c01 オークショニア)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0710_c01', UNDEF(0x0), 'AniEv40065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326', UNDEF(0x0), 'AniDetachEqu0326', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40066 ： 出品物に掛けられた布を取り払う(chr0710_c01 オークショニア)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0710_c01', UNDEF(0x0), 'AniEv40066', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0326Equ0463', UNDEF(0x0), 'AniDetachEqu0326Equ0463', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003_c15', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5003_c15', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv42650 ： 白パンを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv42650', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE32eat00', UNDEF(0x0), 'AniDetachE32eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フィー ： AniEv42651 ： 白パンを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5112', UNDEF(0x0), 'AniEv42651', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE32eat00', UNDEF(0x0), 'AniDetachE32eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42670 ： ケバブを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42670', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42671 ： ケバブを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42671', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02b', UNDEF(0x0), 'AniDetachE39eat02b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42675 ： フムスを付けるパンを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42675', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42675 ： フムスを付けるパンを持っている（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42675', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ルーファス ： AniEv42676 ： パンでフムスを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0), 'AniEv42676', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv42676 ： パンでフムスを食べる（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv42676', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE39eat02', UNDEF(0x0), 'AniDetachE39eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： AniEv42680 ： 千切ったパンを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv42680', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat04', UNDEF(0x0), 'AniDetachE40eat04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : レン ： AniEv42681 ： 千切ったパンをスープに浸して食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5114', UNDEF(0x0), 'AniEv42681', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE40eat04', UNDEF(0x0), 'AniDetachE40eat04', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42690 ： フォークを持ちながらもう片方の手で親指を立てる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42690', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11', UNDEF(0x0), 'AniDetachE09eat11', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv42700 ： レンゲを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv42700', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG04eat51b', UNDEF(0x0), 'AniDetachG04eat51b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : トワ ： AniEv42701 ： レンゲで粥を食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0), 'AniEv42701', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG04eat51b', UNDEF(0x0), 'AniDetachG04eat51b', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42740 ： 皿とフォーク（スプーン）を持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv43570 ： 幻夜のコンパクトを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv43570', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0452', UNDEF(0x0), 'AniDetachEqu0452', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44030 ： 打ち水用の柄杓と桶を持って立っている(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0472Equ0473', UNDEF(0x0), 'AniDetachEqu0472Equ0473', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv44035 ： 打ち水をする(chr5310 ポーレット)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0), 'AniEv44035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0472Equ0473', UNDEF(0x0), 'AniDetachEqu0472Equ0473', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv45515 ： ビーチボールを構える（ウォーターバレー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45515', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv45516 ： ビーチボールを弾く（ウォーターバレー）', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119_c01', UNDEF(0x0), 'AniEv45516', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), 'AniAttachE33evt00LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv45520 ： ビーチボールの落下予想地点に移動して本気のスパイクの構えをする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c01', UNDEF(0x0), 'AniEv45520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : スウィン ： AniEv45521 ： 落ちてきたボールをナーディアの方にスパイクする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c01', UNDEF(0x0), 'AniEv45521', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv45525 ： ビーチボールを受け止めて弾こうと構えている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122_c01', UNDEF(0x0), 'AniEv45525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv45526 ： 後ろに飛んでいくビーチボールを追いかけつつ何とか弾くがコケて水に顔をつける', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5122_c01', UNDEF(0x0), 'AniEv45526', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ミント ： AniEv46035 ： 色とりどりの宝石を懐orオーバーオールの胸ポケットから取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5329', UNDEF(0x0), 'AniEv46035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0464', UNDEF(0x0), 'AniDetachEqu0464', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ミント ： AniEv46036 ： 色とりどりの宝石を中空に投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5329', UNDEF(0x0), 'AniEv46036', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0464', UNDEF(0x0), 'AniDetachEqu0464', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv50025 ： 大望遠鏡をのぞいている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv50025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv50028 ： 大望遠鏡から目を離す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv50028', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59016 ： 車体にしなだれかかって腰かけ、手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59016', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59017 ： 車体にしなだれかかって腰かけ、拳を握る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59017', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : セリス ： AniEv59018 ： 車体にしなだれかかって腰かけ、バイザーをずらしつつ手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5302_c04', UNDEF(0x0), 'AniEv59018', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu8006DLC01', UNDEF(0x0), 'AniDetachEqu8006DLC01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0502

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(61))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(10)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_308")

    JumpWhenFalse("Loc_235", lowerthan(LoadVar("VAR_0"), INT(68)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_236", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv00315 ： 右手を眉くらいに置く（身長を表すジェスチャー）'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv00315', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_236")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_237", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv00320 ： 右手を差し伸べる（握手を求める感じ）(chr0335 ハーリング)'])
    CallFunction("DadaPlayMotion", ['chr0335', 'AniEv00320', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_237")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_238", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv00325s', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_238")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_239", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : トワ ： AniEv00360 ： 扉をノックする'])
    CallFunction("DadaPlayMotion", ['chr5327', 'AniEv00360', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_239")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_240", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv00410 ： ワナワナと震える'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv00410', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_240")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_241", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv00435', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_241")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_242", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヨルダ ： AniEv01125 ： 伸ばした手を下ろして呆然とする'])
    CallFunction("DadaPlayMotion", ['chr5120', 'AniEv01125', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_242")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_243", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヨルダ ： AniEv01126 ： 伸ばした手を下ろして呆然とする'])
    CallFunction("DadaPlayMotion", ['chr5120', 'AniEv01126', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_243")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_244", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv01130 ： 指を前にビシリと指す(chr5323 ロザリー開発主任)'])
    CallFunction("DadaPlayMotion", ['chr5323', 'AniEv01130', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_244")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_245", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジータ ： AniEv01540 ： 手で制する（座り）'])
    CallFunction("DadaPlayMotion", ['chr5324', 'AniEv01540', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_245")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_246", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv03050 ： 中空に浮いている'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv03050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_246")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_247", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヨルダ ： AniEv03645 ： 神経を切断されたような痛みで身体を抱きしめつつ膝をつく(倒れはしない)'])
    CallFunction("DadaPlayMotion", ['chr5120', 'AniEv03645', INT(0), LoadVar("VAR_1"), 'AniBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_247")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_248", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv31045Start ： 構えを解いて武器持ち自然体になる'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv31045Start', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_248")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_249", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv31045 ： 武器持ち自然体'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv31045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_249")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_250", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv31170 ： 武器持ち状態で右眼に左手を当てる'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv31170', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_250")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_251", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アイーダ ： AniEv31185 ： ハンドサインをする'])
    CallFunction("DadaPlayMotion", ['chr5301_c10', 'AniDissapearMantAllLoop', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("DadaPlayMotion", ['chr5301_c10', 'AniEv31185', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_251")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_252", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv31190', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_252")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_253", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アイーダ ： AniEv31225 ： ライフルを構える'])
    CallFunction("DadaPlayMotion", ['chr5301_c10', 'AniEv31225', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_253")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_254", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴィオーラ ： AniEv33150 ： グレンデル＝シャダイの攻撃で吹き飛ばされる'])
    CallFunction("DadaPlayMotion", ['chr5115_c10', 'AniEv33150', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_254")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_255", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40065 ： 出品物に掛けられた布をつまもうとしている(chr0710_c01 オークショニア)'])
    CallFunction("DadaPlayMotion", ['chr0710_c01', 'AniEv40065', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0326', 'AniDetachEqu0326', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_255")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_256", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40066 ： 出品物に掛けられた布を取り払う(chr0710_c01 オークショニア)'])
    CallFunction("DadaPlayMotion", ['chr0710_c01', 'AniEv40066', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0326Equ0463', 'AniDetachEqu0326Equ0463', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_256")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_257", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_257")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_258", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_258")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_259", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ベルガルド ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_259")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_260", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr5003_c15', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_260")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_261", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_261")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_262", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_262")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_263", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_263")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_264", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ベルガルド ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_264")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_265", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr5003_c15', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_265")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_266", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_266")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_267", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フィー ： AniEv42650 ： 白パンを持っている'])
    CallFunction("DadaPlayMotion", ['chr5112', 'AniEv42650', INT(0), LoadVar("VAR_1"), '', 'AniAttachE32eat00', 'AniDetachE32eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_267")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_268", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フィー ： AniEv42651 ： 白パンを食べる'])
    CallFunction("DadaPlayMotion", ['chr5112', 'AniEv42651', INT(0), LoadVar("VAR_1"), '', 'AniAttachE32eat00', 'AniDetachE32eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_268")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_269", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： AniEv42670 ： ケバブを持っている（座り）'])
    CallFunction("DadaPlayMotion", ['chr0120', 'AniEv42670', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_269")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_270", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv42670 ： ケバブを持っている（座り）'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv42670', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_270")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_271", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv42670 ： ケバブを持っている（座り）'])
    CallFunction("DadaPlayMotion", ['chr5122', 'AniEv42670', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_271")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_272", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： AniEv42671 ： ケバブを食べる（座り）'])
    CallFunction("DadaPlayMotion", ['chr0120', 'AniEv42671', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_272")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_273", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv42671 ： ケバブを食べる（座り）'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv42671', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_273")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_274", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv42671 ： ケバブを食べる（座り）'])
    CallFunction("DadaPlayMotion", ['chr5122', 'AniEv42671', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02b', 'AniDetachE39eat02b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_274")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_275", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ルーファス ： AniEv42675 ： フムスを付けるパンを持っている（座り）'])
    CallFunction("DadaPlayMotion", ['chr0125', 'AniEv42675', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02', 'AniDetachE39eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_275")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_276", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv42675 ： フムスを付けるパンを持っている（座り）'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv42675', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02', 'AniDetachE39eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_276")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_277", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ルーファス ： AniEv42676 ： パンでフムスを食べる（座り）'])
    CallFunction("DadaPlayMotion", ['chr0125', 'AniEv42676', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02', 'AniDetachE39eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_277")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_278", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv42676 ： パンでフムスを食べる（座り）'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv42676', INT(0), LoadVar("VAR_1"), '', 'AniAttachE39eat02', 'AniDetachE39eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_278")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_279", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : レン ： AniEv42680 ： 千切ったパンを持っている'])
    CallFunction("DadaPlayMotion", ['chr5114', 'AniEv42680', INT(0), LoadVar("VAR_1"), '', 'AniAttachE40eat04', 'AniDetachE40eat04', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_279")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_280", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : レン ： AniEv42681 ： 千切ったパンをスープに浸して食べる'])
    CallFunction("DadaPlayMotion", ['chr5114', 'AniEv42681', INT(0), LoadVar("VAR_1"), '', 'AniAttachE40eat04', 'AniDetachE40eat04', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_280")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_281", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv42690 ： フォークを持ちながらもう片方の手で親指を立てる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv42690', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11', 'AniDetachE09eat11', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_281")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_282", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : トワ ： AniEv42700 ： レンゲを持っている'])
    CallFunction("DadaPlayMotion", ['chr5327', 'AniEv42700', INT(0), LoadVar("VAR_1"), '', 'AniAttachG04eat51b', 'AniDetachG04eat51b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_282")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_283", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : トワ ： AniEv42701 ： レンゲで粥を食べる'])
    CallFunction("DadaPlayMotion", ['chr5327', 'AniEv42701', INT(0), LoadVar("VAR_1"), '', 'AniAttachG04eat51b', 'AniDetachG04eat51b', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_283")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_284", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv42740 ： 皿とフォークを持っている(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv42740', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_284")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_285", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv42740 ： 皿とフォーク（スプーン）を持っている(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5122', 'AniEv42740', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_285")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_286", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv42745', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_286")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_287", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5122', 'AniEv42745', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_287")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_288", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： AniEv43570 ： 幻夜のコンパクトを取り出す'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv43570', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0452', 'AniDetachEqu0452', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_288")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_289", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv44030 ： 打ち水用の柄杓と桶を持って立っている(chr5310 ポーレット)'])
    CallFunction("DadaPlayMotion", ['chr5310', 'AniEv44030', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0472Equ0473', 'AniDetachEqu0472Equ0473', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_289")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_290", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv44035 ： 打ち水をする(chr5310 ポーレット)'])
    CallFunction("DadaPlayMotion", ['chr5310', 'AniEv44035', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0472Equ0473', 'AniDetachEqu0472Equ0473', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_290")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_291", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv45515 ： ビーチボールを構える（ウォーターバレー）'])
    CallFunction("DadaPlayMotion", ['chr5119_c01', 'AniEv45515', INT(0), LoadVar("VAR_1"), '', 'AniAttachE33evt00LeftHand', 'AniAttachE33evt00LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_291")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_292", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv45516 ： ビーチボールを弾く（ウォーターバレー）'])
    CallFunction("DadaPlayMotion", ['chr5119_c01', 'AniEv45516', INT(0), LoadVar("VAR_1"), '', 'AniAttachE33evt00LeftHand', 'AniAttachE33evt00LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_292")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_293", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： AniEv45520 ： ビーチボールの落下予想地点に移動して本気のスパイクの構えをする'])
    CallFunction("DadaPlayMotion", ['chr0120_c01', 'AniEv45520', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_293")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_294", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : スウィン ： AniEv45521 ： 落ちてきたボールをナーディアの方にスパイクする'])
    CallFunction("DadaPlayMotion", ['chr0120_c01', 'AniEv45521', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_294")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_295", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv45525 ： ビーチボールを受け止めて弾こうと構えている'])
    CallFunction("DadaPlayMotion", ['chr5122_c01', 'AniEv45525', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_295")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_296", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv45526 ： 後ろに飛んでいくビーチボールを追いかけつつ何とか弾くがコケて水に顔をつける'])
    CallFunction("DadaPlayMotion", ['chr5122_c01', 'AniEv45526', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_296")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_297", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ミント ： AniEv46035 ： 色とりどりの宝石を懐orオーバーオールの胸ポケットから取り出す'])
    CallFunction("DadaPlayMotion", ['chr5329', 'AniEv46035', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0464', 'AniDetachEqu0464', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_297")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_298", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ミント ： AniEv46036 ： 色とりどりの宝石を中空に投げる'])
    CallFunction("DadaPlayMotion", ['chr5329', 'AniEv46036', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0464', 'AniDetachEqu0464', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_298")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_299", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv50025 ： 大望遠鏡をのぞいている'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv50025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_299")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_300", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv50028 ： 大望遠鏡から目を離す'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv50028', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_300")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_301", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： AniEv59016 ： 車体にしなだれかかって腰かけ、手を振る'])
    CallFunction("DadaPlayMotion", ['chr5302_c04', 'AniEv59016', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu8006DLC01', 'AniDetachEqu8006DLC01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_301")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_302", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： AniEv59017 ： 車体にしなだれかかって腰かけ、拳を握る'])
    CallFunction("DadaPlayMotion", ['chr5302_c04', 'AniEv59017', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu8006DLC01', 'AniDetachEqu8006DLC01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_302")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_303", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : セリス ： AniEv59018 ： 車体にしなだれかかって腰かけ、バイザーをずらしつつ手を振る'])
    CallFunction("DadaPlayMotion", ['chr5302_c04', 'AniEv59018', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu8006DLC01', 'AniDetachEqu8006DLC01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_303")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_304", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_304")

    JumpWhenFalse("Loc_305", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_306')

    Label("Loc_305")

    JumpWhenFalse("Loc_307", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_308')
    JUMP('Loc_306')

    Label("Loc_307")

    JumpWhenFalse("Loc_309", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_310", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_310")

    JUMP('Loc_306')

    Label("Loc_309")

    JUMP('Loc_235')

    Label("Loc_306")

    JUMP('Loc_308')

    Label("Loc_235")

    JumpWhenFalse("Loc_311", nonequal(Load32(10), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_311")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x21c18
    set_current_function("DadaPlay0523")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv00325s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : グレンデル＝シャダイ ： AniEv00380 ： 8つの白いレプリカを引き寄せる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0011', UNDEF(0x0), 'AniEv00380', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : グレンデル＝シャダイ ： AniEv00385 ： 両手を順番に具合を確かめるようにワキワキさせる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0011', UNDEF(0x0), 'AniEv00385', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00410 ： ワナワナと震える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00410', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00435', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09155 ： 身体を抱きしめるようにして震えている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09155', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09156 ： 身体を抱きしめるようにして震えながら膝をつく', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09156', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09157 ： 膝をつきながら頭を抱えるようにして絶叫する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09157', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv09160 ： 右手を胸にかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv09160', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv09161 ： 胸の前に両手を掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv09161', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31145 ： 捧げ銃前の体勢', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv31145', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0213', UNDEF(0x0), 'AniDetachEqu0213', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31146 ： 捧げ銃で敬礼をする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv31146', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0213', UNDEF(0x0), 'AniDetachEqu0213', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv31190', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40826 ： 白いレプリカのボタンを押す(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40826', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40830 ： 白いレプリカを左手に持ちながら通信端末を耳に当てている(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40830', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0350Equ0360', UNDEF(0x0), 'AniDetachEqu0350Equ0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40831 ： 通信を切って端末と白いレプリカをしまう(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40831', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0350Equ0360', UNDEF(0x0), 'AniDetachEqu0350Equ0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40835 ： 白いレプリカを持ったまま中空に浮く', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40835', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40845 ： 白いレプリカを持ちながらもう一方の手で指をパチンと鳴らす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40845', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40850 ： 白いレプリカをひょいと投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40850', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv40865 ： 武器を持ちつつ懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv40865', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachEqu0360LeftHand', UNDEF(0x0), 'AniDetachEqu0360LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv40870 ： しゃがんだ状態でザイファをかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv40870', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300LeftHand', UNDEF(0x0), 'AniDetachEqu0300LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv40935 ： 白いレプリカのスイッチを押す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv40935', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360LeftHand', UNDEF(0x0), 'AniDetachEqu0360LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv40955 ： リモコンのような端末を取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv40955', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0260', UNDEF(0x0), 'AniDetachEqu0260', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv40956 ： リモコンのような端末を操作する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv40956', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0260', UNDEF(0x0), 'AniDetachEqu0260', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv41616 ： 警察用の中型のバッグを見せる(chr0314 ダスワニ警部)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0314', UNDEF(0x0), 'AniEv41616', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE45evt00', UNDEF(0x0), 'AniDetachE45evt00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv42720 ： 乾杯する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv42720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG00eat02', UNDEF(0x0), 'AniDetachG00eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv42720 ： 乾杯する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv42720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG00eat02', UNDEF(0x0), 'AniDetachG00eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv44500 ： ポーカーでトランプを持つ', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv44500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo01LeftHand', UNDEF(0x0), 'AniDetachE02kmo01LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv44501 ： ポーカーで手札を机の上に出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv44501', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo04E02kmo01', UNDEF(0x0), 'AniDetachE02kmo04E02kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47056 ： 車のキーを投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47056', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： AniEv47057 ： 車のキーをキャッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv47057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv47057 ： 車のキーをキャッチする(chr0317 ジャック)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0317', UNDEF(0x0), 'AniEv47057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47060 ： 黒い鍵を取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47061 ： 黒い壁の“鍵穴”に黑の鍵を差し込んで回す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47061', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シメオン ： AniEv47065 ： 黒い鍵を取り出して放り投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0127', UNDEF(0x0), 'AniEv47065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47070 ： 投げられた黒い鍵をキャッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5119', UNDEF(0x0), 'AniEv00325s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : グレンデル＝シャダイ ： AniEv00380 ： 8つの白いレプリカを引き寄せる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0011', UNDEF(0x0), 'AniEv00380', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : グレンデル＝シャダイ ： AniEv00385 ： 両手を順番に具合を確かめるようにワキワキさせる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0011', UNDEF(0x0), 'AniEv00385', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00410 ： ワナワナと震える', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00410', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv00435', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09155 ： 身体を抱きしめるようにして震えている', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09155', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09156 ： 身体を抱きしめるようにして震えながら膝をつく', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09156', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv09157 ： 膝をつきながら頭を抱えるようにして絶叫する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5005_c15', UNDEF(0x0), 'AniEv09157', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv09160 ： 右手を胸にかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv09160', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv09161 ： 胸の前に両手を掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv09161', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31145 ： 捧げ銃前の体勢', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv31145', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0213', UNDEF(0x0), 'AniDetachEqu0213', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31146 ： 捧げ銃で敬礼をする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0), 'AniEv31146', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0213', UNDEF(0x0), 'AniDetachEqu0213', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv31190', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40826 ： 白いレプリカのボタンを押す(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40826', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40830 ： 白いレプリカを左手に持ちながら通信端末を耳に当てている(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40830', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0350Equ0360', UNDEF(0x0), 'AniDetachEqu0350Equ0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv40831 ： 通信を切って端末と白いレプリカをしまう(chr0316 ディンゴ)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv40831', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0350Equ0360', UNDEF(0x0), 'AniDetachEqu0350Equ0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40835 ： 白いレプリカを持ったまま中空に浮く', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40835', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40845 ： 白いレプリカを持ちながらもう一方の手で指をパチンと鳴らす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40845', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv40850 ： 白いレプリカをひょいと投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv40850', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv40865 ： 武器を持ちつつ懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv40865', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachEqu0360LeftHand', UNDEF(0x0), 'AniDetachEqu0360LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv40870 ： しゃがんだ状態でザイファをかざす', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv40870', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300LeftHand', UNDEF(0x0), 'AniDetachEqu0300LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : キンケイド ： AniEv40935 ： 白いレプリカのスイッチを押す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0), 'AniEv40935', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0360LeftHand', UNDEF(0x0), 'AniDetachEqu0360LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv40955 ： リモコンのような端末を取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv40955', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0260', UNDEF(0x0), 'AniDetachEqu0260', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ノバルティス ： AniEv40956 ： リモコンのような端末を操作する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0), 'AniEv40956', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0260', UNDEF(0x0), 'AniDetachEqu0260', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv41616 ： 警察用の中型のバッグを見せる(chr0314 ダスワニ警部)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0314', UNDEF(0x0), 'AniEv41616', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE45evt00', UNDEF(0x0), 'AniDetachE45evt00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42560s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv42561s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04eat00', UNDEF(0x0), 'AniDetachE04eat00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv42720 ： 乾杯する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv42720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG00eat02', UNDEF(0x0), 'AniDetachG00eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv42720 ： 乾杯する', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv42720', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachG00eat02', UNDEF(0x0), 'AniDetachG00eat02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv44500 ： ポーカーでトランプを持つ', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv44500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo01LeftHand', UNDEF(0x0), 'AniDetachE02kmo01LeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv44501 ： ポーカーで手札を机の上に出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv44501', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo04E02kmo01', UNDEF(0x0), 'AniDetachE02kmo04E02kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47056 ： 車のキーを投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47056', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： AniEv47057 ： 車のキーをキャッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv47057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv47057 ： 車のキーをキャッチする(chr0317 ジャック)', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0317', UNDEF(0x0), 'AniEv47057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0465', UNDEF(0x0), 'AniDetachEqu0465', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47060 ： 黒い鍵を取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47061 ： 黒い壁の“鍵穴”に黑の鍵を差し込んで回す', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47061', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シメオン ： AniEv47065 ： 黒い鍵を取り出して放り投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0127', UNDEF(0x0), 'AniEv47065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv47070 ： 投げられた黒い鍵をキャッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv47070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0523

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(30))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(10)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_357")

    JumpWhenFalse("Loc_312", lowerthan(LoadVar("VAR_0"), INT(55)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_313", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナーディア ： AniEv00325s ： 照れて両手を握る(座り)'])
    CallFunction("DadaPlayMotion", ['chr5119', 'AniEv00325s', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_313")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_314", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : グレンデル＝シャダイ ： AniEv00380 ： 8つの白いレプリカを引き寄せる'])
    CallFunction("DadaPlayMotion", ['chr0011', 'AniEv00380', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_314")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_315", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : グレンデル＝シャダイ ： AniEv00385 ： 両手を順番に具合を確かめるようにワキワキさせる'])
    CallFunction("DadaPlayMotion", ['chr0011', 'AniEv00385', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_315")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_316", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv00410 ： ワナワナと震える'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv00410', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_316")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_317", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv00435 ： 仮想システム群を格納しつつ、中空に放るように手を振る'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv00435', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_317")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_318", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv09155 ： 身体を抱きしめるようにして震えている'])
    CallFunction("DadaPlayMotion", ['chr5005_c15', 'AniEv09155', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_318")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_319", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv09156 ： 身体を抱きしめるようにして震えながら膝をつく'])
    CallFunction("DadaPlayMotion", ['chr5005_c15', 'AniEv09156', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_319")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_320", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv09157 ： 膝をつきながら頭を抱えるようにして絶叫する'])
    CallFunction("DadaPlayMotion", ['chr5005_c15', 'AniEv09157', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_320")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_321", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： AniEv09160 ： 右手を胸にかざす'])
    CallFunction("DadaPlayMotion", ['chr5001_c15', 'AniEv09160', INT(0), LoadVar("VAR_1"), 'AniWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_321")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_322", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： AniEv09161 ： 胸の前に両手を掲げる'])
    CallFunction("DadaPlayMotion", ['chr5001_c15', 'AniEv09161', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_322")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_323", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31145 ： 捧げ銃前の体勢'])
    CallFunction("DadaPlayMotion", ['chr0335', 'AniEv31145', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0213', 'AniDetachEqu0213', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_323")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_324", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31146 ： 捧げ銃で敬礼をする'])
    CallFunction("DadaPlayMotion", ['chr0335', 'AniEv31146', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0213', 'AniDetachEqu0213', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_324")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_325", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： AniEv31190 ： 拳銃を下ろしつつ眼鏡をクイッとする'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv31190', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_325")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_326", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv40825 ： 懐から白いレプリカを取り出す'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv40825', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_326")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_327", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr0316 ディンゴ)'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv40825', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_327")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_328", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40826 ： 白いレプリカのボタンを押す(chr0316 ディンゴ)'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv40826', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_328")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_329", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40830 ： 白いレプリカを左手に持ちながら通信端末を耳に当てている(chr0316 ディンゴ)'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv40830', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0350Equ0360', 'AniDetachEqu0350Equ0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_329")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_330", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv40831 ： 通信を切って端末と白いレプリカをしまう(chr0316 ディンゴ)'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv40831', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0350Equ0360', 'AniDetachEqu0350Equ0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_330")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_331", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv40835 ： 白いレプリカを持ったまま中空に浮く'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv40835', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_331")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_332", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv40845 ： 白いレプリカを持ちながらもう一方の手で指をパチンと鳴らす'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv40845', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_332")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_333", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv40850 ： 白いレプリカをひょいと投げる'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv40850', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_333")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_334", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： AniEv40865 ： 武器を持ちつつ懐から白いレプリカを取り出す'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv40865', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachEqu0360LeftHand', 'AniDetachEqu0360LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_334")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_335", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： AniEv40870 ： しゃがんだ状態でザイファをかざす'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv40870', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300LeftHand', 'AniDetachEqu0300LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_335")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_336", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : キンケイド ： AniEv40935 ： 白いレプリカのスイッチを押す'])
    CallFunction("DadaPlayMotion", ['chr0112', 'AniEv40935', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0360LeftHand', 'AniDetachEqu0360LeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_336")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_337", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv40955 ： リモコンのような端末を取り出す'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv40955', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0260', 'AniDetachEqu0260', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_337")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_338", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ノバルティス ： AniEv40956 ： リモコンのような端末を操作する'])
    CallFunction("DadaPlayMotion", ['chr0336', 'AniEv40956', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0260', 'AniDetachEqu0260', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_338")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_339", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv41616 ： 警察用の中型のバッグを見せる(chr0314 ダスワニ警部)'])
    CallFunction("DadaPlayMotion", ['chr0314', 'AniEv41616', INT(0), LoadVar("VAR_1"), '', 'AniAttachE45evt00', 'AniDetachE45evt00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_339")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_340", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： AniEv42560s ： 座りサンドイッチ持ち'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv42560s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_340")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_341", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： AniEv42561s ： サンドイッチを食べる'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv42561s', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04eat00', 'AniDetachE04eat00', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_341")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_342", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リィン ： AniEv42720 ： 乾杯する'])
    CallFunction("DadaPlayMotion", ['chr0123', 'AniEv42720', INT(0), LoadVar("VAR_1"), '', 'AniAttachG00eat02', 'AniDetachG00eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_342")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_343", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : クロウ ： AniEv42720 ： 乾杯する'])
    CallFunction("DadaPlayMotion", ['chr0124', 'AniEv42720', INT(0), LoadVar("VAR_1"), '', 'AniAttachG00eat02', 'AniDetachG00eat02', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_343")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_344", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv44500 ： ポーカーでトランプを持つ'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv44500', INT(0), LoadVar("VAR_1"), '', 'AniAttachE02kmo01LeftHand', 'AniDetachE02kmo01LeftHand', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_344")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_345", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv44501 ： ポーカーで手札を机の上に出す'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv44501', INT(0), LoadVar("VAR_1"), '', 'AniAttachE02kmo04E02kmo01', 'AniDetachE02kmo04E02kmo01', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_345")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_346", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv47056 ： 車のキーを投げる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv47056', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0465', 'AniDetachEqu0465', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_346")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_347", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アーロン ： AniEv47057 ： 車のキーをキャッチする'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv47057', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0465', 'AniDetachEqu0465', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_347")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_348", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv47057 ： 車のキーをキャッチする(chr0317 ジャック)'])
    CallFunction("DadaPlayMotion", ['chr0317', 'AniEv47057', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0465', 'AniDetachEqu0465', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_348")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_349", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv47060 ： 黒い鍵を取り出す'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv47060', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0466', 'AniDetachEqu0466', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_349")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_350", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv47061 ： 黒い壁の“鍵穴”に黑の鍵を差し込んで回す'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv47061', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0466', 'AniDetachEqu0466', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_350")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_351", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : シメオン ： AniEv47065 ： 黒い鍵を取り出して放り投げる'])
    CallFunction("DadaPlayMotion", ['chr0127', 'AniEv47065', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0466', 'AniDetachEqu0466', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_351")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_352", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv47070 ： 投げられた黒い鍵をキャッチする'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv47070', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0466', 'AniDetachEqu0466', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_352")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_353", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_353")

    JumpWhenFalse("Loc_354", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_355')

    Label("Loc_354")

    JumpWhenFalse("Loc_356", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_357')
    JUMP('Loc_355')

    Label("Loc_356")

    JumpWhenFalse("Loc_358", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_359", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_359")

    JUMP('Loc_355')

    Label("Loc_358")

    JUMP('Loc_312')

    Label("Loc_355")

    JUMP('Loc_357')

    Label("Loc_312")

    JumpWhenFalse("Loc_360", nonequal(Load32(10), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_360")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x233d1
    set_current_function("MO_Gatya")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (Lapis gacha)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions MO_Gatya

    CallFunction("TALK_BEGIN", [or1(INT(512), INT(1024)), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_366")

    JumpWhenFalse("Loc_361", INT(1))
    JumpWhenFalse("Loc_362", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (Lapis gacha)', INT(1)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(6)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_363", LoadResult(0))
    JUMP('Loc_361')

    Label("Loc_363")

    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_2"))
    STORE32(6)

    Label("Loc_362")

    JumpWhenFalse("Loc_364", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("GatyaTestMenu", [])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")

    Label("Loc_364")

    JumpWhenFalse("Loc_365", equal(LoadVar("VAR_1"), INT(1)))
    JUMP('Loc_361')

    Label("Loc_365")

    JUMP('Loc_366')

    Label("Loc_361")

    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("terminate", [INT(65534), INT(1)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x235e6
    set_current_function("GatyaTestMenu")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right rotation', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Left rotation', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting on chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha test 1', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 2', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 3', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 4', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 5', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 6', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgWait3_2result', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwait1Sitwait3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Right rotation', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Left rotation', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting on chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha test 1', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 2', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 3', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 4', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 5', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Gacha Test 6', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgWait3_2result', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwait1Sitwait3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDetachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMgSitwaitAction2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0270', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions GatyaTestMenu

    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Standby 1', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Standby 2', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Andar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Rodar', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Disparar', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Parar de correr', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Rotação direita', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Rotação esquerda', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Dano (desarmado)', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Sentando na cadeira', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Queda', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 1', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 2', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 3', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 4', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 5', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Teste de Gacha 6', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(7)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_close", [INT(0)])
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_367", or2(or2(or2(nonequal(LoadVar("VAR_3"), INT(5)), nonequal(LoadVar("VAR_3"), INT(6))), nonequal(LoadVar("VAR_3"), INT(7))), or3(or3(equal(Load32(7), INT(2)), equal(Load32(7), INT(3))), equal(Load32(7), INT(4)))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), INT(0)])
    CallFunction("chr_update", [INT(65534)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_367")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(7)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_368", or3(LoadResult(0), equal(LoadVar("VAR_3"), INT(100))))
    AssignVar("VAR_6", INT(0))
    STORE32(6)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    POP(24)
    Return()

    Label("Loc_368")

    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_369", equal(LoadVar("VAR_3"), INT(0)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2End', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_369")

    JumpWhenFalse("Loc_370", equal(LoadVar("VAR_3"), INT(1)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWait2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_370")

    JumpWhenFalse("Loc_371", equal(LoadVar("VAR_3"), INT(2)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvWalk', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_371")

    JumpWhenFalse("Loc_372", equal(LoadVar("VAR_3"), INT(3)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvRun', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_372")

    JumpWhenFalse("Loc_373", equal(LoadVar("VAR_3"), INT(4)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvDash', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(1), 'MoveLoop', INT(12)])

    Label("Loc_373")

    JumpWhenFalse("Loc_374", equal(LoadVar("VAR_3"), INT(5)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_374")

    JumpWhenFalse("Loc_375", equal(LoadVar("VAR_3"), INT(6)))
    CallFunction("chr_turn_to", [INT(65534), INT(-90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_375")

    JumpWhenFalse("Loc_376", equal(LoadVar("VAR_3"), INT(7)))
    CallFunction("chr_turn_to", [INT(65534), INT(90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_376")

    JumpWhenFalse("Loc_377", equal(LoadVar("VAR_3"), INT(8)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_377")

    JumpWhenFalse("Loc_378", equal(LoadVar("VAR_3"), INT(9)))
    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_388"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_388")

    Command("SetAnimation", [INT(65534), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    JUMP('Loc_379')

    Label("Loc_378")

    AssignVar("VAR_6", CallerID())
    AssignVar("VAR_7", ReturnAddress("Loc_379"))
    AssignVar("VAR_8", INT(2))
    CallFunction("chr_info", [INT(65534), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_9"), add(LoadResult(0), INT(500))])

    Label("Loc_379")

    JumpWhenFalse("Loc_380", equal(LoadVar("VAR_3"), INT(10)))
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_8", LoadResult(0))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", INT(5))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_6"), LoadVar("VAR_8"), LoadVar("VAR_7"), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniFall', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [INT(65534), INT(2), 'landWait', INT(65534), LoadVar("VAR_8")])
    CallFunction("wait_terminate", [INT(65534), INT(2)])
    POP(12)

    Label("Loc_380")

    JumpWhenFalse("Loc_381", equal(LoadVar("VAR_3"), INT(11)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgWait3_2result', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_381")

    JumpWhenFalse("Loc_382", equal(LoadVar("VAR_3"), INT(12)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgSitwait1Sitwait3', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_382")

    JumpWhenFalse("Loc_383", equal(LoadVar("VAR_3"), INT(13)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgSitwaitAction4', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_383")

    JumpWhenFalse("Loc_384", equal(LoadVar("VAR_3"), INT(14)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgSitwaitAction3', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_384")

    JumpWhenFalse("Loc_385", equal(LoadVar("VAR_3"), INT(15)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgSitwaitAction1', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_385")

    JumpWhenFalse("Loc_386", equal(LoadVar("VAR_3"), INT(16)))
    Command("SetAnimation", [INT(65534), INT(2), 'AniDetachEqu0270', INT(0), INT(0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniEvMgSitwaitAction2', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(65534), INT(2), 'AniAttachEqu0270', INT(0), INT(0), INT(0)])

    Label("Loc_386")

    AssignVar("VAR_6", INT(0))
    SAVERESULT(0)
    POP(24)
    Return()

    compile()

script()