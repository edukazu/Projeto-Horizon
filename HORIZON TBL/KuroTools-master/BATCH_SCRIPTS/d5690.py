from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5690",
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
	name= "FD_BOSS_IN_06",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BOSS_IN_06_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_06_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_06_01_END",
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
	name= "Reinit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_06G_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_06G_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_06G_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_06G_01_01_END",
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
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "screen_blur_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0)],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xfd14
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
#original file addr: 0xfd26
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
#original file addr: 0xfd3c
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
#original file addr: 0xfd52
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
#original file addr: 0xfd7c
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
#original file addr: 0xfd97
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
#original file addr: 0xfdb2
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
#original file addr: 0xfdd2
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
#original file addr: 0xfdfc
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
#original file addr: 0xfe30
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
#original file addr: 0xfe46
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
#original file addr: 0xfe61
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
#original file addr: 0xfe81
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
#original file addr: 0xfea6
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
#original file addr: 0xfec6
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
#original file addr: 0xfef5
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
#original file addr: 0xff24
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
#original file addr: 0xff53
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
#original file addr: 0xff78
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
#original file addr: 0xff9d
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
#original file addr: 0xffb8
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
#original file addr: 0xffce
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
#original file addr: 0xfff3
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
#original file addr: 0x10018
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
#original file addr: 0x1002e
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
#original file addr: 0x10049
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
#original file addr: 0x10056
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
#original file addr: 0x10076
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
#original file addr: 0x100af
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
#original file addr: 0x100ca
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
#original file addr: 0x100e0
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
#original file addr: 0x100ed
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
#original file addr: 0x10104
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
#original file addr: 0x1011a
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
#original file addr: 0x10130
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
#original file addr: 0x10155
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
#original file addr: 0x10170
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
#original file addr: 0x10195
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
#original file addr: 0x101b5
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
#original file addr: 0x101d0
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
#original file addr: 0x101eb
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
#original file addr: 0x1021f
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1025e
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1029d
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102dc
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
#original file addr: 0x102f7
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
#original file addr: 0x10335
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
#original file addr: 0x10355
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
#original file addr: 0x1036b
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
#original file addr: 0x1038a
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
#original file addr: 0x103b1
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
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
#original file addr: 0x10412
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
#original file addr: 0x1042a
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
#original file addr: 0x1044e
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
#original file addr: 0x1045b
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
#original file addr: 0x10468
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
#original file addr: 0x10488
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
#original file addr: 0x104a3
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
#original file addr: 0x104b9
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
#original file addr: 0x104cf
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
#original file addr: 0x104f4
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
#original file addr: 0x1050a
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
#original file addr: 0x1052f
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
#original file addr: 0x1055e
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
#original file addr: 0x10583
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
#original file addr: 0x105da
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
#original file addr: 0x1060e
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
#original file addr: 0x10638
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
#original file addr: 0x1066c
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
#original file addr: 0x10687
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
#original file addr: 0x106ac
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
#original file addr: 0x106ec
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
#original file addr: 0x106f5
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
#original file addr: 0x10729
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
#original file addr: 0x1073f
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
#original file addr: 0x10764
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
#original file addr: 0x1078e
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
#original file addr: 0x107ea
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
#original file addr: 0x10800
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
#original file addr: 0x10820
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
#original file addr: 0x10845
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
#original file addr: 0x1085b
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
#original file addr: 0x10880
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
#original file addr: 0x1088d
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
#original file addr: 0x108a3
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
#original file addr: 0x108b0
    set_current_function("DOF_ON")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 90,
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
#original file addr: 0x1095e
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
#original file addr: 0x118e7
    set_current_function("CHR_SHOW")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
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
#original file addr: 0x11926
    set_current_function("CHR_ERASE")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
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
#original file addr: 0x11965
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x119a7
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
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
#original file addr: 0x11ab8
    set_current_function("EFFECT_PLAY_CHR")
    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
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
#original file addr: 0x11b47
    set_current_function("Init")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d5690_0', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d5690', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_45", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d5690_0'])
    AssignVar("VAR_0", 'Floor１\u3000エネミーセット：\u3000Ａ\u3000')
    POP2(1)

    Label("Loc_45")

    CallFunction("map_load_npc_table", ['t_npc_d5690'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11ba5
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(101), UNDEF(0x0), INT(2885), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_46", LoadResult(0))
    CallFunction("map_set_heal_obj", ['HealObj00', INT(101), INT(2885), INT(0)])

    Label("Loc_46")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11c00
    set_current_function("SB_06G_01_00")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.5199995040893555), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.631999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__060', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/ev3chapter03c__62', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), 'event/ev3grim__040', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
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
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOff', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.125), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.77899932861328), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.9369997978210449), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.771995544433594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(3.2699995040893555), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.84099578857422), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.794998168945312), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.31499993801116943), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.73699951171875), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-3.0129995346069336), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.792999267578125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.2669992446899414), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.381996154785156), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.190000057220459), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.643997192382812), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.7079992294311523), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.912994384765625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.8259997367858887), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.880996704101562), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.9449999332427979), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.70299530029297), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.7039999961853027), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.16399383544922), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-2.3959999084472656), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.14299774169922), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.4549999237060547), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.117996215820312), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(2.3999996185302734), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.625999450683594), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(4.781000137329102), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.86699676513672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(3.5190000534057617), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.86699676513672), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-2.982999801635742), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.39599609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-4.245998382568359), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.066993713378906), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(4.599998474121094), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.96099853515625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.810997009277344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-4.451999664306641), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.576995849609375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-5.156999588012695), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.009994506835938), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(5.138999938964844), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.15899658203125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-3.908999443054199), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.343994140625), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(10.562999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(14.166000366210938), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(26.625), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(10.42599868774414), UNDEF(0x0), FLOAT(322.846923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32354), UNDEF(0x0)],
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
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.756999969482422), UNDEF(0x0), INT(30), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35690), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(510), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_E#M[2]#B_0><K>', UNDEF(0x0), "(Huh...? What's this I'm picking up on...?)", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B_0><K>', UNDEF(0x0), '(Did the Genesis do a rewind...? Nah. If I had', UNDEF(0x0), INT(10), UNDEF(0x0), 'to guess...)', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41295), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3012), UNDEF(0x0), INT(511), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41166), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(511), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.12699997425079346), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(20.14599609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.9449999332427979), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.39299774169922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(3.2209997177124023), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.527999877929688), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.186996459960938), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.3119999170303345), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.0469970703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-3.0099992752075195), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.472999572753906), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.26200008392334), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.13599395751953), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.184000015258789), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.570999145507812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(2.7159996032714844), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.19300079345703), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-1.8309998512268066), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.909996032714844), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.9529998302459717), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.52899932861328), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-1.7089996337890625), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(20.576995849609375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-2.3919992446899414), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.406997680664062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.4549999237060547), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.15399932861328), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(2.4029998779296875), UNDEF(0x0), FLOAT(3.6649999618530273), UNDEF(0x0), FLOAT(20.941993713378906), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(4.781000137329102), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(22.555999755859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(3.5199995040893555), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.560997009277344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-2.989999771118164), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(20.087997436523438), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-4.257999420166016), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(20.28699493408203), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(4.5989990234375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.058998107910156), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(3.991999626159668), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.253997802734375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-4.447999954223633), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.003997802734375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-5.161998748779297), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.16199493408203), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(5.142999649047852), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.03899383544922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-3.9079999923706055), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(21.282997131347656), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.03700000047683716), UNDEF(0x0), FLOAT(4.910999298095703), UNDEF(0x0), FLOAT(20.194000244140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.599998474121094), UNDEF(0x0), FLOAT(12.520000457763672), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.172999382019043), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07999998331069946), UNDEF(0x0), FLOAT(4.98699951171875), UNDEF(0x0), FLOAT(20.18799591064453), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.19999885559082), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8139996528625488), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(191), UNDEF(0x0), INT(3), UNDEF(0x0), 'DroneEffectOn', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32354), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35690), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35690), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.023999996483325958), UNDEF(0x0), FLOAT(5.489999771118164), UNDEF(0x0), FLOAT(10.53499984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.71999740600586), UNDEF(0x0), FLOAT(160.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.22499942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L[0#150w3]#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40911), UNDEF(0x0), '<C1>Ooh, there they are. Heeey! Over heeere!', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeBye', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0><KR>', UNDEF(0x0), 'Well, there goes the tension...', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'Ulrika, was it?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(2503), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.711999893188477), UNDEF(0x0), FLOAT(10.532997131347656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2799999713897705), UNDEF(0x0), FLOAT(177.8399658203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4759998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00415', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[4]#e[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40912), UNDEF(0x0), "<C1>What's good, Agn-or Roll? Gratz on getting this far!", UNDEF(0x0), INT(10), UNDEF(0x0), 'Oh, and shout-out to Ferito-chip, Alt-tab,', UNDEF(0x0), INT(10), UNDEF(0x0), 'To-wifey, Lap-top, and Nana-palooza, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.156999588012695), UNDEF(0x0), FLOAT(4.836999893188477), UNDEF(0x0), FLOAT(23.034996032714844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2399999499320984), UNDEF(0x0), FLOAT(-35.36000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2819995880126953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Ferito-chip...?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Alt-tab...? Is that meant to refer to me?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(18), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0><KR>', UNDEF(0x0), 'Did you riff off my own nickname on purpose, or are', UNDEF(0x0), INT(10), UNDEF(0x0), 'we just on the same wavelength?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.921999931335449), UNDEF(0x0), FLOAT(4.763999938964844), UNDEF(0x0), FLOAT(21.39599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.439998626708984), UNDEF(0x0), FLOAT(-29.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1299996376037598), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(173), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "Lap-top... I'm not too taken with that, but your", UNDEF(0x0), INT(10), UNDEF(0x0), 'name, Ulrika, gets you 94 points on the cuteness', UNDEF(0x0), INT(10), UNDEF(0x0), 'scale!', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_0#B_0><K>', UNDEF(0x0), "That's insanely high...", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(4.806999206542969), UNDEF(0x0), FLOAT(23.925994873046875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.119998931884766), UNDEF(0x0), FLOAT(43.1199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2629995346069336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-4.48699951171875), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(24.0989990234375), UNDEF(0x0), FLOAT(158.88397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-5.161998748779297), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(23.16899871826172), UNDEF(0x0), FLOAT(157.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(169), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), 'Wait... Why am I the only adult lumped in with the', UNDEF(0x0), INT(10), UNDEF(0x0), 'teenagers?!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(63), UNDEF(0x0), '<#E[998]#M_A#B[7]>', UNDEF(0x0), 'Seems about right to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.875), UNDEF(0x0), FLOAT(5.024999618530273), UNDEF(0x0), FLOAT(23.475997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.279998779296875), UNDEF(0x0), FLOAT(53.36000061035156), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6939997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(151), UNDEF(0x0), '<#E_N#M_2#B_0>', UNDEF(0x0), "Hey, focus up. Isn't this one of those snakes with the", UNDEF(0x0), INT(10), UNDEF(0x0), 'fancy letter-numbers?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(152), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Enforcer No. XVIII—I've seen talk of her here and", UNDEF(0x0), INT(10), UNDEF(0x0), 'there on the orbal net recently.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8889999389648438), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(25.64599609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.359996795654297), UNDEF(0x0), FLOAT(-25.43999481201172), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3880000114440918), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "Ooh. Seems this girl's got a pretty unique 'quality' to", UNDEF(0x0), INT(10), UNDEF(0x0), "her voice. And I don't just mean the way it sounds.", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.008999999612569809), UNDEF(0x0), FLOAT(5.743000030517578), UNDEF(0x0), FLOAT(10.445999145507812), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.71999740600586), UNDEF(0x0), FLOAT(-164.32000732421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.370999336242676), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7729997634887695), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L_7#G[7]#M_2#B_0#S_1', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.8799998760223389), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdoroki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40913), UNDEF(0x0), "<C1>I—<w200>bruh, hold up!<w400> Tell me why I'm JUST finding out", UNDEF(0x0), INT(10), UNDEF(0x0), 'about this!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.71099853515625), UNDEF(0x0), FLOAT(4.934999465942383), UNDEF(0x0), FLOAT(23.777000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.356998443603516), UNDEF(0x0), FLOAT(5.309000015258789), UNDEF(0x0), FLOAT(21.964996337890625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.823999404907227), UNDEF(0x0), FLOAT(4.991998672485352), UNDEF(0x0), FLOAT(23.81299591064453), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvOdorokiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_7#G[4]#M_0#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40914), UNDEF(0x0), '<C1>The baby-faced sister with the savage bad-bitch', UNDEF(0x0), INT(10), UNDEF(0x0), 'energy and the icy-fresh holy knight who spits shade', UNDEF(0x0), INT(10), UNDEF(0x0), 'with a smile—two absolute LEGENDS!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#L_7#G[4]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_A#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40915), UNDEF(0x0), '<C1>And the fact you come as a prepackaged set?', UNDEF(0x0), INT(10), UNDEF(0x0), "#Blessed! It's the unspoken bond of understanding", UNDEF(0x0), INT(10), UNDEF(0x0), 'for me!', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.19999885559082), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), 'Oho. Bond of understanding, she says?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(23), UNDEF(0x0), '<#E_L#M_0#B_0><K>', UNDEF(0x0), "There's a shock. Only impression I got from 'em back", UNDEF(0x0), INT(10), UNDEF(0x0), 'in the day was fight after fight with a side of', UNDEF(0x0), INT(10), UNDEF(0x0), 'bickering.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoTeburi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(23), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(151), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0>', UNDEF(0x0), "Hey! We're not as aggro OR buddy-buddy as you're", UNDEF(0x0), INT(10), UNDEF(0x0), "playin' it up to be! Me and him are only together on", UNDEF(0x0), INT(10), UNDEF(0x0), 'this by chance! By! Chance!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiri', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(152), UNDEF(0x0), '<#E_N#M_0#B_0>', UNDEF(0x0), "This 'hashtag blessed' business has me...befuddled.", UNDEF(0x0), INT(10), UNDEF(0x0), 'But responding to one of her kind is likely a waste', UNDEF(0x0), INT(10), UNDEF(0x0), 'of breath.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.004999998956918716), UNDEF(0x0), FLOAT(5.736000061035156), UNDEF(0x0), FLOAT(10.486000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.479999542236328), UNDEF(0x0), FLOAT(159.27996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7259998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.71999740600586), UNDEF(0x0), FLOAT(163.5999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAwase', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[G]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40916), UNDEF(0x0), "<C1>Aww, 'preesh, my guy! ❤", UNDEF(0x0), INT(10), UNDEF(0x0), 'You can slice me up with that frosty-sharp tongue', UNDEF(0x0), INT(10), UNDEF(0x0), 'any day!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAwaseEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40917), UNDEF(0x0), "<C1>B-But then we've got the real MVP...", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRei', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(5.039999008178711), UNDEF(0x0), FLOAT(25.5989990234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.479999542236328), UNDEF(0x0), FLOAT(19.55999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8929998874664307), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.399999618530273), UNDEF(0x0), FLOAT(25.279998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40918), UNDEF(0x0), '<C1>The Silver Princess! Long have I heard tell of thy', UNDEF(0x0), INT(10), UNDEF(0x0), 'cloutful personage!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40919), UNDEF(0x0), '<C1>To make thine acquaintance is, like, the most epic', UNDEF(0x0), INT(10), UNDEF(0x0), 'of honors!', UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "Nay, nay. 'Tis naught so venerable. Pray dispense", UNDEF(0x0), INT(10), UNDEF(0x0), 'with the formalities.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.059999942779541), UNDEF(0x0), FLOAT(4.869998931884766), UNDEF(0x0), FLOAT(22.24199676513672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7199997901916504), UNDEF(0x0), FLOAT(-9.039997100830078), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.3979997634887695), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_8#M_A#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Wh-When did this turn into a period piece...?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[99N]#M_2#B[3]>', UNDEF(0x0), "You know her; she'll just roll with whatever you throw", UNDEF(0x0), INT(10), UNDEF(0x0), 'without missing a beat.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.743999481201172), UNDEF(0x0), FLOAT(5.115999221801758), UNDEF(0x0), FLOAT(21.307998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.919998168945312), UNDEF(0x0), FLOAT(34.519989013671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8379998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), '<#E[998[autoE8]]#M_2#B_0>', UNDEF(0x0), 'Did you two seriously learn under the same master?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookaki', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E[G]#M_A#B_0>', UNDEF(0x0), "That's...something I'd like to ask, myself.", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "I think they call this 'matching each other's freak'...", UNDEF(0x0), INT(10), UNDEF(0x0), "But back to business, isn't it your job to protect this", UNDEF(0x0), INT(10), UNDEF(0x0), 'domain?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.01499999687075615), UNDEF(0x0), FLOAT(5.689998626708984), UNDEF(0x0), FLOAT(10.441997528076172), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.479995727539062), UNDEF(0x0), FLOAT(168.27996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5239992141723633), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.019999995827674866), UNDEF(0x0), FLOAT(5.722999572753906), UNDEF(0x0), FLOAT(10.451000213623047), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.279998779296875), UNDEF(0x0), FLOAT(170.3599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.993000030517578), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(5.761999130249023), UNDEF(0x0), FLOAT(10.548999786376953), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvReiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40920), UNDEF(0x0), '<C1>Whoops... Meeting the best boi AND girls of', UNDEF(0x0), INT(10), UNDEF(0x0), 'my dreams got me acting unwise.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[3#220w2[autoE2]]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40921), UNDEF(0x0), "<C1>Now that you're here, tho, I can't pass up a chance to", UNDEF(0x0), INT(10), UNDEF(0x0), 'have my Goddess-tier faves flex their stuff.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1979999542236328), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(20.993995666503906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.4799998998641968), UNDEF(0x0), FLOAT(3.880000114440918), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.583999633789062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.239999771118164), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.611000061035156), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteSiriEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.417999267578125), UNDEF(0x0), FLOAT(6.292999267578125), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0009999996982514858), UNDEF(0x0), FLOAT(12.298999786376953), UNDEF(0x0), FLOAT(6.327999114990234), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.55999755859375), UNDEF(0x0), FLOAT(-179.51995849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.184000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.010999999940395355), UNDEF(0x0), FLOAT(12.174999237060547), UNDEF(0x0), FLOAT(6.268999099731445), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.399993896484375), UNDEF(0x0), FLOAT(-179.9599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.697999954223633), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.837997436523438), UNDEF(0x0), FLOAT(7.250999450683594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.417999267578125), UNDEF(0x0), FLOAT(6.292999267578125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[2,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00420', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_0#G[3]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40922), UNDEF(0x0), "<C1>That's your cue, kween! Say hello to <C5>Hyped-Up", UNDEF(0x0), INT(10), UNDEF(0x0), 'Blinged-Out Concherita</C>!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.340999960899353), UNDEF(0x0), FLOAT(3.6040000915527344), UNDEF(0x0), FLOAT(14.760997772216797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.159999847412109), UNDEF(0x0), FLOAT(157.91998291015625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4189996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(25.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2609999179840088), UNDEF(0x0), FLOAT(6.062999725341797), UNDEF(0x0), FLOAT(15.877998352050781), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.680000305175781), UNDEF(0x0), FLOAT(148.15997314453125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.076000213623047), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.13799995183944702), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.97100067138672), UNDEF(0x0), FLOAT(180.07000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.8619999885559082), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.423995971679688), UNDEF(0x0), FLOAT(179.8070068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(4.322999954223633), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.120994567871094), UNDEF(0x0), FLOAT(195.323974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.0149993896484375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.94499969482422), UNDEF(0x0), FLOAT(187.02899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.3109999895095825), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.916000366210938), UNDEF(0x0), FLOAT(180.06396484375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-4.2649993896484375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.222999572753906), UNDEF(0x0), FLOAT(164.06298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.870999336242676), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.785995483398438), UNDEF(0x0), FLOAT(186.08294677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.5239996910095215), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.649993896484375), UNDEF(0x0), FLOAT(177.302001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(3.508999824523926), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.291000366210938), UNDEF(0x0), FLOAT(194.69097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-2.555999755859375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.711997985839844), UNDEF(0x0), FLOAT(170.219970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.8919999599456787), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.50499725341797), UNDEF(0x0), FLOAT(179.85595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-2.852999687194824), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.81800079345703), UNDEF(0x0), FLOAT(164.0899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-4.409999847412109), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.751998901367188), UNDEF(0x0), FLOAT(159.97698974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-1.0190000534057617), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.47899627685547), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(2.4119997024536133), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.636993408203125), UNDEF(0x0), FLOAT(192.2509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(6.772998809814453), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.06999969482422), UNDEF(0x0), FLOAT(200.5780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(4.628999710083008), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.84099578857422), UNDEF(0x0), FLOAT(201.6259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-5.47599983215332), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.368995666503906), UNDEF(0x0), FLOAT(160.81298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-8.199996948242188), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.43499755859375), UNDEF(0x0), FLOAT(150.64996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(7.317998886108398), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.1199951171875), UNDEF(0x0), FLOAT(205.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(5.805999755859375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.149993896484375), UNDEF(0x0), FLOAT(202.9530029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-6.706998825073242), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.591995239257812), UNDEF(0x0), FLOAT(158.88397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-8.43899917602539), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.154998779296875), UNDEF(0x0), FLOAT(157.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(8.005996704101562), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.08899688720703), UNDEF(0x0), FLOAT(198.37396240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-6.934999465942383), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.99799346923828), UNDEF(0x0), FLOAT(154.23895263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(62990), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41261), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2529997825622559), UNDEF(0x0), FLOAT(4.767999649047852), UNDEF(0x0), FLOAT(26.009994506835938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.1999998092651367), UNDEF(0x0), FLOAT(19.23999786376953), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.11199951171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.23699951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(25.55999755859375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.679999828338623), UNDEF(0x0), FLOAT(24.639999389648438), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.716999053955078), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><KR>', UNDEF(0x0), "I-I wasn't sure what to expect, just based on the", UNDEF(0x0), INT(10), UNDEF(0x0), 'name...', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), "It's a vulpine cryptid... Or spirit beast, rather!", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(24), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), "A female one, presumably... Though that's far from", UNDEF(0x0), INT(10), UNDEF(0x0), 'the issue at hand!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10499998927116394), UNDEF(0x0), FLOAT(6.454999923706055), UNDEF(0x0), FLOAT(17.042999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-18.719993591308594), UNDEF(0x0), FLOAT(169.719970703125), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.184999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.11100000143051147), UNDEF(0x0), FLOAT(6.022998809814453), UNDEF(0x0), FLOAT(17.156997680664062), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.7239990234375), UNDEF(0x0), FLOAT(165.13897705078125), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.613998413085938), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(11.442996978759766), UNDEF(0x0), FLOAT(6.688999176025391), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'bvis3_m3016', UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'Could this be the spiritual data that professor', UNDEF(0x0), INT(10), UNDEF(0x0), 'mentioned keeping in reserve last time?!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), "It's probably a top pick from the database compiled", UNDEF(0x0), INT(10), UNDEF(0x0), 'by the Thirteen Factories!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62), UNDEF(0x0), '<#E_6#M_2#B_0><KR>', UNDEF(0x0), 'Yes. This is the paranormal being that once defiled a', UNDEF(0x0), INT(10), UNDEF(0x0), 'capital city of the East!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), "Doesn't seem to be the nine-tailed type... Still, its", UNDEF(0x0), INT(10), UNDEF(0x0), 'aura is anything but ordinary!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.004999998956918716), UNDEF(0x0), FLOAT(13.59499740600586), UNDEF(0x0), FLOAT(6.677000045776367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-22.31999969482422), UNDEF(0x0), FLOAT(161.91998291015625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4639997482299805), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8829994201660156), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00425', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[4]#e[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40923), UNDEF(0x0), '<C1>Oh, she is LITERALLY giving gatekeep girlboss!', UNDEF(0x0), INT(10), UNDEF(0x0), "And I'll be vibing things up from the sidelines, too!", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_0#G[3]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40924), UNDEF(0x0), "<C1>Don't think of it as just roleplaying. Let's <C6>wild out</C>", UNDEF(0x0), INT(10), UNDEF(0x0), "and fuel each other's hustle!", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.1369999647140503), UNDEF(0x0), FLOAT(5.094999313354492), UNDEF(0x0), FLOAT(25.85199737548828), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.799999237060547), UNDEF(0x0), FLOAT(17.839996337890625), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0390000343322754), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.11699998378753662), UNDEF(0x0), FLOAT(5.11199951171875), UNDEF(0x0), FLOAT(25.8489990234375), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.278999328613281), UNDEF(0x0), FLOAT(21.59600067138672), UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.190999984741211), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_0#B_0>', UNDEF(0x0), 'Hah... No skin off our backs! You wanna jam that', UNDEF(0x0), INT(10), UNDEF(0x0), 'bad, then get ready to rock!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_2#B_0><K>', UNDEF(0x0), 'Tamaam! We strike as one, in fierce harmony!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_2#M_0#B_0><KR>', UNDEF(0x0), 'Heehee. Time to make some music to die for!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0299999937415123), UNDEF(0x0), FLOAT(6.083000183105469), UNDEF(0x0), FLOAT(17.225997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.366996765136719), UNDEF(0x0), FLOAT(171.69696044921875), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.326000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10400000214576721), UNDEF(0x0), FLOAT(5.829999923706055), UNDEF(0x0), FLOAT(17.31800079345703), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.638999938964844), UNDEF(0x0), FLOAT(170.333984375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.604000091552734), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.199996948242188), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAPL00', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Head', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41110), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_06G_01_00

    CallFunction("EVENT_BEGIN", [INT(2048)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), add(FLOAT(0.7039999961853027), FLOAT(4.064998626708984)), add(FLOAT(-24.93499755859375), INT(50)), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.5199995040893555), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.631999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__060', INT(1)])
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
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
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
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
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
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOff'])
    CallFunction("CHR_ERASE", [INT(62990)])
    CallFunction("CHR_ERASE", [INT(62991)])
    CallFunction("chr_set_flag", [INT(191), INT(8)])
    CallFunction("chr_set_alpha", [INT(62990), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.125), FLOAT(3.564999580383301), FLOAT(21.77899932861328), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.9369997978210449), FLOAT(3.564999580383301), FLOAT(23.771995544433594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(3.2699995040893555), FLOAT(3.564999580383301), FLOAT(26.84099578857422), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.4839997291564941), FLOAT(3.564999580383301), FLOAT(25.794998168945312), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.31499993801116943), FLOAT(3.564999580383301), FLOAT(26.73699951171875), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-3.0129995346069336), FLOAT(3.564999580383301), FLOAT(26.792999267578125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(2.2669992446899414), FLOAT(3.564999580383301), FLOAT(27.381996154785156), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.190000057220459), FLOAT(3.564999580383301), FLOAT(28.643997192382812), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(2.7079992294311523), FLOAT(3.564999580383301), FLOAT(24.912994384765625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-1.8259997367858887), FLOAT(3.564999580383301), FLOAT(25.880996704101562), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(0.9449999332427979), FLOAT(3.564999580383301), FLOAT(28.70299530029297), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-1.7039999961853027), FLOAT(3.564999580383301), FLOAT(23.16399383544922), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-2.3959999084472656), FLOAT(3.564999580383301), FLOAT(24.14299774169922), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-0.4549999237060547), FLOAT(3.564999580383301), FLOAT(25.117996215820312), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(2.3999996185302734), FLOAT(3.564999580383301), FLOAT(22.625999450683594), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(4.781000137329102), FLOAT(3.564999580383301), FLOAT(24.86699676513672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(3.5190000534057617), FLOAT(3.564999580383301), FLOAT(23.86699676513672), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-2.982999801635742), FLOAT(3.564999580383301), FLOAT(22.39599609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-4.245998382568359), FLOAT(3.564999580383301), FLOAT(23.066993713378906), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(4.599998474121094), FLOAT(3.564999580383301), FLOAT(22.96099853515625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(3.989999771118164), FLOAT(3.564999580383301), FLOAT(25.810997009277344), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-4.451999664306641), FLOAT(3.564999580383301), FLOAT(27.576995849609375), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-5.156999588012695), FLOAT(3.564999580383301), FLOAT(26.009994506835938), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(5.138999938964844), FLOAT(3.564999580383301), FLOAT(27.15899658203125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-3.908999443054199), FLOAT(3.564999580383301), FLOAT(24.343994140625), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(0.0), FLOAT(3.564999580383301), FLOAT(10.562999725341797), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(0.0), FLOAT(3.564999580383301), FLOAT(14.166000366210938), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(26.625), FLOAT(3.564999580383301), FLOAT(10.42599868774414), FLOAT(322.846923828125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(1), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(20), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(21), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(63), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(169), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(23), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(17), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(18), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(173), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(24), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(8), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(62), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(151), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("chr_look_pos", [INT(152), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("flag", [INT(32310)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32354)])
    JumpWhenFalse("Loc_47", or2(TopVar("VAR_0"), LoadResult(0)))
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
    CallFunction("CHR_ERASE", [INT(151)])
    CallFunction("CHR_ERASE", [INT(152)])
    CallFunction("CHR_ERASE", [INT(191)])
    CallFunction("camera_distance", [FLOAT(6.756999969482422), INT(30), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35690)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3011), INT(510), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_48", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(0), '<#E_E#M[2]#B_0><K>', '(Hã...? O que é isso que estou captando...?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B_0><K>', '(O Genesis fez um rewind...? Não. Se eu tivesse', INT(10), 'que chutar...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_48")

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
    CallFunction("CHR_SHOW", [INT(1)])
    CallFunction("CHR_SHOW", [INT(2)])
    CallFunction("CHR_SHOW", [INT(3)])
    CallFunction("CHR_SHOW", [INT(6)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("CHR_SHOW", [INT(10)])
    CallFunction("CHR_SHOW", [INT(5)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("CHR_SHOW", [INT(19)])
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
    CallFunction("CHR_SHOW", [INT(151)])
    CallFunction("CHR_SHOW", [INT(152)])
    CallFunction("CHR_SHOW", [INT(191)])
    CallFunction("wait", [INT(1)])

    Label("Loc_47")

    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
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
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("chr_move_to", [INT(0), FLOAT(-0.12699997425079346), FLOAT(3.564999580383301), FLOAT(20.14599609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(0.9449999332427979), FLOAT(3.564999580383301), FLOAT(21.39299774169922), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(3.2209997177124023), FLOAT(3.564999580383301), FLOAT(23.527999877929688), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(3), FLOAT(1.4839997291564941), FLOAT(3.564999580383301), FLOAT(23.186996459960938), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(0.3119999170303345), FLOAT(3.564999580383301), FLOAT(24.0469970703125), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(5), FLOAT(-3.0099992752075195), FLOAT(3.564999580383301), FLOAT(23.472999572753906), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(2.26200008392334), FLOAT(3.564999580383301), FLOAT(24.13599395751953), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(-1.184000015258789), FLOAT(3.564999580383301), FLOAT(24.570999145507812), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(10), FLOAT(2.7159996032714844), FLOAT(3.564999580383301), FLOAT(22.19300079345703), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(-1.8309998512268066), FLOAT(3.564999580383301), FLOAT(22.909996032714844), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(12), FLOAT(0.9529998302459717), FLOAT(3.564999580383301), FLOAT(25.52899932861328), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(17), FLOAT(-1.7089996337890625), FLOAT(3.564999580383301), FLOAT(20.576995849609375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(18), FLOAT(-2.3919992446899414), FLOAT(3.564999580383301), FLOAT(21.406997680664062), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(19), FLOAT(-0.4549999237060547), FLOAT(3.564999580383301), FLOAT(22.15399932861328), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(20), FLOAT(2.4029998779296875), FLOAT(3.6649999618530273), FLOAT(20.941993713378906), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(21), FLOAT(4.781000137329102), FLOAT(3.564999580383301), FLOAT(22.555999755859375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(22), FLOAT(3.5199995040893555), FLOAT(3.564999580383301), FLOAT(21.560997009277344), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(23), FLOAT(-2.989999771118164), FLOAT(3.564999580383301), FLOAT(20.087997436523438), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(24), FLOAT(-4.257999420166016), FLOAT(3.564999580383301), FLOAT(20.28699493408203), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(62), FLOAT(4.5989990234375), FLOAT(3.564999580383301), FLOAT(21.058998107910156), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(63), FLOAT(3.991999626159668), FLOAT(3.564999580383301), FLOAT(23.253997802734375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(151), FLOAT(-4.447999954223633), FLOAT(3.564999580383301), FLOAT(24.003997802734375), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(152), FLOAT(-5.161998748779297), FLOAT(3.564999580383301), FLOAT(23.16199493408203), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(169), FLOAT(5.142999649047852), FLOAT(3.564999580383301), FLOAT(24.03899383544922), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("chr_move_to", [INT(173), FLOAT(-3.9079999923706055), FLOAT(3.564999580383301), FLOAT(21.282997131347656), FLOAT(1.0), INT(1), INT(67108864)])
    CallFunction("wait", [INT(0)])
    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_65"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(0), LoadResult(0)])

    Label("Loc_65")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_66"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(1), LoadResult(0)])

    Label("Loc_66")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_67"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(2), LoadResult(0)])

    Label("Loc_67")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_68"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(3), LoadResult(0)])

    Label("Loc_68")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_69"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(6), LoadResult(0)])

    Label("Loc_69")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_70"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(4), LoadResult(0)])

    Label("Loc_70")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_71"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(10), LoadResult(0)])

    Label("Loc_71")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_72"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(5), LoadResult(0)])

    Label("Loc_72")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_73"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(11), LoadResult(0)])

    Label("Loc_73")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_74"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(8), LoadResult(0)])

    Label("Loc_74")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_75"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(12), LoadResult(0)])

    Label("Loc_75")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_76"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(62), LoadResult(0)])

    Label("Loc_76")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_77"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(20), LoadResult(0)])

    Label("Loc_77")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_78"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(22), LoadResult(0)])

    Label("Loc_78")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_79"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(21), LoadResult(0)])

    Label("Loc_79")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_80"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(63), LoadResult(0)])

    Label("Loc_80")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_81"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(169), LoadResult(0)])

    Label("Loc_81")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_82"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(23), LoadResult(0)])

    Label("Loc_82")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_83"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(17), LoadResult(0)])

    Label("Loc_83")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_84"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(18), LoadResult(0)])

    Label("Loc_84")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_85"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(173), LoadResult(0)])

    Label("Loc_85")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_86"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(24), LoadResult(0)])

    Label("Loc_86")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_87"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(151), LoadResult(0)])

    Label("Loc_87")

    AssignVar("VAR_0", CallerID())
    AssignVar("VAR_1", ReturnAddress("Loc_88"))
    AssignVar("VAR_2", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_3"), INT(152), LoadResult(0)])

    Label("Loc_88")

    CallFunction("camera_lookat", [FLOAT(-0.03700000047683716), FLOAT(4.910999298095703), FLOAT(20.194000244140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.599998474121094), FLOAT(12.520000457763672), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.172999382019043), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.07999998331069946), FLOAT(4.98699951171875), FLOAT(20.18799591064453), INT(4), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.19999885559082), FLOAT(10.0), FLOAT(-0.0), INT(4), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8139996528625488), INT(4), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    Command("SetAnimation", [INT(191), INT(3), 'DroneEffectOn'])
    CallFunction("flag", [INT(32310)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32354)])
    JumpWhenFalse("Loc_49", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35690)])
    CallFunction("fade_in", [FLOAT(1.0), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    JUMP('Loc_50')

    Label("Loc_49")

    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35690)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_50")

    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(8), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("camera_lookat", [FLOAT(0.023999996483325958), FLOAT(5.489999771118164), FLOAT(10.53499984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.71999740600586), FLOAT(160.3599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.22499942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), '<#L[0#150w3]#G[2]#M_0#B_0>', INT(11), INT(40911), '<C1>Ooh, lá estão eles. Eiiita! Aquiii ó!'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvByeBye', INT(-1), INT(1), INT(64)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0><KR>', 'Bom, lá se vai a tensão...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0><KR>', 'Ulrika, né?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("SOUND_PLAY_BGM", [INT(2503), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("camera_lookat", [FLOAT(-0.0009999996982514858), FLOAT(5.711999893188477), FLOAT(10.532997131347656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.2799999713897705), FLOAT(177.8399658203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4759998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00415'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("Cmd_text_06", [INT(182), '<#E[4]#e[3]#M_0#B_0>', INT(11), INT(40912), '<C1>Qual é a boa, Agne-sinha? Parabéns por chegarem longe!', INT(10), 'Ah, e um salve pra Feri-top, Alt-tab,', INT(10), 'To-waifu, Lap-top e Nana-palooza também!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(4.156999588012695), FLOAT(4.836999893188477), FLOAT(23.034996032714844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.2399999499320984), FLOAT(-35.36000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2819995880126953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(20), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(62), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(173), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(151), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(182), '#E_0#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait'])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(21), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(63), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', 'Feri-top...?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvSian'])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_2#B_0>', 'Alt-tab...? Isso é pra ser eu?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(18), '<#L_0#G[2]#M_0#B_0><KR>', 'Você copiou meu apelido de propósito, ou será que', INT(10), 'a gente tá na mesma sintonia?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-3.921999931335449), FLOAT(4.763999938964844), FLOAT(21.39599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.439998626708984), FLOAT(-29.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1299996376037598), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(173), '<#E[3]#M_2#B_0>', 'Lap-top... Não gostei muito disso, mas seu', INT(10), 'nome, Ulrika, ganha 94 pontos na escala de', INT(10), 'fofura!'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(173), '#E_2#M_0#B_0'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_0#B_0><K>', 'Isso é insanamente alto...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(4.784999847412109), FLOAT(4.806999206542969), FLOAT(23.925994873046875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.119998931884766), FLOAT(43.1199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2629995346069336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-4.48699951171875), FLOAT(3.564999580383301), FLOAT(24.0989990234375), FLOAT(158.88397216796875)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-5.161998748779297), FLOAT(3.564999580383301), FLOAT(23.16899871826172), FLOAT(157.8709716796875)])
    Command("Cmd_text_06", [INT(169), '<#L_7#G[4]#M_2#B_0>', 'Pera... Por que eu sou o único adulto no meio dos', INT(10), 'adolescentes?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(63), '<#E[998]#M_A#B[7]>', 'Me parece bem certo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-4.875), FLOAT(5.024999618530273), FLOAT(23.475997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.279998779296875), FLOAT(53.36000061035156), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6939997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(151), '<#E_N#M_2#B_0>', 'Ei, foco. Essa não é uma daquelas cobras com os', INT(10), 'números romanos chiques?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(152), '<#E_2#M_2#B_0>', 'Executora Nº XVIII — Vi falarem dela aqui e', INT(10), 'ali na rede orbal recentemente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.8889999389648438), FLOAT(5.0), FLOAT(25.64599609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.359996795654297), FLOAT(-25.43999481201172), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3880000114440918), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvUdegumiF'])
    Command("Cmd_text_06", [INT(12), '<#L_0#G[2]#M_0#B_0>', 'Ooh. Parece que essa garota tem uma "qualidade" bem única', INT(10), 'na voz dela. E não digo só pelo som.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.008999999612569809), FLOAT(5.743000030517578), FLOAT(10.445999145507812), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.71999740600586), FLOAT(-164.32000732421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.370999336242676), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7729997634887695), INT(15), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(182), '#L_7#G[7]#M_2#B_0#S_1'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("EMO_BIKHATE", [INT(191), INT(0), FLOAT(0.8799998760223389), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvOdoroki'])
    Command("Cmd_text_06", [INT(182), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(40913), '<C1>Eu—<w200>mano, peraí!<w400> Me diz por que eu SÓ tô descobrindo', INT(10), 'isso agora!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.71099853515625), FLOAT(4.934999465942383), FLOAT(23.777000427246094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-5.356998443603516), FLOAT(5.309000015258789), FLOAT(21.964996337890625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-4.823999404907227), FLOAT(4.991998672485352), FLOAT(23.81299591064453), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvSianEnd'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvRyoteSiriEnd'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvOdorokiEnd'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(182), '<#L_7#G[4]#M_0#B_0#S_1>', INT(11), INT(40914), '<C1>A irmãzinha com cara de bebê e energia de', INT(10), 'patroa braba e o cavaleiro sagrado gélido que debocha', INT(10), 'sorrindo — duas LENDAS absolutas!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_51", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(2.799999237060547)])
    JUMP('Loc_52')

    Label("Loc_51")

    CallFunction("wait", [FLOAT(2.1999998092651367)])

    Label("Loc_52")

    CallFunction("chr_face", [INT(151), '#L_7#G[4]#M_2#B_0'])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvTekosiEnd', FLOAT(0.3999999761581421)])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_53", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(3.799999237060547)])
    JUMP('Loc_54')

    Label("Loc_53")

    CallFunction("wait", [FLOAT(1.799999713897705)])

    Label("Loc_54")

    CallFunction("chr_face", [INT(152), '#E_A#M_2#B_0'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_55", equal(LoadResult(0), INT(1)))
    CallFunction("wait", [FLOAT(4.299999237060547)])
    JUMP('Loc_56')

    Label("Loc_55")

    CallFunction("wait", [FLOAT(2.5)])

    Label("Loc_56")

    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_2#M_0#B_0>', INT(11), INT(40915), '<C1>E o fato de vocês virem num pacote completo?', INT(10), '#Abençoada! É o vínculo tácito de entendimento', INT(10), 'pra mim!'])
    CallFunction("wait", [FLOAT(7.19999885559082)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_0#B_0><K>', 'Oho. Vínculo de entendimento, ela diz?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(23), '<#E_L#M_0#B_0><K>', 'Que choque. A única impressão que tive deles no', INT(10), 'passado era briga atrás de briga com uma dose de', INT(10), 'discussão.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvKintyoTeburi', FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(151), INT(23), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(151), '<#L_7#G[4]#M_6#B_0>', 'Ei! A gente não é nem tão agressivo NEM tão amiguinho', INT(10), 'quanto você tá pintando! Eu e ele só estamos juntos', INT(10), 'nessa por acaso! Por! Acaso!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvRyoteSiri'])
    Command("Cmd_text_06", [INT(152), '<#E_N#M_0#B_0>', 'Esse negócio de "hashtag abençoada" me deixa... confuso.', INT(10), 'Mas responder a alguém da laia dela provavelmente é perda', INT(10), 'de tempo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.004999998956918716), FLOAT(5.736000061035156), FLOAT(10.486000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.479999542236328), FLOAT(159.27996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.7259998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.71999740600586), FLOAT(163.5999755859375), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvRyoteAwase'])
    Command("Cmd_text_06", [INT(182), '<#E[G]#M_0#B_0>', INT(11), INT(40916), '<C1>Awn, valeu, meu chapa! ❤', INT(10), 'Pode me fatiar com essa língua afiada e gélida', INT(10), 'qualquer dia!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvRyoteAwaseEnd'])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(182), '<#E_8#M_0#B_0>', INT(11), INT(40917), '<C1>M-Mas aí nós temos a verdadeira MVP...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(182), '#E[3]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvRei', INT(-1), FLOAT(1.299999713897705)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(0.9289999008178711), FLOAT(5.039999008178711), FLOAT(25.5989990234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.479999542236328), FLOAT(19.55999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8929998874664307), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.399999618530273), FLOAT(25.279998779296875), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(182), '<#E[7]#M_2#B_0>', INT(11), INT(40918), '<C1>A Princesa Prateada! Há muito ouço falar de vossa', INT(10), 'personagem cheia de moral!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_57", equal(LoadResult(0), INT(1)))
    JUMP('Loc_58')

    Label("Loc_57")

    CallFunction("wait", [FLOAT(5.5)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])

    Label("Loc_58")

    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[7]#M_2#B_0>', INT(11), INT(40919), '<C1>Conhecê-la é, tipo, a honra mais épica', INT(10), 'de todas!'])
    CallFunction("sound_get_voice_language", [])
    JumpWhenFalse("Loc_59", equal(LoadResult(0), INT(1)))
    JUMP('Loc_60')

    Label("Loc_59")

    CallFunction("wait", [FLOAT(2.8999996185302734)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])

    Label("Loc_60")

    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvUdegumiFEnd'])
    Command("Cmd_text_06", [INT(12), '<#E[5]#M_0#B_0>', 'Não, não. Não é nada tão venerável. Peço que dispense', INT(10), 'as formalidades.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.059999942779541), FLOAT(4.869998931884766), FLOAT(22.24199676513672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.7199997901916504), FLOAT(-9.039997100830078), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.3979997634887695), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(15.0), FLOAT(3.0)])
    CallFunction("chr_face", [INT(20), '#E_8#M_A#B[3]'])
    CallFunction("chr_face", [INT(63), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(22), INT(12), FLOAT(0.5)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Q-Quando foi que isso virou um drama de época...?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(3), '<#E[99N]#M_2#B[3]>', 'Você conhece ela; ela entra na onda do que jogarem', INT(10), 'sem perder o ritmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.743999481201172), FLOAT(5.115999221801758), FLOAT(21.307998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.919998168945312), FLOAT(34.519989013671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8379998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(22), INT(20), FLOAT(0.6999998092651367)])
    Command("Cmd_text_06", [INT(22), '<#E[998[autoE8]]#M_2#B_0>', 'Vocês dois aprenderam mesmo com o mesmo mestre?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvHookaki'])
    Command("Cmd_text_06", [INT(20), '<#E[G]#M_A#B_0>', 'Isso é... algo que eu gostaria de perguntar também.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'Acho que chamam isso de "igualar a loucura um do outro"...', INT(10), 'Mas voltando aos negócios, não é seu trabalho proteger este', INT(10), 'domínio?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.01499999687075615), FLOAT(5.689998626708984), FLOAT(10.441997528076172), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.479995727539062), FLOAT(168.27996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.5239992141723633), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.019999995827674866), FLOAT(5.722999572753906), FLOAT(10.451000213623047), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-16.279998779296875), FLOAT(170.3599853515625), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.993000030517578), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_pos", [INT(22), FLOAT(-0.0009999996982514858), FLOAT(5.761999130249023), FLOAT(10.548999786376953), FLOAT(0.5)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvReiEnd', INT(-1), FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    Command("Cmd_text_06", [INT(182), '<#E_E#M_2#B_0>', INT(11), INT(40920), '<C1>Opa... Encontrar o best boy E as garotas dos', INT(10), 'meus sonhos me deixou meio boba.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E[3#220w2[autoE2]]#M_4#B_0>', INT(11), INT(40921), '<C1>Mas agora que vocês tão aqui, não posso perder a chance', INT(10), 'de ver meus favoritos nível Deusa mostrarem o que sabem.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.1979999542236328), FLOAT(4.785999298095703), FLOAT(20.993995666503906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.4799998998641968), FLOAT(3.880000114440918), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(12.583999633789062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.239999771118164), FLOAT(3.0), FLOAT(-0.0), INT(7), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.611000061035156), INT(7), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(4.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvKintyoEnd'])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvRyoteSiriEnd'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiEnd'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvTekosiRyoteEnd'])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_0#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(8), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(17), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(18), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(23), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_to", [INT(191), FLOAT(0.0), FLOAT(10.417999267578125), FLOAT(6.292999267578125), FLOAT(5.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(191), INT(2), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(151), INT(191), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(152), INT(191), FLOAT(0.5)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(-0.0009999996982514858), FLOAT(12.298999786376953), FLOAT(6.327999114990234), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.55999755859375), FLOAT(-179.51995849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.184000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.010999999940395355), FLOAT(12.174999237060547), FLOAT(6.268999099731445), INT(5), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.399993896484375), FLOAT(-179.9599609375), FLOAT(-0.0), INT(5), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.697999954223633), INT(5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_stop_move", [INT(191), INT(0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(0.0), FLOAT(9.837997436523438), FLOAT(7.250999450683594), FLOAT(0.0)])
    CallFunction("chr_move_to", [INT(191), FLOAT(0.0), FLOAT(10.417999267578125), FLOAT(6.292999267578125), FLOAT(3.0), INT(0), INT(64)])
    CallFunction("chr_set_move_easing", [INT(191), INT(0), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_stop_bgm", [INT(8), INT(0)])
    CallFunction("chr_face", [INT(191), '#L[2,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00420'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("mes_set_auto", [INT(1)])
    Command("Cmd_text_06", [INT(182), '<#L_0#G[3]#M_4#B_0>', INT(11), INT(40922), '<C1>É a sua deixa, rainha! Digam olá para <C5>Concherita', INT(10), 'Ostentação no Hype</C>!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat", [FLOAT(-0.340999960899353), FLOAT(3.6040000915527344), FLOAT(14.760997772216797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.159999847412109), FLOAT(157.91998291015625), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4189996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(25.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.2609999179840088), FLOAT(6.062999725341797), FLOAT(15.877998352050781), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.680000305175781), FLOAT(148.15997314453125), FLOAT(3.0), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(11.076000213623047), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(5.0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.5), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.13799995183944702), FLOAT(3.564999580383301), FLOAT(25.97100067138672), FLOAT(180.07000732421875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.8619999885559082), FLOAT(3.564999580383301), FLOAT(27.423995971679688), FLOAT(179.8070068359375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(4.322999954223633), FLOAT(3.564999580383301), FLOAT(30.120994567871094), FLOAT(195.323974609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(2.0149993896484375), FLOAT(3.564999580383301), FLOAT(28.94499969482422), FLOAT(187.02899169921875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.3109999895095825), FLOAT(3.564999580383301), FLOAT(29.916000366210938), FLOAT(180.06396484375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-4.2649993896484375), FLOAT(3.564999580383301), FLOAT(30.222999572753906), FLOAT(164.06298828125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(2.870999336242676), FLOAT(3.564999580383301), FLOAT(30.785995483398438), FLOAT(186.08294677734375)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.5239996910095215), FLOAT(3.564999580383301), FLOAT(31.649993896484375), FLOAT(177.302001953125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(3.508999824523926), FLOAT(3.564999580383301), FLOAT(28.291000366210938), FLOAT(194.69097900390625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-2.555999755859375), FLOAT(3.564999580383301), FLOAT(29.711997985839844), FLOAT(170.219970703125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(0.8919999599456787), FLOAT(3.564999580383301), FLOAT(31.50499725341797), FLOAT(179.85595703125)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-2.852999687194824), FLOAT(3.564999580383301), FLOAT(26.81800079345703), FLOAT(164.0899658203125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-4.409999847412109), FLOAT(3.564999580383301), FLOAT(27.751998901367188), FLOAT(159.97698974609375)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-1.0190000534057617), FLOAT(3.564999580383301), FLOAT(28.47899627685547), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(2.4119997024536133), FLOAT(3.564999580383301), FLOAT(26.636993408203125), FLOAT(192.2509765625)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(6.772998809814453), FLOAT(3.564999580383301), FLOAT(28.06999969482422), FLOAT(200.5780029296875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(4.628999710083008), FLOAT(3.564999580383301), FLOAT(26.84099578857422), FLOAT(201.6259765625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-5.47599983215332), FLOAT(3.564999580383301), FLOAT(26.368995666503906), FLOAT(160.81298828125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-8.199996948242188), FLOAT(3.564999580383301), FLOAT(26.43499755859375), FLOAT(150.64996337890625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(7.317998886108398), FLOAT(3.564999580383301), FLOAT(26.1199951171875), FLOAT(205.9749755859375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(5.805999755859375), FLOAT(3.564999580383301), FLOAT(29.149993896484375), FLOAT(202.9530029296875)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-6.706998825073242), FLOAT(3.564999580383301), FLOAT(31.591995239257812), FLOAT(158.88397216796875)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-8.43899917602539), FLOAT(3.564999580383301), FLOAT(30.154998779296875), FLOAT(157.8709716796875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(8.005996704101562), FLOAT(3.564999580383301), FLOAT(30.08899688720703), FLOAT(198.37396240234375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-6.934999465942383), FLOAT(3.564999580383301), FLOAT(27.99799346923828), FLOAT(154.23895263671875)])
    CallFunction("chr_look_chr", [INT(0), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(20), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(22), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(21), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(63), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(169), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(23), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(17), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(18), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(24), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(173), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(8), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(62), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(151), INT(62990), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(152), INT(62990), FLOAT(0.5)])
    CallFunction("sound_play_battle_bgmset", [INT(11), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41261), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(62990), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("CHR_SHOW", [INT(62990)])
    CallFunction("chr_set_alpha", [INT(62990), INT(1), FLOAT(0.5), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(1.2529997825622559), FLOAT(4.767999649047852), FLOAT(26.009994506835938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.1999998092651367), FLOAT(19.23999786376953), FLOAT(-2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(15.11199951171875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.23699951171875), FLOAT(4.781999588012695), FLOAT(25.55999755859375), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.679999828338623), FLOAT(24.639999389648438), FLOAT(-4.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(15.716999053955078), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(182), INT(2), 'AniWait'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlArmed'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyo'])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(4), '<#L_7#G[4]#M_2#B_0><KR>', 'E-Eu não tinha certeza do que esperar, só com base no', INT(10), 'nome...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0><K>', 'É um criptídeo vulpino... Ou melhor, uma fera espiritual!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(24), '<#E_2#M_2#B_0><KR>', 'Uma fêmea, presumivelmente... Embora isso esteja longe de', INT(10), 'ser o problema aqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.10499998927116394), FLOAT(6.454999923706055), FLOAT(17.042999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-18.719993591308594), FLOAT(169.719970703125), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.184999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.11100000143051147), FLOAT(6.022998809814453), FLOAT(17.156997680664062), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.7239990234375), FLOAT(165.13897705078125), FLOAT(-3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.613998413085938), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(-0.0), FLOAT(11.442996978759766), FLOAT(6.688999176025391), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("ui_boss_name_visual", [INT(0), 'bvis3_m3016', INT(0), FLOAT(1.0)])
    CallFunction("ui_name_visual_wait", [INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0><K>', 'Seriam esses os dados espirituais que o professor', INT(10), 'mencionou manter na reserva da última vez?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_6#M_2#B_0><KR>', 'Provavelmente é uma das melhores escolhas do banco de dados compilado', INT(10), 'pelas Treze Fábricas!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62), '<#E_6#M_2#B_0><KR>', 'Sim. Este é o ser paranormal que uma vez profanou uma', INT(10), 'cidade capital do Oriente!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(8), '<#E_6#M_2#B_0><K>', 'Não parece ser do tipo de nove caudas... Ainda assim, sua', INT(10), 'aura é tudo, menos comum!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.004999998956918716), FLOAT(13.59499740600586), FLOAT(6.677000045776367), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-22.31999969482422), FLOAT(161.91998291015625), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.4639997482299805), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8829994201660156), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00425'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    Command("Cmd_text_06", [INT(182), '<#E[4]#e[5]#M_0#B_0>', INT(11), INT(40923), '<C1>Ah, ela tá LITERALMENTE entregando girlboss tóxica!', INT(10), 'E eu vou ficar vibrando aqui da lateral também!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#L_0#G[3]#M_0#B_0>', INT(11), INT(40924), '<C1>Não pensem nisso só como roleplay. Vamos <C6>tocar o terror</C>', INT(10), 'e alimentar o corre um do outro!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.1369999647140503), FLOAT(5.094999313354492), FLOAT(25.85199737548828), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.799999237060547), FLOAT(17.839996337890625), FLOAT(-1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0390000343322754), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.11699998378753662), FLOAT(5.11199951171875), FLOAT(25.8489990234375), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.278999328613281), FLOAT(21.59600067138672), FLOAT(-1.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.190999984741211), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_0#B_0>', 'Hah... Não muda nada pra gente! Se você quer tanto curtir,', INT(10), 'então se prepara pro show!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_2#B_0><K>', 'Entendido! Atacamos como um só, em harmonia feroz!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_2#M_0#B_0><KR>', 'Hihi. Hora de fazer uma música de matar!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-0.0299999937415123), FLOAT(6.083000183105469), FLOAT(17.225997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.366996765136719), FLOAT(171.69696044921875), FLOAT(2.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.326000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-0.10400000214576721), FLOAT(5.829999923706055), FLOAT(17.31800079345703), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.638999938964844), FLOAT(170.333984375), FLOAT(4.0), INT(5), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.604000091552734), INT(5), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(30.199996948242188), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvAPL00', INT(-1), INT(1)])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_set_animeclip_speed", [INT(62990), FLOAT(0.6999998092651367), INT(0)])
    CallFunction("screen_blur_attach_chr", [INT(62990), 'Head', INT(0), INT(0), INT(0), INT(200), FLOAT(1.0), FLOAT(300.0), FLOAT(1.0), FLOAT(0.09999999403953552), FLOAT(1.0), FLOAT(0.7999999523162842), INT(0), INT(0), INT(0)])
    CallFunction("camera_vibrate", [FLOAT(0.04999999701976776), FLOAT(0.04999999701976776), INT(0), INT(0), FLOAT(1.0), FLOAT(0.7999999523162842), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41110), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18e1c
    set_current_function("SB_06G_01_00_END")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_SB_06G_01_00', UNDEF(0x0), 'btl_SB_06G_01_00', UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

#Instructions SB_06G_01_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_SB_06G_01_00', 'btl_SB_06G_01_00', INT(128), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18e4c
    set_current_function("SB_06G_01_01")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(2049), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.822999954223633), UNDEF(0x0), FLOAT(4.21299934387207), UNDEF(0x0), FLOAT(17.753997802734375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2599992752075195), UNDEF(0x0), FLOAT(165.4599609375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.98299789428711), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__034', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), 'event/evcetc_044', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), 'event/evcetc_045', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), '', UNDEF(0x0), 'mon3016', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(5004), UNDEF(0x0), 'battle/atk_chr0126_4', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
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
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[0,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.13799995183944702), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(25.97100067138672), UNDEF(0x0), FLOAT(180.07000732421875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.8619999885559082), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.423995971679688), UNDEF(0x0), FLOAT(179.8070068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(4.322999954223633), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.120994567871094), UNDEF(0x0), FLOAT(195.323974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(2.0149993896484375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.94499969482422), UNDEF(0x0), FLOAT(187.02899169921875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.3109999895095825), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.916000366210938), UNDEF(0x0), FLOAT(180.06396484375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-4.2649993896484375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.222999572753906), UNDEF(0x0), FLOAT(164.06298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(2.870999336242676), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.785995483398438), UNDEF(0x0), FLOAT(186.08294677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(-1.5239996910095215), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.649993896484375), UNDEF(0x0), FLOAT(177.302001953125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(3.508999824523926), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.291000366210938), UNDEF(0x0), FLOAT(194.69097900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-2.555999755859375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.711997985839844), UNDEF(0x0), FLOAT(170.219970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.8919999599456787), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.50499725341797), UNDEF(0x0), FLOAT(179.85595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), FLOAT(-2.852999687194824), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.81800079345703), UNDEF(0x0), FLOAT(164.0899658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), FLOAT(-4.409999847412109), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.751998901367188), UNDEF(0x0), FLOAT(159.97698974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-1.0190000534057617), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.47899627685547), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(2.4119997024536133), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.636993408203125), UNDEF(0x0), FLOAT(192.2509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(6.772998809814453), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(28.06999969482422), UNDEF(0x0), FLOAT(200.5780029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), FLOAT(4.628999710083008), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.84099578857422), UNDEF(0x0), FLOAT(201.6259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), FLOAT(-5.47599983215332), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.368995666503906), UNDEF(0x0), FLOAT(160.81298828125), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-8.199996948242188), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.43499755859375), UNDEF(0x0), FLOAT(150.64996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), FLOAT(7.317998886108398), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(26.1199951171875), UNDEF(0x0), FLOAT(205.9749755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), FLOAT(5.805999755859375), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(29.149993896484375), UNDEF(0x0), FLOAT(202.9530029296875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-6.706998825073242), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(31.591995239257812), UNDEF(0x0), FLOAT(158.88397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-8.43899917602539), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.154998779296875), UNDEF(0x0), FLOAT(157.8709716796875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(8.005996704101562), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(30.08899688720703), UNDEF(0x0), FLOAT(198.37396240234375), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), FLOAT(-6.934999465942383), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(27.99799346923828), UNDEF(0x0), FLOAT(154.23895263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(1.4010000228881836), UNDEF(0x0), FLOAT(3.564999580383301), UNDEF(0x0), FLOAT(14.166000366210938), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), FLOAT(0.750999927520752), UNDEF(0x0), FLOAT(9.134998321533203), UNDEF(0x0), FLOAT(10.562999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.385997772216797), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Center_Point', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35690), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41224), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41225), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7219998836517334), UNDEF(0x0), FLOAT(11.220996856689453), UNDEF(0x0), FLOAT(10.576000213623047), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-21.419998168945312), UNDEF(0x0), FLOAT(142.29998779296875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2690000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.259994506835938), UNDEF(0x0), FLOAT(148.4599609375), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40925), UNDEF(0x0), "<C1>Daaang, y'all gotta be mad strong to body", UNDEF(0x0), INT(10), UNDEF(0x0), 'Concherita! Like, the way my jaw dropped, I swear!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_L#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40926), UNDEF(0x0), '<C1>Stay locked in like that, and you might actually have a', UNDEF(0x0), INT(10), UNDEF(0x0), "one-in-a-mil chance of getting on Simmie-lator's", UNDEF(0x0), INT(10), UNDEF(0x0), 'level.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(191), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), 'Wait, what?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9730000495910645), UNDEF(0x0), FLOAT(3.8459997177124023), UNDEF(0x0), FLOAT(27.112998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.005996704101562), UNDEF(0x0), FLOAT(5.752998352050781), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.087997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.565994262695312), UNDEF(0x0), FLOAT(6.632999420166016), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(30.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(12), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(22), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(63), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(24), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(23), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(17), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(173), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyoEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), '<#E_2#M_0#B_0><K>', UNDEF(0x0), "No. VII, the Imaginator... We haven't faced off", UNDEF(0x0), INT(10), UNDEF(0x0), 'against him directly so far.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#L[6+6]#G[0]#M_0#B_0><KR>', UNDEF(0x0), "Ooh. That just means he hasn't flipped his serious", UNDEF(0x0), INT(10), UNDEF(0x0), 'switch on yet, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_K#M_2#B_0><KR>', UNDEF(0x0), "Tch... That SOB's going to get it the next time", UNDEF(0x0), INT(10), UNDEF(0x0), 'he shows.', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_K#M[F]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7389998435974121), UNDEF(0x0), FLOAT(11.321998596191406), UNDEF(0x0), FLOAT(10.530998229980469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-19.81999969482422), UNDEF(0x0), FLOAT(161.65997314453125), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.363999366760254), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40927), UNDEF(0x0), '<C1>Speaking of SOBs, BTW, can we just appreciate how', UNDEF(0x0), INT(10), UNDEF(0x0), 'the <C6>text box</C> still shorthands for me, even when I say', UNDEF(0x0), INT(10), UNDEF(0x0), 'the <C5>whole words</C> out? IYKYK.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(17), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), "What's she going on about now?", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0><KR>', UNDEF(0x0), 'Did that make sense to anyone else?!', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_N#M_2#B_0><KR>', UNDEF(0x0), 'And so the fourth wall trembles...', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7209999561309814), UNDEF(0x0), FLOAT(10.932998657226562), UNDEF(0x0), FLOAT(10.59000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-25.419998168945312), UNDEF(0x0), FLOAT(-162.29998779296875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7639999389648438), UNDEF(0x0), FLOAT(10.815998077392578), UNDEF(0x0), FLOAT(10.597000122070312), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-24.680999755859375), UNDEF(0x0), FLOAT(-172.36199951171875), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.018999099731445), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41032), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3005), UNDEF(0x0), INT(504), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40928), UNDEF(0x0), "<C1>Welp, I'mma bounce. All this positive energy we", UNDEF(0x0), INT(10), UNDEF(0x0), "manifested'll make for some good streaming material.", UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(182), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40929), UNDEF(0x0), '<C1>Might have to skip out next time, so you better not', UNDEF(0x0), INT(10), UNDEF(0x0), 'flop before my comeback, besties! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(182), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv00430', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(182), UNDEF(0x0), '#L_0#G[3]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), '#L[3,]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(42038), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3006), UNDEF(0x0), INT(505), UNDEF(0x0), INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.9289999008178711), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), FLOAT(0.9479999542236328), UNDEF(0x0), FLOAT(0.24799996614456177), UNDEF(0x0), FLOAT(0.056999996304512024), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(505), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.10199999809265137), UNDEF(0x0), FLOAT(4.961999893188477), UNDEF(0x0), FLOAT(26.13599395751953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.29999542236328), UNDEF(0x0), FLOAT(-9.859996795654297), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.381999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.979999542236328), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(504), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(191), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(191), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40930), UNDEF(0x0), '<C1>Guardian vanquished. Grim Garten, Sixth Domain:', UNDEF(0x0), INT(10), UNDEF(0x0), 'Liberation secured.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32354), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0><K>', UNDEF(0x0), "(Did I just see the past as it could've been? Or was it", UNDEF(0x0), INT(10), UNDEF(0x0), 'some kind of small-scale rewrite?)', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M[2]#B[3]><K>', UNDEF(0x0), "(Don't think it's related to Garten getting all", UNDEF(0x0), INT(10), UNDEF(0x0), "grim-ified. Guess there really must be somethin'", UNDEF(0x0), INT(10), UNDEF(0x0), 'hidden in here.)', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_06G_01_01

    CallFunction("EVENT_BEGIN", [INT(2049)])
    CallFunction("camera_lookat", [FLOAT(2.822999954223633), FLOAT(4.21299934387207), FLOAT(17.753997802734375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.2599992752075195), FLOAT(165.4599609375), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(10.98299789428711), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__034', INT(1)])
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
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(17), '', '', INT(0)])
    CallFunction("chr_create", [INT(18), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(62), '', '', INT(0)])
    CallFunction("chr_create", [INT(63), '', '', INT(0)])
    CallFunction("chr_create", [INT(20), '', '', INT(0)])
    CallFunction("chr_create", [INT(22), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(23), '', '', INT(0)])
    CallFunction("chr_create", [INT(24), '', '', INT(0)])
    CallFunction("chr_create", [INT(173), '', '', INT(0)])
    CallFunction("chr_create", [INT(151), '', '', INT(0)])
    CallFunction("chr_create", [INT(152), '', '', INT(0)])
    CallFunction("chr_create", [INT(169), '', '', INT(0)])
    CallFunction("chr_create", [INT(191), '', '', INT(0)])
    CallFunction("chr_create", [INT(40501), '', 'mon3016', INT(0)])
    CallFunction("effect_load", [INT(23), INT(5004), 'battle/atk_chr0126_4', INT(0)])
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
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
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
    CallFunction("event_entry_chr", [INT(151), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(152), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(169), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(191), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    Command("Cmd_characters_D3", [INT(191), 'UlricaMonitorOn', INT(182)])
    Command("SetAnimation", [INT(191), INT(2), 'AniWait2'])
    CallFunction("chr_set_flag", [INT(191), INT(16)])
    CallFunction("event_entry_chr", [INT(182), INT(0), INT(0)])
    CallFunction("CHR_SETARM", [INT(169), INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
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
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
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
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWeak', INT(0), FLOAT(1.0)])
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
    CallFunction("chr_face", [INT(23), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(24), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(17), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(18), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(173), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(169), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(22), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(20), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(21), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(63), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(62), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(151), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(152), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvBtlDead', INT(0), FLOAT(1.0)])
    CallFunction("chr_set_animeclip_frame_ratio", [INT(40501), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_flag", [INT(191), INT(8)])
    CallFunction("chr_face", [INT(182), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(191), '#L[0,]#M_0#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-0.13799995183944702), FLOAT(3.564999580383301), FLOAT(25.97100067138672), FLOAT(180.07000732421875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(0.8619999885559082), FLOAT(3.564999580383301), FLOAT(27.423995971679688), FLOAT(179.8070068359375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(4.322999954223633), FLOAT(3.564999580383301), FLOAT(30.120994567871094), FLOAT(195.323974609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(2.0149993896484375), FLOAT(3.564999580383301), FLOAT(28.94499969482422), FLOAT(187.02899169921875)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(0.3109999895095825), FLOAT(3.564999580383301), FLOAT(29.916000366210938), FLOAT(180.06396484375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-4.2649993896484375), FLOAT(3.564999580383301), FLOAT(30.222999572753906), FLOAT(164.06298828125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(2.870999336242676), FLOAT(3.564999580383301), FLOAT(30.785995483398438), FLOAT(186.08294677734375)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(-1.5239996910095215), FLOAT(3.564999580383301), FLOAT(31.649993896484375), FLOAT(177.302001953125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(3.508999824523926), FLOAT(3.564999580383301), FLOAT(28.291000366210938), FLOAT(194.69097900390625)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-2.555999755859375), FLOAT(3.564999580383301), FLOAT(29.711997985839844), FLOAT(170.219970703125)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(0.8919999599456787), FLOAT(3.564999580383301), FLOAT(31.50499725341797), FLOAT(179.85595703125)])
    CallFunction("chr_set_pos", [INT(17), FLOAT(-2.852999687194824), FLOAT(3.564999580383301), FLOAT(26.81800079345703), FLOAT(164.0899658203125)])
    CallFunction("chr_set_pos", [INT(18), FLOAT(-4.409999847412109), FLOAT(3.564999580383301), FLOAT(27.751998901367188), FLOAT(159.97698974609375)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-1.0190000534057617), FLOAT(3.564999580383301), FLOAT(28.47899627685547), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(20), FLOAT(2.4119997024536133), FLOAT(3.564999580383301), FLOAT(26.636993408203125), FLOAT(192.2509765625)])
    CallFunction("chr_set_pos", [INT(21), FLOAT(6.772998809814453), FLOAT(3.564999580383301), FLOAT(28.06999969482422), FLOAT(200.5780029296875)])
    CallFunction("chr_set_pos", [INT(22), FLOAT(4.628999710083008), FLOAT(3.564999580383301), FLOAT(26.84099578857422), FLOAT(201.6259765625)])
    CallFunction("chr_set_pos", [INT(23), FLOAT(-5.47599983215332), FLOAT(3.564999580383301), FLOAT(26.368995666503906), FLOAT(160.81298828125)])
    CallFunction("chr_set_pos", [INT(24), FLOAT(-8.199996948242188), FLOAT(3.564999580383301), FLOAT(26.43499755859375), FLOAT(150.64996337890625)])
    CallFunction("chr_set_pos", [INT(62), FLOAT(7.317998886108398), FLOAT(3.564999580383301), FLOAT(26.1199951171875), FLOAT(205.9749755859375)])
    CallFunction("chr_set_pos", [INT(63), FLOAT(5.805999755859375), FLOAT(3.564999580383301), FLOAT(29.149993896484375), FLOAT(202.9530029296875)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-6.706998825073242), FLOAT(3.564999580383301), FLOAT(31.591995239257812), FLOAT(158.88397216796875)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-8.43899917602539), FLOAT(3.564999580383301), FLOAT(30.154998779296875), FLOAT(157.8709716796875)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(8.005996704101562), FLOAT(3.564999580383301), FLOAT(30.08899688720703), FLOAT(198.37396240234375)])
    CallFunction("chr_set_pos", [INT(173), FLOAT(-6.934999465942383), FLOAT(3.564999580383301), FLOAT(27.99799346923828), FLOAT(154.23895263671875)])
    CallFunction("chr_set_pos", [INT(40501), FLOAT(1.4010000228881836), FLOAT(3.564999580383301), FLOAT(14.166000366210938), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(191), FLOAT(0.750999927520752), FLOAT(9.134998321533203), FLOAT(10.562999725341797), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_distance", [FLOAT(11.385997772216797), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(1.5), FLOAT(0.0), INT(3)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3001), INT(500), INT(40501), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), 'Center_Point', INT(3)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35690)])
    CallFunction("sound_play_se", [INT(41224), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41225), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_set_alpha", [INT(40501), INT(0), INT(1), INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(0.7219998836517334), FLOAT(11.220996856689453), FLOAT(10.576000213623047), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-21.419998168945312), FLOAT(142.29998779296875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2690000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.259994506835938), FLOAT(148.4599609375), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(182), '<#E_E#M_2#B_0>', INT(11), INT(40925), '<C1>Caraca, cês têm que ser muito fortes pra tankar', INT(10), 'a Concherita! Tipo, meu queixo caiu, juro!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(182), '<#E_L#M_0#B_0>', INT(11), INT(40926), '<C1>Continuem focados assim, e vocês podem até ter uma', INT(10), 'chance em um milhão de chegar no nível do', INT(10), 'Simu-lador.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(0), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(1), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(2), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(6), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(8), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(10), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(12), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(17), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(18), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(19), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(63), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(20), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(22), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(21), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(23), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(24), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(173), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(151), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(152), INT(191), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(169), INT(191), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><KR>', 'Pera, o quê?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.9730000495910645), FLOAT(3.8459997177124023), FLOAT(27.112998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.005996704101562), FLOAT(5.752998352050781), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(20.087997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.565994262695312), FLOAT(6.632999420166016), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(30.0), FLOAT(1.0)])
    Command("SetAnimation", [INT(12), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(20), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(22), INT(2), 'AniBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(63), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(24), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(23), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(17), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(18), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(62), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(169), INT(2), 'AniEvDisarm', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(173), INT(2), 'AniEvKintyoEnd', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(20), '<#E_2#M_0#B_0><K>', 'Nº VII, o Imaginador... Não o enfrentamos', INT(10), 'diretamente até agora.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#L[6+6]#G[0]#M_0#B_0><KR>', 'Ooh. Isso só significa que ele ainda não ligou o modo', INT(10), 'sério, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_K#M_2#B_0><KR>', 'Tsc... Aquele FDP vai levar o troco na próxima vez', INT(10), 'que aparecer.'])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(3), '#E_K#M[F]#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.7389998435974121), FLOAT(11.321998596191406), FLOAT(10.530998229980469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-19.81999969482422), FLOAT(161.65997314453125), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.363999366760254), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEvTekosiEnd'])
    Command("Cmd_text_06", [INT(182), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(40927), '<C1>Falando em FDPs, aliás, podemos apreciar como', INT(10), 'a <C6>caixa de texto</C> ainda abrevia pra mim, mesmo quando eu falo', INT(10), 'as <C5>palavras inteiras</C>? Quem sabe, sabe.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(17), '<#E_8#M_2#B_0><K>', 'Do que ela tá falando agora?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L_7#G[4]#M_2#B_0><KR>', 'Isso fez sentido pra mais alguém?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_N#M_2#B_0><KR>', 'E assim treme a quarta parede...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(0.7209999561309814), FLOAT(10.932998657226562), FLOAT(10.59000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-25.419998168945312), FLOAT(-162.29998779296875), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0799999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7639999389648438), FLOAT(10.815998077392578), FLOAT(10.597000122070312), INT(20), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-24.680999755859375), FLOAT(-172.36199951171875), FLOAT(3.0), INT(20), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.018999099731445), INT(20), INT(2), INT(-1)])
    CallFunction("sound_play_se", [INT(41032), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42038), FLOAT(-8.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3005), INT(504), INT(191), INT(0), INT(1), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(504), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(504), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(182), '<#E[5]#M_0#B_0>', INT(11), INT(40928), '<C1>Bom, vou vazar. Toda essa energia positiva que', INT(10), 'manifestamos vai dar um bom material pra live.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(182), '<#E_0#M_0#B_0>', INT(11), INT(40929), '<C1>Talvez eu pule a próxima vez, então é bom vocês não', INT(10), 'floparem antes da minha volta, besties! ♪'])
    CallFunction("wait", [FLOAT(3.1999998092651367)])
    Command("SetAnimation", [INT(182), INT(2), 'AniEv00430'])
    CallFunction("chr_face", [INT(182), '#E[#1c#1C]#B[#1c#1C]#G[#1c#1C]#L[#1c#1C]#e[#1c#1C]#l[#1c#1C]#g[#1c#1C]#M[#1c#1C]#S[#1c#1C]#P[#1c#1C]'])
    CallFunction("chr_face", [INT(182), '#L_0#G[3]#M_0#B_0'])
    CallFunction("chr_face", [INT(191), '#L[3,]#M_0#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("sound_stop_se", [INT(42038), INT(1)])
    CallFunction("sound_play_se", [INT(41223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_CHR", [INT(65535), INT(3006), INT(505), INT(191), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), FLOAT(1.1999998092651367), '', INT(3)])
    CallFunction("effect_set_hsv", [INT(65535), INT(505), FLOAT(0.9289999008178711), FLOAT(0.8999998569488525), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(505), FLOAT(0.9479999542236328), FLOAT(0.24799996614456177), FLOAT(0.056999996304512024), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(505), INT(1), FLOAT(0.2999999523162842), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("effect_set_alpha", [INT(65535), INT(504), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("chr_set_alpha", [INT(191), INT(0), FLOAT(0.5), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(-0.10199999809265137), FLOAT(4.961999893188477), FLOAT(26.13599395751953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(17.29999542236328), FLOAT(-9.859996795654297), FLOAT(3.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.381999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.979999542236328), INT(20), INT(0), INT(-1)])
    CallFunction("effect_stop", [INT(65535), INT(504), INT(0), FLOAT(0.0)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(191), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(191), '<#E_0#M_0#B_0>', INT(11), INT(40930), '<C1>Guardião derrotado. Grim Garten, Sexto Domínio:', INT(10), 'Liberação assegurada.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("flag", [INT(32310)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32354)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_61", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(0), '#E[3]#M_2#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0><K>', '(Será que acabei de ver o passado como poderia ter sido? Ou foi', INT(10), 'algum tipo de reescrita em pequena escala?)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M[2]#B[3]><K>', '(Não acho que tenha a ver com o Garten ficando todo', INT(10), 'macabro. Acho que deve ter mesmo alguma coisa', INT(10), 'escondida aqui.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])

    Label("Loc_61")

    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c2f5
    set_current_function("SB_06G_01_01_END")
    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(5013), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(620), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = ['rob0012_10s', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(32354), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(34960), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The last event in each domain of the Grim Garden', UNDEF(0x0), INT(10), UNDEF(0x0), 'will trigger according to your progress in the main', UNDEF(0x0), INT(10), UNDEF(0x0), 'story.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>Even if they didn't occur in this timeline, in the Grim", UNDEF(0x0), INT(10), UNDEF(0x0), 'Garten, Van and company can <C2>experience alternate', UNDEF(0x0), INT(10), UNDEF(0x0), 'pasts <C1>like the one just seen.', UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_06G_01_01_END

    CallFunction("event_reset_allskip", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5013), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("set_flag", [INT(620)])
    CallFunction("btl_unlock_enemy_note_flag", ['rob0012_10s'])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(1)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("flag", [INT(32310)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(32354)])
    AssignVar("VAR_0", or2(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(34960)])
    JumpWhenFalse("Loc_62", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("set_flag", [INT(34960)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), INT(-1), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>O último evento em cada domínio do Grim Garten', INT(10), 'será acionado de acordo com seu progresso na história', INT(10), 'principal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Mesmo se não ocorreram nesta linha do tempo, no Grim', INT(10), 'Garten, Van e companhia podem <C2>vivenciar passados', INT(10), 'alternativos <C1>como o que acabaram de ver.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])

    Label("Loc_62")

    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c5a9
    set_current_function("FD_BOSS_IN_06")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6096), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_06

    CallFunction("EVENT_BEGIN", [INT(6096)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c5d6
    set_current_function("FD_BOSS_IN_06_END")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(33547), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(33550), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(101.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(-180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(101.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BOSS_IN_06_END

    CallFunction("flag", [INT(33547)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33550)])
    JumpWhenFalse("Loc_63", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(1.5), FLOAT(101.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])
    JUMP('Loc_64')

    Label("Loc_63")

    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(-180.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.0), FLOAT(1.5), FLOAT(101.0), FLOAT(180.0)])
    CallFunction("EVENT_END", [])

    Label("Loc_64")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c6f7
    set_current_function("FD_BTL_06_00")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6012), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_06_00

    CallFunction("EVENT_BEGIN", [INT(6012)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c724
    set_current_function("FD_BTL_06_00_END")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_06_00', UNDEF(0x0)],
    )

#Instructions FD_BTL_06_00_END

    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_06_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c754
    set_current_function("FD_BTL_06_01")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(6013), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_06_01

    CallFunction("EVENT_BEGIN", [INT(6013)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c7a2
    set_current_function("FD_BTL_06_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_06_01_END

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()