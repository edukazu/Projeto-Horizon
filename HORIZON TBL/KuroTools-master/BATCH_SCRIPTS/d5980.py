from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d5980",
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
	name= "CHR_HEAD_AROUND_R",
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
	name= "FD_BTL_09_SP",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_09_SP_END",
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
	name= "SB_09G_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_03_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_09G_03_00_END",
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
	name= "game_open_free_dungeon_menu",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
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
	name= "map_obj_set_alpha",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
#original file addr: 0xa490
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
#original file addr: 0xa4a2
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
#original file addr: 0xa4b8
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
#original file addr: 0xa4ce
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
#original file addr: 0xa4f8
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
#original file addr: 0xa513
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
#original file addr: 0xa52e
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
#original file addr: 0xa553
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
#original file addr: 0xa573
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
#original file addr: 0xa59d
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
#original file addr: 0xa5b8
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
#original file addr: 0xa5d3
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
#original file addr: 0xa5f8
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
#original file addr: 0xa627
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
#original file addr: 0xa656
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
#original file addr: 0xa685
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
#original file addr: 0xa6aa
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
#original file addr: 0xa6cf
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
#original file addr: 0xa6ea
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
#original file addr: 0xa700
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
#original file addr: 0xa725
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
#original file addr: 0xa74a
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
#original file addr: 0xa760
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
#original file addr: 0xa76d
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
#original file addr: 0xa78d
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
#original file addr: 0xa7c6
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
#original file addr: 0xa7dc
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
#original file addr: 0xa7e9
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
#original file addr: 0xa80e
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
#original file addr: 0xa829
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
#original file addr: 0xa84e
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
#original file addr: 0xa86e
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
#original file addr: 0xa889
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
#original file addr: 0xa8ae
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
#original file addr: 0xa8c9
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
#original file addr: 0xa8fd
    set_current_function("EMO_BIKHATE")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKHATE

    CallFunction("chr_show_emotion", [INT(24), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa93c
    set_current_function("EMO_BIKKURI")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_BIKKURI

    CallFunction("chr_show_emotion", [INT(27), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa97b
    set_current_function("EMO_WBIKKURI")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_WBIKKURI

    CallFunction("chr_show_emotion", [INT(30), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa9ba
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
#original file addr: 0xa9d5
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
#original file addr: 0xa9f4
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
#original file addr: 0xaa1b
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
#original file addr: 0xaa33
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
#original file addr: 0xaa57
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
#original file addr: 0xaa64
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
#original file addr: 0xaa71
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
#original file addr: 0xaa91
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
#original file addr: 0xaa9e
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
#original file addr: 0xaab4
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
#original file addr: 0xaad9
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
#original file addr: 0xab08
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
#original file addr: 0xab50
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
#original file addr: 0xaba7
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
#original file addr: 0xabd1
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
#original file addr: 0xabec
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
#original file addr: 0xac2c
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
#original file addr: 0xac60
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
#original file addr: 0xac76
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
#original file addr: 0xac9b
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
#original file addr: 0xacc5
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
#original file addr: 0xacdb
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
#original file addr: 0xacfb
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
#original file addr: 0xad16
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
#original file addr: 0xad40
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
#original file addr: 0xad65
    set_current_function("game_open_free_dungeon_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_open_free_dungeon_menu

    Command("Cmd_achievements_06", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xad80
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
#original file addr: 0xad8d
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
#original file addr: 0xada3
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
#original file addr: 0xadb9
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
#original file addr: 0xadc6
    set_current_function("CROSS_FADE")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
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
#original file addr: 0xae06
    set_current_function("DOF_ON")
    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 75,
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
#original file addr: 0xaeb4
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
#original file addr: 0xaeea
    set_current_function("CHR_SHOW")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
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
#original file addr: 0xaf29
    set_current_function("CHR_ERASE")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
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
#original file addr: 0xaf68
    set_current_function("WHITE_FADE_LOAD")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), 'vis_white', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1920), UNDEF(0x0), INT(1080), UNDEF(0x0)],
    )

#Instructions WHITE_FADE_LOAD

    CallFunction("portrait_create", [INT(31), 'vis_white', INT(0), INT(0), INT(1920), INT(1080), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xafaa
    set_current_function("WHITE_FADE_OUT")
    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(31), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 72,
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
#original file addr: 0xb0bb
    set_current_function("EFFECT_PLAY_ATTACH")
    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 49,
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
#original file addr: 0xb152
    set_current_function("EFFECT_PLAY_POS")
    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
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
#original file addr: 0xb1d2
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb1db
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_2", LoadResult(0))

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb20f
    set_current_function("SB_09G_01_00")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2066), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(32434), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-90.0), UNDEF(0x0), FLOAT(-6.799999237060547), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.199996948242188), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.1959991455078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8999', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-95.02999877929688), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(95.02999877929688), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-95.52999877929688), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(94.52999877929688), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-96.36697387695312), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(94.5369873046875), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-94.8289794921875), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(95.6510009765625), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-94.18899536132812), UNDEF(0x0), FLOAT(-7.979999542236328), UNDEF(0x0), FLOAT(97.31097412109375), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-94.74899291992188), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(96.39199829101562), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-96.27899169921875), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(93.75799560546875), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-94.17398071289062), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(96.54098510742188), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-88.25), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(89.75), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-87.75), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(90.25), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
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
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-97.28997802734375), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(94.0989990234375), UNDEF(0x0), FLOAT(129.48895263671875), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-96.54898071289062), UNDEF(0x0), FLOAT(-5.908998489379883), UNDEF(0x0), FLOAT(94.69097900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-96.5269775390625), UNDEF(0x0), FLOAT(-6.553998947143555), UNDEF(0x0), FLOAT(92.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.85897827148438), UNDEF(0x0), FLOAT(-6.637998580932617), UNDEF(0x0), FLOAT(94.5989990234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35980), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), 'Wh-What the heck is that?!', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.41799926757812), UNDEF(0x0), FLOAT(-6.827999114990234), UNDEF(0x0), FLOAT(94.76397705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-97.27200317382812), UNDEF(0x0), FLOAT(-6.748998641967773), UNDEF(0x0), FLOAT(96.58297729492188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.41799926757812), UNDEF(0x0), FLOAT(-5.800998687744141), UNDEF(0x0), FLOAT(94.76397705078125), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.041999816894531), UNDEF(0x0), FLOAT(10.262996673583984), UNDEF(0x0), FLOAT(23.160995483398438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-28.46399688720703), UNDEF(0x0), FLOAT(0.6989998817443848), UNDEF(0x0), FLOAT(17.47899627685547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.944000244140625), UNDEF(0x0), FLOAT(1.6419997215270996), UNDEF(0x0), FLOAT(11.903999328613281), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50165Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.37099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.87099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-15.708000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.185997009277344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.856998443603516), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.648998260498047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(13.991996765136719), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-11.738998413085938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.981998443603516), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-15.619998931884766), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-11.682998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.92599868774414), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.930999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.28799819946289), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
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
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-16.391998291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-16.362998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-16.362998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.410999298095703), UNDEF(0x0), FLOAT(2.7179994583129883), UNDEF(0x0), FLOAT(10.87099838256836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.483997344970703), UNDEF(0x0), FLOAT(136.32696533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.314998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.352996826171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>A black wall...? Dunno what else you could call it.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<KR>It appears quite durable... Almost as though it is', UNDEF(0x0), INT(10), UNDEF(0x0), 'made of diamond.', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), "<K>And what's more, there isn't a single seam in its data", UNDEF(0x0), INT(10), UNDEF(0x0), 'to be found.', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), "<K>Always with the 'You shall not pass' crap. Feels like a", UNDEF(0x0), INT(10), UNDEF(0x0), 'terminal case of not knowing when to quit.', UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), "<K>You're probably spot on about that, actually. This", UNDEF(0x0), INT(10), UNDEF(0x0), "must be Professor Wrinkleface's delusions in physical", UNDEF(0x0), INT(10), UNDEF(0x0), 'form.', UNDEF(0x0), '<#E_A#M_0#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<K>The information density in it is bonkers. Trying to', UNDEF(0x0), INT(10), UNDEF(0x0), 'bust through would be a losing game, even for my', UNDEF(0x0), INT(10), UNDEF(0x0), 'shadows.', UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<K>Think you hit the nail on the head, actually. Talk', UNDEF(0x0), INT(10), UNDEF(0x0), "goes around about the Sixth Anguis' delusions, and", UNDEF(0x0), INT(10), UNDEF(0x0), 'here they are made manifest.', UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<K>It was built using their finest astral technology. Even', UNDEF(0x0), INT(10), UNDEF(0x0), 'I would be hard pressed to disengage this.', UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.203998565673828), UNDEF(0x0), FLOAT(1.3959999084472656), UNDEF(0x0), FLOAT(13.807998657226562), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.635997772216797), UNDEF(0x0), FLOAT(-1.2729997634887695), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.745999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Let's just leave it alone for now, then.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'It would behoove us to record as much detailed data', UNDEF(0x0), INT(10), UNDEF(0x0), "as possible about this 'wall,' starting with its", UNDEF(0x0), INT(10), UNDEF(0x0), 'coordinates.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Right. Then we can get in touch with Jona from the', UNDEF(0x0), INT(10), UNDEF(0x0), 'foundation and pass it along.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.345996856689453), UNDEF(0x0), FLOAT(1.3880000114440918), UNDEF(0x0), FLOAT(12.448997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.852996826171875), UNDEF(0x0), FLOAT(99.96600341796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(29.417999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.15699768066406), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C1>No guardians discovered. Grim Garten, Ninth', UNDEF(0x0), INT(10), UNDEF(0x0), 'Domain: Incursion operation temporarily suspended.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_01_00

    CallFunction("EVENT_BEGIN", [INT(2066)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("flag", [INT(32434)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_3")

    CallFunction("camera_lookat", [FLOAT(-90.0), FLOAT(-6.799999237060547), FLOAT(90.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.199996948242188), FLOAT(135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.1959991455078125), INT(0), INT(3), INT(-1)])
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
    JumpWhenFalse("Loc_4", LoadVar("VAR_0"))
    CallFunction("chr_create", [INT(12), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    JUMP('Loc_5')

    Label("Loc_4")

    CallFunction("chr_create", [INT(159), '', '', INT(0)])

    Label("Loc_5")

    CallFunction("chr_create", [INT(40601), 'chr8999', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    JumpWhenFalse("Loc_6", LoadVar("VAR_0"))
    CallFunction("event_entry_chr", [INT(12), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    JUMP('Loc_7')

    Label("Loc_6")

    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])

    Label("Loc_7")

    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40601)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-95.02999877929688), FLOAT(-8.0), FLOAT(95.02999877929688), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-95.52999877929688), FLOAT(-8.0), FLOAT(94.52999877929688), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-96.36697387695312), FLOAT(-8.0), FLOAT(94.5369873046875), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-94.8289794921875), FLOAT(-8.0), FLOAT(95.6510009765625), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-94.18899536132812), FLOAT(-7.979999542236328), FLOAT(97.31097412109375), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-94.74899291992188), FLOAT(-8.0), FLOAT(96.39199829101562), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-96.27899169921875), FLOAT(-8.0), FLOAT(93.75799560546875), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-94.17398071289062), FLOAT(-8.0), FLOAT(96.54098510742188), FLOAT(135.0)])
    JumpWhenFalse("Loc_8", LoadVar("VAR_0"))
    CallFunction("chr_face", [INT(12), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-88.25), FLOAT(-8.0), FLOAT(89.75), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-87.75), FLOAT(-8.0), FLOAT(90.25), FLOAT(135.0)])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("CHR_ERASE", [INT(12)])
    JUMP('Loc_9')

    Label("Loc_8")

    CallFunction("chr_look_pos", [INT(159), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-97.28997802734375), FLOAT(-8.0), FLOAT(94.0989990234375), FLOAT(129.48895263671875)])

    Label("Loc_9")

    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-96.54898071289062), FLOAT(-5.908998489379883), FLOAT(94.69097900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-96.5269775390625), FLOAT(-6.553998947143555), FLOAT(92.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.85897827148438), FLOAT(-6.637998580932617), FLOAT(94.5989990234375), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35980)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_6#B_0>', 'O-Que diabos é aquilo?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.41799926757812), FLOAT(-6.827999114990234), FLOAT(94.76397705078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-97.27200317382812), FLOAT(-6.748998641967773), FLOAT(96.58297729492188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.41799926757812), FLOAT(-5.800998687744141), FLOAT(94.76397705078125), FLOAT(3.799999237060547), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), FLOAT(1.5), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.041999816894531), FLOAT(10.262996673583984), FLOAT(23.160995483398438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-28.46399688720703), FLOAT(0.6989998817443848), FLOAT(17.47899627685547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.944000244140625), FLOAT(1.6419997215270996), FLOAT(11.903999328613281), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(2), INT(0)])
    CallFunction("chr_look_reset", [INT(3), INT(0)])
    CallFunction("chr_look_reset", [INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(5), INT(0)])
    CallFunction("chr_look_reset", [INT(6), INT(0)])
    CallFunction("chr_look_reset", [INT(10), INT(0)])
    CallFunction("chr_look_reset", [INT(11), INT(0)])
    CallFunction("chr_look_dir", [INT(0), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(2), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(3), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(4), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(6), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(10), INT(25), INT(0), INT(0)])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvGoureiLoop', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEv50165Loop', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-14.37099838256836), FLOAT(0.0), subtract(FLOAT(14.37099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.87099838256836), FLOAT(0.0), subtract(FLOAT(13.87099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-15.708000183105469), FLOAT(0.0), subtract(FLOAT(13.877998352050781), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.185997009277344), FLOAT(0.0), FLOAT(13.856998443603516), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.648998260498047), FLOAT(-0.0), FLOAT(13.991996765136719), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-11.738998413085938), FLOAT(-0.0), FLOAT(12.981998443603516), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-15.619998931884766), FLOAT(0.0), subtract(FLOAT(13.0989990234375), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-11.682998657226562), FLOAT(-0.0), FLOAT(12.92599868774414), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.930999755859375), FLOAT(0.0), FLOAT(10.28799819946289), FLOAT(135.0)])
    JumpWhenFalse("Loc_10", LoadVar("VAR_0"))
    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("chr_look_reset", [INT(12), INT(0)])
    CallFunction("chr_look_reset", [INT(19), INT(0)])
    CallFunction("chr_look_dir", [INT(12), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(19), INT(25), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-16.391998291015625), FLOAT(0.0), subtract(FLOAT(12.663997650146484), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-16.362998962402344), FLOAT(0.0), subtract(FLOAT(13.371997833251953), FLOAT(1.299999713897705)), FLOAT(135.0)])
    JUMP('Loc_11')

    Label("Loc_10")

    CallFunction("chr_look_reset", [INT(159), INT(0)])
    CallFunction("chr_look_dir", [INT(159), INT(25), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-16.362998962402344), FLOAT(0.0), subtract(FLOAT(13.371997833251953), FLOAT(1.299999713897705)), FLOAT(135.0)])

    Label("Loc_11")

    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.410999298095703), FLOAT(2.7179994583129883), FLOAT(10.87099838256836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.483997344970703), FLOAT(136.32696533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.314998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.352996826171875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', '<K>Um muro preto...? Não sei como chamar de outro jeito.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvGoureiEnd'])
    Command("Cmd_text_06", [INT(5), '<KR>Parece ser bem resistente... Quase como se fosse', INT(10), 'feito de diamante.', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<K>E o pior é que não dá pra achar nem uma falhazinha', INT(10), 'nos dados.', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(3), '<K>Sempre com esse papo de "você não vai passar". Parece', INT(10), 'caso terminal de quem não sabe a hora de parar.', '<#E_A#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    JumpWhenFalse("Loc_12", isfalse(LoadVar("VAR_0")))
    Command("Cmd_text_06", [INT(159), '<K>Pior que você acertou em cheio. Isso devem ser os', INT(10), 'delírios do Professor Cara-de-Uva-Passa em forma física.', '<#E_A#M_0#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<K>A densidade de informação nisso é bizarra. Tentar atravessar', INT(10), 'seria perda de tempo, até pras minhas sombras.', '<#E[9]#M_0#B_0>'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_13')

    Label("Loc_12")

    Command("Cmd_text_06", [INT(12), '<K>Acho que você acertou em cheio. O pessoal comenta sobre', INT(10), 'os delírios do Sexto Anguis, e olha eles aí manifestados.', '<#E_0#M_0#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<K>Foi construído com a melhor tecnologia astral deles. Até', INT(10), 'pra mim seria difícil desativar isso.', '<#E[9]#M_2#B_0>'])
    CallFunction("wait_prompt", [])

    Label("Loc_13")

    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(-14.203998565673828), FLOAT(1.3959999084472656), FLOAT(13.807998657226562), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.635997772216797), FLOAT(-1.2729997634887695), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.745999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(11), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Vamos só deixar isso pra lá por enquanto, então.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Seria bom a gente registrar o máximo de dados detalhados', INT(10), 'sobre esse "muro", começando pelas coordenadas.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(6), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Certo. Aí a gente entra em contato com o Jona da', INT(10), 'fundação e passa pra ele.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-15.345996856689453), FLOAT(1.3880000114440918), FLOAT(12.448997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.852996826171875), FLOAT(99.96600341796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(29.417999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(35.15699768066406), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(40601), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', '<C1>Nenhum guardião encontrado. Grim Garten, Nono Domínio:', INT(10), 'Operação de incursão temporariamente suspensa.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(40601), ''])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xcc94
    set_current_function("SB_09G_01_00_END")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_01_00_END

    CallFunction("event_reset_allskip", [])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(5)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcd60
    set_current_function("SB_09G_03_00")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(2070), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-90.0), UNDEF(0x0), FLOAT(-6.799999237060547), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.199996948242188), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.1959991455078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3grim__080', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), 'event/ev3grim__081', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), 'event/evcetc_003', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), 'event/ev3etc_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'chr8999', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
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
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(-11.439998626708984), UNDEF(0x0), FLOAT(1.7279996871948242), UNDEF(0x0), FLOAT(10.439998626708984), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-95.02999877929688), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(95.02999877929688), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-95.52999877929688), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(94.52999877929688), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-96.36697387695312), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(94.5369873046875), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-94.8289794921875), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(95.6510009765625), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-94.18899536132812), UNDEF(0x0), FLOAT(-7.979999542236328), UNDEF(0x0), FLOAT(97.31097412109375), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-94.74899291992188), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(96.39199829101562), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-96.27899169921875), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(93.75799560546875), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-94.17398071289062), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(96.54098510742188), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33566), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-96.54898071289062), UNDEF(0x0), FLOAT(-5.908998489379883), UNDEF(0x0), FLOAT(94.69097900390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-96.5269775390625), UNDEF(0x0), FLOAT(-6.553998947143555), UNDEF(0x0), FLOAT(92.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.85897827148438), UNDEF(0x0), FLOAT(-6.637998580932617), UNDEF(0x0), FLOAT(94.5989990234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35980), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_6#B_0>', UNDEF(0x0), 'Wh-What the heck is that?!', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.41799926757812), UNDEF(0x0), FLOAT(-6.827999114990234), UNDEF(0x0), FLOAT(94.76397705078125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-97.27200317382812), UNDEF(0x0), FLOAT(-6.748998641967773), UNDEF(0x0), FLOAT(96.58297729492188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-95.41799926757812), UNDEF(0x0), FLOAT(-5.800998687744141), UNDEF(0x0), FLOAT(94.76397705078125), UNDEF(0x0), FLOAT(3.799999237060547), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.88399887084961), UNDEF(0x0), FLOAT(11.535999298095703), UNDEF(0x0), FLOAT(10.363998413085938), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.041999816894531), UNDEF(0x0), FLOAT(10.262996673583984), UNDEF(0x0), FLOAT(23.160995483398438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-28.46399688720703), UNDEF(0x0), FLOAT(0.6989998817443848), UNDEF(0x0), FLOAT(17.47899627685547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.944000244140625), UNDEF(0x0), FLOAT(1.6419997215270996), UNDEF(0x0), FLOAT(11.903999328613281), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50165Loop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.37099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.87099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-15.708000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.185997009277344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.856998443603516), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.648998260498047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(13.991996765136719), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-15.619998931884766), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-11.682998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.92599868774414), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.930999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.28799819946289), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-16.391998291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-16.362998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.410999298095703), UNDEF(0x0), FLOAT(2.7179994583129883), UNDEF(0x0), FLOAT(10.87099838256836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.483997344970703), UNDEF(0x0), FLOAT(136.32696533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.314998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.352996826171875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>A black wall...? Dunno what else you could call it.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGoureiEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<KR>It appears quite durable... Almost as though it is', UNDEF(0x0), INT(10), UNDEF(0x0), 'made of diamond.', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), "<K>And what's more, there isn't a single seam in its data", UNDEF(0x0), INT(10), UNDEF(0x0), 'to be found.', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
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
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), "<K>Always with the 'You shall not pass' crap. Feels like a", UNDEF(0x0), INT(10), UNDEF(0x0), 'terminal case of not knowing when to quit.', UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<K>Think you hit the nail on the head, actually. Talk', UNDEF(0x0), INT(10), UNDEF(0x0), "goes around about the Sixth Anguis' delusions, and", UNDEF(0x0), INT(10), UNDEF(0x0), 'here they are made manifest.', UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<K>It was built using their finest astral technology. Even', UNDEF(0x0), INT(10), UNDEF(0x0), 'I would be hard pressed to disengage this.', UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<K>Take a look at that, though.', UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiRyoteEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-13.529998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.514999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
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
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.37099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.87099838256836), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-15.708000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.185997009277344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.856998443603516), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-13.648998260498047), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(13.991996765136719), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-13.529998779296875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-15.619998931884766), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.514999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-16.391998291015625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-16.362998962402344), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After accessing the Grim Garten, Van and crew used', UNDEF(0x0), INT(10), UNDEF(0x0), 'shortcut gates and other such means to hurry to the', UNDEF(0x0), INT(10), UNDEF(0x0), "front of the Ninth Domain's innermost section.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Awaiting them there was a noticeable change to the', UNDEF(0x0), INT(10), UNDEF(0x0), 'black wall...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(35980), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.417999267578125), UNDEF(0x0), FLOAT(3.7189998626708984), UNDEF(0x0), FLOAT(12.988998413085938), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-20.68199920654297), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(19.060997009277344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.376998901367188), UNDEF(0x0), FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(13.030998229980469), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.118000030517578), UNDEF(0x0), FLOAT(1.0529999732971191), UNDEF(0x0), FLOAT(11.45699691772461), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.68899917602539), UNDEF(0x0), FLOAT(1.4569997787475586), UNDEF(0x0), FLOAT(11.704998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.154998779296875), UNDEF(0x0), FLOAT(1.2639999389648438), UNDEF(0x0), FLOAT(11.28499984741211), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-12.125), UNDEF(0x0), FLOAT(1.3329997062683105), UNDEF(0x0), FLOAT(11.284000396728516), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(-12.12099838256836), UNDEF(0x0), FLOAT(1.3299999237060547), UNDEF(0x0), FLOAT(11.277000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(315), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.114997863769531), UNDEF(0x0), FLOAT(1.2839999198913574), UNDEF(0x0), FLOAT(11.27199935913086), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7079999446868896), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2269997596740723), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6529998779296875), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>So, this is what Chief Plato of the Crossbell branch', UNDEF(0x0), INT(10), UNDEF(0x0), 'pried open for us...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>It's a keyhole, if I ever saw one.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>Th-Then maybe that thing the Imaginator gave you', UNDEF(0x0), INT(10), UNDEF(0x0), 'goes here, Van!', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.305000305175781), UNDEF(0x0), FLOAT(1.5289998054504395), UNDEF(0x0), FLOAT(13.043998718261719), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.716999053955078), UNDEF(0x0), FLOAT(1.2859997749328613), UNDEF(0x0), FLOAT(12.187999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.220996856689453), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(13.097000122070312), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv47060', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41169), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-14.005996704101562), UNDEF(0x0), FLOAT(1.3550000190734863), UNDEF(0x0), FLOAT(12.812999725341797), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Yeah—cheeky bastard must've seen this coming.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>The man is utterly unfathomable... But we may just', UNDEF(0x0), INT(10), UNDEF(0x0), "have to play the hand he's dealt us.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(12), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Nothing ventured, nothing gained, as they say. Why', UNDEF(0x0), INT(10), UNDEF(0x0), "don't you give it a turn, Van?", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), 'On it.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.113998413085938), UNDEF(0x0), FLOAT(1.3350000381469727), UNDEF(0x0), FLOAT(11.277000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.053997039794922), UNDEF(0x0), FLOAT(1.50600004196167), UNDEF(0x0), FLOAT(11.720996856689453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.150997161865234), UNDEF(0x0), FLOAT(1.3849997520446777), UNDEF(0x0), FLOAT(11.378997802734375), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.717998504638672), UNDEF(0x0), FLOAT(1.7009997367858887), UNDEF(0x0), FLOAT(11.924999237060547), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-12.775997161865234), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.872997283935547), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-15.33599853515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.405998229980469), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-16.172996520996094), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.41299819946289), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.634998321533203), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(14.527000427246094), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-13.994998931884766), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(16.186996459960938), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-14.555000305175781), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(15.267997741699219), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-16.084999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.63399887084961), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-13.979999542236328), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(15.416999816894531), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-16.85699462890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(12.198997497558594), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-16.82799530029297), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.906997680664062), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0466', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv47061', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41063), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41536), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.698997497558594), UNDEF(0x0), FLOAT(1.5879998207092285), UNDEF(0x0), FLOAT(11.680999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(43.1669921875), UNDEF(0x0), FLOAT(134.66497802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(24.83099365234375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.698997497558594), UNDEF(0x0), FLOAT(9.990997314453125), UNDEF(0x0), FLOAT(11.680999755859375), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.451000213623047), UNDEF(0x0), FLOAT(133.427978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(43.12799072265625), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0466', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3002), UNDEF(0x0), INT(501), UNDEF(0x0), FLOAT(-12.12099838256836), UNDEF(0x0), FLOAT(1.309999942779541), UNDEF(0x0), FLOAT(11.277000427246094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(315), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41267), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41366), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = ['EV_evt00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(501), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.517997741699219), UNDEF(0x0), FLOAT(1.8369998931884766), UNDEF(0x0), FLOAT(12.653999328613281), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.33599853515625), UNDEF(0x0), FLOAT(0.679999828338623), UNDEF(0x0), FLOAT(7.189998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.403999328613281), UNDEF(0x0), FLOAT(1.0369997024536133), UNDEF(0x0), FLOAT(12.657997131347656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<KR>A data barrier of astronomically dense proportions...', UNDEF(0x0), INT(10), UNDEF(0x0), 'dispelled in a single moment.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_4#M_4#B_0>', UNDEF(0x0), "<KR>You think you're surprised. I'll bet the professor never", UNDEF(0x0), INT(10), UNDEF(0x0), "thought we'd breach it in his wildest nightmares.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>I take it this means we may now proceed onward?', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(508), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), 'Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41078), UNDEF(0x0), "That's right—this here's where it gets real.", UNDEF(0x0), INT(10), UNDEF(0x0), 'The deepest point is still a ways in.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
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
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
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
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.382999420166016), UNDEF(0x0), FLOAT(1.6519999504089355), UNDEF(0x0), FLOAT(11.462997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.023998260498047), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(12.564998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.282997131347656), UNDEF(0x0), FLOAT(1.7289996147155762), UNDEF(0x0), FLOAT(11.527000427246094), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-13.574996948242188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(11.830997467041016), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.411998748779297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(11.837997436523438), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-12.87399673461914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.95199966430664), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-12.233997344970703), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(14.61199951171875), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-12.793998718261719), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(13.692996978759766), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-14.323997497558594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.058998107910156), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-12.218997955322266), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(13.841999053955078), UNDEF(0x0), FLOAT(143.84197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-15.095996856689453), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(10.62399673461914), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-15.066997528076172), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.33199691772461), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41164), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(200), UNDEF(0x0), INT(3), UNDEF(0x0), 'SetGhost', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.46099853515625), UNDEF(0x0), FLOAT(2.185999870300293), UNDEF(0x0), FLOAT(10.448997497558594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.73699951171875), UNDEF(0x0), FLOAT(2.0159997940063477), UNDEF(0x0), FLOAT(10.906997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.45199966430664), UNDEF(0x0), FLOAT(2.1939992904663086), UNDEF(0x0), FLOAT(10.454998016357422), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.74899673461914), UNDEF(0x0), FLOAT(2.0419998168945312), UNDEF(0x0), FLOAT(10.898998260498047), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(5206), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<KR>Mare!', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Look who decided to make an appearance... That a', UNDEF(0x0), INT(10), UNDEF(0x0), "sign we're nearin' the end of this castle?", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41079), UNDEF(0x0), "Yep. I won't lie—your payoff for all of this might end", UNDEF(0x0), INT(10), UNDEF(0x0), 'up amounting to zip...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41080), UNDEF(0x0), 'But it should at least shed some extra light on the', UNDEF(0x0), INT(10), UNDEF(0x0), "truths you're about to see on the surface.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.433998107910156), UNDEF(0x0), FLOAT(2.214999198913574), UNDEF(0x0), FLOAT(10.470996856689453), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.303997039794922), UNDEF(0x0), FLOAT(100.93597412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.44999992847442627), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.437000274658203), UNDEF(0x0), FLOAT(2.2129993438720703), UNDEF(0x0), FLOAT(10.45199966430664), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-9.183998107910156), UNDEF(0x0), FLOAT(98.7760009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-11.952999114990234), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(10.641998291015625), UNDEF(0x0), FLOAT(323.3209228515625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E_4#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41081), UNDEF(0x0), "I'll have to say goodbye to you and your friends for a", UNDEF(0x0), INT(10), UNDEF(0x0), 'while, though, this time around.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41082), UNDEF(0x0), "This isn't much of a going-away present, but...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Think of it as one last favor from me.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv01175', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.730998992919922), UNDEF(0x0), FLOAT(1.5139999389648438), UNDEF(0x0), FLOAT(10.7969970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.343997955322266), UNDEF(0x0), FLOAT(1.2029995918273926), UNDEF(0x0), FLOAT(11.968997955322266), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.95199966430664), UNDEF(0x0), FLOAT(1.2969999313354492), UNDEF(0x0), FLOAT(10.704998016357422), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-13.250999450683594), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.230998992919922), UNDEF(0x0), FLOAT(135.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.049999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(12.18899917602539), UNDEF(0x0), FLOAT(127.03598022460938), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(-11.439998626708984), UNDEF(0x0), FLOAT(1.3499999046325684), UNDEF(0x0), FLOAT(10.439998626708984), UNDEF(0x0), FLOAT(315.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-11.952999114990234), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(10.641998291015625), UNDEF(0x0), FLOAT(323.3209228515625), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41319), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41013), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3011), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41280), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.933998107910156), UNDEF(0x0), FLOAT(1.3459997177124023), UNDEF(0x0), FLOAT(10.67300033569336), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.052000045776367), UNDEF(0x0), FLOAT(125.427978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8819999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0309996604919434), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(200), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M_0#B_0><K>', UNDEF(0x0), 'No freaking way...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_0#G[2]#M_4#B_0><K>', UNDEF(0x0), "Jorda! You're okay!", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41083), UNDEF(0x0), 'Huh? You guys?! That fairy called out to me, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'next thing I knew...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<KR>We feared the worst leaving you behind to go down', UNDEF(0x0), INT(10), UNDEF(0x0), 'into the underground control center...but evidently, it', UNDEF(0x0), INT(10), UNDEF(0x0), "didn't come to pass.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[99999999999998]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41084), UNDEF(0x0), "Y-Yeah. I'd just managed to shake off the soldiers", UNDEF(0x0), INT(10), UNDEF(0x0), 'and meet up with the students...', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.454998016357422), UNDEF(0x0), FLOAT(1.8299999237060547), UNDEF(0x0), FLOAT(10.409000396728516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.869998931884766), UNDEF(0x0), FLOAT(145.87799072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6889998912811279), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.435997009277344), UNDEF(0x0), FLOAT(1.8299999237060547), UNDEF(0x0), FLOAT(10.4219970703125), UNDEF(0x0), INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Heh. So you were out playing fairy-ferry, eh?', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E[998[autoE8]]#M_0#B[7]>', UNDEF(0x0), "Yeah—I couldn't bring your go-to girl, if that's any", UNDEF(0x0), INT(10), UNDEF(0x0), 'surprise. But I did do the next best thing.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.497997283935547), UNDEF(0x0), FLOAT(3.7309999465942383), UNDEF(0x0), FLOAT(11.861000061035156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-16.722000122070312), UNDEF(0x0), FLOAT(0.5389997959136963), UNDEF(0x0), FLOAT(18.919998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(38.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.520999908447266), UNDEF(0x0), FLOAT(2.783999443054199), UNDEF(0x0), FLOAT(11.845996856689453), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(100.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), 'System Voice', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40601), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41085), UNDEF(0x0), '<C1>Intervention detected. Agnès Claudel has been', UNDEF(0x0), INT(10), UNDEF(0x0), "re-registered in the foundation's avatar system.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(35), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_E#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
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
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_E#M_2#B_0>', UNDEF(0x0), '<K>D-Does that mean Agnès is okay, just like the other', UNDEF(0x0), INT(10), UNDEF(0x0), 'teams?!', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Thank goodness... W-Wait, but that doesn't make", UNDEF(0x0), INT(10), UNDEF(0x0), 'her actually here, huh?', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>I imagine she is on the move with Dominique as', UNDEF(0x0), INT(10), UNDEF(0x0), 'we speak.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.012996673583984), UNDEF(0x0), FLOAT(1.4839997291564941), UNDEF(0x0), FLOAT(11.93499755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.7659997940063477), UNDEF(0x0), FLOAT(12.225997924804688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-14.03499984741211), UNDEF(0x0), FLOAT(1.431999683380127), UNDEF(0x0), FLOAT(12.141998291015625), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[110[autoE0]]#M_0#B_0>', UNDEF(0x0), "Still, so long as this system remains usable, it'll stay", UNDEF(0x0), INT(10), UNDEF(0x0), 'linked to her in the background.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>What's more, the moment Ms. Claudel connects, all", UNDEF(0x0), INT(10), UNDEF(0x0), 'information and experience will be shared between', UNDEF(0x0), INT(10), UNDEF(0x0), 'her and her avatar.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), '<K>Right... So technically, Agnès can join forces with us', UNDEF(0x0), INT(10), UNDEF(0x0), 'for our upcoming final assault.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[1110[autoE0]]#M_0#B_0>', UNDEF(0x0), "Can't close out this huge-ass mofo of a 4SPG without", UNDEF(0x0), INT(10), UNDEF(0x0), 'your number-one assistant, now can you?', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[998[autoE8]]#M_0#B_0>', UNDEF(0x0), "Damn straight. 'Preciate it, Mare-Bear.", UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.449996948242188), UNDEF(0x0), FLOAT(1.8399996757507324), UNDEF(0x0), FLOAT(10.440998077392578), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.530998229980469), UNDEF(0x0), FLOAT(1.7579998970031738), UNDEF(0x0), FLOAT(10.838996887207031), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.448997497558594), UNDEF(0x0), FLOAT(1.8399996757507324), UNDEF(0x0), FLOAT(10.441997528076172), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.611000061035156), UNDEF(0x0), FLOAT(1.7859997749328613), UNDEF(0x0), FLOAT(10.814998626708984), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#L[7]#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41086), UNDEF(0x0), 'I keep TELLING you not to call me... Oh, forget it.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Be seeing you, Van.', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.799999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), '#E[98[autoE8]]#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), '#E[PP4[autoE4]]#M_4#B[0]', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.441997528076172), UNDEF(0x0), FLOAT(1.8389997482299805), UNDEF(0x0), FLOAT(10.430999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.552997589111328), UNDEF(0x0), FLOAT(138.052978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.556999921798706), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-11.441997528076172), UNDEF(0x0), FLOAT(1.8329997062683105), UNDEF(0x0), FLOAT(10.428997039794922), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7039999961853027), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(200), UNDEF(0x0), '<#E[1111111111111111112]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(41087), UNDEF(0x0), "Promise me...that you'll stick to your ways till the very", UNDEF(0x0), INT(10), UNDEF(0x0), 'end—or even beyond, wherever that may take you.', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41164), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3007), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(200), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33566), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(41200), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33566), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_03_00

    CallFunction("EVENT_BEGIN", [INT(2070)])
    CallFunction("camera_lookat", [FLOAT(-90.0), FLOAT(-6.799999237060547), FLOAT(90.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.199996948242188), FLOAT(135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.1959991455078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3grim__080', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3002), 'event/ev3grim__081', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3007), 'event/evcetc_003', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3011), 'event/ev3etc_14', INT(1)])
    CallFunction("WHITE_FADE_LOAD", [])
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
    CallFunction("chr_create", [INT(200), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(40601), 'chr8999', '', INT(0)])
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
    CallFunction("event_entry_chr", [INT(200), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40601), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(200), INT(8)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("CHR_ERASE", [INT(19)])
    CallFunction("CHR_ERASE", [INT(12)])
    CallFunction("chr_set_alpha", [INT(159), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(200), FLOAT(-11.439998626708984), FLOAT(1.7279996871948242), FLOAT(10.439998626708984), FLOAT(315.0)])
    CallFunction("CHR_ERASE", [INT(200)])
    CallFunction("chr_set_stealth", [INT(200), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(200), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-95.02999877929688), FLOAT(-8.0), FLOAT(95.02999877929688), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-95.52999877929688), FLOAT(-8.0), FLOAT(94.52999877929688), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-96.36697387695312), FLOAT(-8.0), FLOAT(94.5369873046875), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-94.8289794921875), FLOAT(-8.0), FLOAT(95.6510009765625), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-94.18899536132812), FLOAT(-7.979999542236328), FLOAT(97.31097412109375), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-94.74899291992188), FLOAT(-8.0), FLOAT(96.39199829101562), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-96.27899169921875), FLOAT(-8.0), FLOAT(93.75799560546875), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-94.17398071289062), FLOAT(-8.0), FLOAT(96.54098510742188), FLOAT(135.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("flag", [INT(33566)])
    JumpWhenFalse("Loc_14", isfalse(LoadResult(0)))
    CallFunction("chr_look_pos", [INT(0), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), INT(0)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-96.54898071289062), FLOAT(-5.908998489379883), FLOAT(94.69097900390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-96.5269775390625), FLOAT(-6.553998947143555), FLOAT(92.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.85897827148438), FLOAT(-6.637998580932617), FLOAT(94.5989990234375), INT(3), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35980)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_6#B_0>', 'O-Que diabos é aquilo?!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.41799926757812), FLOAT(-6.827999114990234), FLOAT(94.76397705078125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-97.27200317382812), FLOAT(-6.748998641967773), FLOAT(96.58297729492188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-95.41799926757812), FLOAT(-5.800998687744141), FLOAT(94.76397705078125), FLOAT(3.799999237060547), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("screen_dof_set_focus_pos", [FLOAT(-12.88399887084961), FLOAT(11.535999298095703), FLOAT(10.363998413085938), FLOAT(1.5), INT(3)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.041999816894531), FLOAT(10.262996673583984), FLOAT(23.160995483398438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-28.46399688720703), FLOAT(0.6989998817443848), FLOAT(17.47899627685547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.944000244140625), FLOAT(1.6419997215270996), FLOAT(11.903999328613281), INT(5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(2), INT(0)])
    CallFunction("chr_look_reset", [INT(3), INT(0)])
    CallFunction("chr_look_reset", [INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(5), INT(0)])
    CallFunction("chr_look_reset", [INT(6), INT(0)])
    CallFunction("chr_look_reset", [INT(10), INT(0)])
    CallFunction("chr_look_reset", [INT(11), INT(0)])
    CallFunction("chr_look_dir", [INT(0), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(2), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(3), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(4), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(6), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(10), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(12), INT(0)])
    CallFunction("chr_look_reset", [INT(19), INT(0)])
    CallFunction("chr_look_dir", [INT(12), INT(25), INT(0), INT(0)])
    CallFunction("chr_look_dir", [INT(19), INT(25), INT(0), INT(0)])
    CallFunction("chr_face", [INT(4), '#E_8#M_2#B_0'])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvGoureiLoop', INT(0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEv50165Loop', INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-14.37099838256836), FLOAT(0.0), subtract(FLOAT(14.37099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.87099838256836), FLOAT(0.0), subtract(FLOAT(13.87099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-15.708000183105469), FLOAT(0.0), subtract(FLOAT(13.877998352050781), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.185997009277344), FLOAT(0.0), FLOAT(13.856998443603516), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.648998260498047), FLOAT(-0.0), FLOAT(13.991996765136719), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-15.619998931884766), FLOAT(0.0), subtract(FLOAT(13.0989990234375), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-11.682998657226562), FLOAT(-0.0), FLOAT(12.92599868774414), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.930999755859375), FLOAT(0.0), FLOAT(10.28799819946289), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-16.391998291015625), FLOAT(0.0), subtract(FLOAT(12.663997650146484), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-16.362998962402344), FLOAT(0.0), subtract(FLOAT(13.371997833251953), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.410999298095703), FLOAT(2.7179994583129883), FLOAT(10.87099838256836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.483997344970703), FLOAT(136.32696533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.314998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.352996826171875), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', '<K>Um muro preto...? Não sei como chamar de outro jeito.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvGoureiEnd'])
    Command("Cmd_text_06", [INT(5), '<KR>Parece ser bem resistente... Quase como se fosse', INT(10), 'feito de diamante.', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<K>E o pior é que não dá pra achar nem uma falhazinha', INT(10), 'nos dados.', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyote'])
    Command("Cmd_text_06", [INT(3), '<K>Sempre com esse papo de "você não vai passar". Parece', INT(10), 'caso terminal de quem não sabe a hora de parar.', '<#E_A#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<K>Acho que você acertou em cheio. O pessoal comenta sobre', INT(10), 'os delírios do Sexto Anguis, e olha eles aí manifestados.', '<#E_0#M_0#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<K>Foi construído com a melhor tecnologia astral deles. Até', INT(10), 'pra mim seria difícil desativar isso.', '<#E[9]#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<K>Mas dá uma olhada naquilo ali.', '<#E_2#M_2#B_0>'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvTekosiRyoteEnd'])
    Command("SetAnimation", [INT(11), INT(2), 'AniWait'])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-13.529998779296875), FLOAT(0.0), subtract(FLOAT(16.652000427246094), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.514999389648438), FLOAT(0.0), subtract(FLOAT(15.881999969482422), FLOAT(1.299999713897705)), FLOAT(135.0)])
    JUMP('Loc_15')

    Label("Loc_14")

    CallFunction("CHR_SHOW", [INT(19)])
    CallFunction("CHR_SHOW", [INT(12)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-14.37099838256836), FLOAT(0.0), subtract(FLOAT(14.37099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.87099838256836), FLOAT(0.0), subtract(FLOAT(13.87099838256836), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-15.708000183105469), FLOAT(0.0), subtract(FLOAT(13.877998352050781), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.185997009277344), FLOAT(0.0), FLOAT(13.856998443603516), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-13.648998260498047), FLOAT(-0.0), FLOAT(13.991996765136719), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-13.529998779296875), FLOAT(0.0), subtract(FLOAT(16.652000427246094), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-15.619998931884766), FLOAT(0.0), subtract(FLOAT(13.0989990234375), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.514999389648438), FLOAT(0.0), subtract(FLOAT(15.881999969482422), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-16.391998291015625), FLOAT(0.0), subtract(FLOAT(12.663997650146484), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-16.362998962402344), FLOAT(0.0), subtract(FLOAT(13.371997833251953), FLOAT(1.299999713897705)), FLOAT(135.0)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(65535), '<C1>Após acessar o Grim Garten, Van e sua equipe usaram portões', INT(10), 'de atalho e outros meios pra correr até a frente da seção', INT(10), 'mais interna do Nono Domínio.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Lá eles encontraram uma mudança visível no muro preto...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(35980)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.417999267578125), FLOAT(3.7189998626708984), FLOAT(12.988998413085938), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-20.68199920654297), FLOAT(1.0029997825622559), FLOAT(19.060997009277344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.376998901367188), FLOAT(1.1529998779296875), FLOAT(13.030998229980469), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])

    Label("Loc_15")

    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-6.0), INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.118000030517578), FLOAT(1.0529999732971191), FLOAT(11.45699691772461), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.68899917602539), FLOAT(1.4569997787475586), FLOAT(11.704998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.154998779296875), FLOAT(1.2639999389648438), FLOAT(11.28499984741211), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(5), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(12), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(19), FLOAT(-12.125), FLOAT(1.3329997062683105), FLOAT(11.284000396728516), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3001), INT(500), FLOAT(-12.12099838256836), FLOAT(1.3299999237060547), FLOAT(11.277000427246094), INT(0), INT(315), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.114997863769531), FLOAT(1.2839999198913574), FLOAT(11.27199935913086), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.7079999446868896), FLOAT(135.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2269997596740723), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6529998779296875), INT(15), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', '<KR>Então é isso que o Chefe Plato da filial de Crossbell', INT(10), 'abriu pra gente...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', '<K>É o buraco de uma fechadura, se é que eu já vi um.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_E#M_2#B_0>', '<K>E-Então talvez aquela coisa que o Imaginador te deu', INT(10), 'sirva aqui, Van!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.305000305175781), FLOAT(1.5289998054504395), FLOAT(13.043998718261719), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.716999053955078), FLOAT(1.2859997749328613), FLOAT(12.187999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.220996856689453), FLOAT(1.4829998016357422), FLOAT(13.097000122070312), INT(3), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(3), 'AniAttachEqu0466', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv47060', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_play_se", [INT(41169), FLOAT(-5.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_look_pos", [INT(0), FLOAT(-14.005996704101562), FLOAT(1.3550000190734863), FLOAT(12.812999725341797), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', 'É — o desgraçado abusado deve ter previsto isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', '<K>O cara é totalmente indecifrável... Mas talvez a gente tenha', INT(10), 'que jogar com as cartas que ele deu.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(12), '<#E_0#M_0#B_0>', '<KR>Quem não arrisca, não petisca, como dizem. Por que', INT(10), 'você não dá uma girada aí, Van?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Pode deixar.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("CROSS_FADE", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.113998413085938), FLOAT(1.3350000381469727), FLOAT(11.277000427246094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.053997039794922), FLOAT(1.50600004196167), FLOAT(11.720996856689453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.150997161865234), FLOAT(1.3849997520446777), FLOAT(11.378997802734375), INT(2), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.717998504638672), FLOAT(1.7009997367858887), FLOAT(11.924999237060547), INT(2), INT(2), INT(-1)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-12.775997161865234), FLOAT(0.0), FLOAT(11.872997283935547), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-15.33599853515625), FLOAT(0.0), FLOAT(13.405998229980469), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-16.172996520996094), FLOAT(0.0), FLOAT(13.41299819946289), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.634998321533203), FLOAT(0.0), FLOAT(14.527000427246094), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-13.994998931884766), FLOAT(-0.0), FLOAT(16.186996459960938), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-14.555000305175781), FLOAT(0.0), FLOAT(15.267997741699219), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-16.084999084472656), FLOAT(0.0), FLOAT(12.63399887084961), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-13.979999542236328), FLOAT(0.0), FLOAT(15.416999816894531), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-16.85699462890625), FLOAT(-0.0), FLOAT(12.198997497558594), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-16.82799530029297), FLOAT(0.0), FLOAT(12.906997680664062), FLOAT(127.03598022460938)])
    Command("SetAnimation", [INT(0), INT(3), 'AniAttachEqu0466', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv47061', INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41063), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.5999999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41536), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.698997497558594), FLOAT(1.5879998207092285), FLOAT(11.680999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(43.1669921875), FLOAT(134.66497802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(24.83099365234375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.698997497558594), FLOAT(9.990997314453125), FLOAT(11.680999755859375), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.451000213623047), FLOAT(133.427978515625), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(43.12799072265625), INT(6), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    Command("SetAnimation", [INT(0), INT(3), 'AniDetachEqu0466', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvWait', INT(1), FLOAT(1.0)])
    CallFunction("EFFECT_PLAY_POS", [INT(65535), INT(3002), INT(501), FLOAT(-12.12099838256836), FLOAT(1.309999942779541), FLOAT(11.277000427246094), INT(0), INT(315), INT(0), FLOAT(2.5), FLOAT(2.5), FLOAT(2.5), FLOAT(0.0)])
    CallFunction("sound_play_se", [INT(41267), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41366), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(4.5)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("map_obj_set_alpha", ['EV_evt00', FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(500), INT(0), INT(1), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(501), INT(0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.517997741699219), FLOAT(1.8369998931884766), FLOAT(12.653999328613281), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.33599853515625), FLOAT(0.679999828338623), FLOAT(7.189998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-13.403999328613281), FLOAT(1.0369997024536133), FLOAT(12.657997131347656), INT(10), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(50.0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_E#M_2#B_0>', '<KR>Uma barreira de dados de proporções astronômicas...', INT(10), 'dissipada em um único instante.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_4#M_4#B_0>', '<KR>Você acha que tá surpreso. Aposto que nem nos piores', INT(10), 'pesadelos o professor achou que a gente ia furar isso.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', '<KR>Então quer dizer que agora podemos seguir em frente?'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_bgm", [INT(5), INT(0)])
    CallFunction("game_unlock_timely_words", [INT(508)])
    CallFunction("chr_set_display_name", [INT(200), 'Voz'])
    Command("Cmd_text_06", [INT(200), '<#E_8#M_A#B_0>', INT(11), INT(41078), 'Isso aí — aqui é onde o bicho pega. O ponto mais', INT(10), 'profundo ainda tá meio longe.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(200), ''])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_E#M_2#B_0'])
    CallFunction("EMO_BIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_BIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_BIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_BIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_BIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.382999420166016), FLOAT(1.6519999504089355), FLOAT(11.462997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-13.023998260498047), FLOAT(1.5349998474121094), FLOAT(12.564998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.282997131347656), FLOAT(1.7289996147155762), FLOAT(11.527000427246094), INT(2), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-13.574996948242188), FLOAT(-0.0), FLOAT(11.830997467041016), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-14.411998748779297), FLOAT(-0.0), FLOAT(11.837997436523438), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-12.87399673461914), FLOAT(0.0), FLOAT(12.95199966430664), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-12.233997344970703), FLOAT(-0.0), FLOAT(14.61199951171875), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-12.793998718261719), FLOAT(0.0), FLOAT(13.692996978759766), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-14.323997497558594), FLOAT(0.0), FLOAT(11.058998107910156), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-12.218997955322266), FLOAT(-0.0), FLOAT(13.841999053955078), FLOAT(143.84197998046875)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-15.095996856689453), FLOAT(0.0), FLOAT(10.62399673461914), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-15.066997528076172), FLOAT(0.0), FLOAT(11.33199691772461), FLOAT(127.03598022460938)])
    CallFunction("chr_look_chr", [INT(0), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(2), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(6), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(10), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(12), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(19), INT(200), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(200), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41164), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_stealth", [INT(200), INT(1), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(200), INT(1), INT(0), INT(0)])
    Command("SetAnimation", [INT(200), INT(3), 'SetGhost', INT(-1), FLOAT(0.3999999761581421)])
    CallFunction("CHR_SHOW", [INT(200)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.46099853515625), FLOAT(2.185999870300293), FLOAT(10.448997497558594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.73699951171875), FLOAT(2.0159997940063477), FLOAT(10.906997680664062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.45199966430664), FLOAT(2.1939992904663086), FLOAT(10.454998016357422), INT(15), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.74899673461914), FLOAT(2.0419998168945312), FLOAT(10.898998260498047), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("SOUND_PLAY_BGM", [INT(5206), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    Command("Cmd_text_06", [INT(2), '<#E_E#M_2#B_0>', '<KR>Mare!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Olha só quem resolveu aparecer... Isso é sinal de que', INT(10), 'tamos chegando no fim do castelo?'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(200), '<#E[3]#M_2#B_0>', INT(11), INT(41079), 'Sim. Não vou mentir — a recompensa por tudo isso pode', INT(10), 'acabar sendo zero...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(200), '<#E_2#M_0#B_0>', INT(11), INT(41080), 'Mas pelo menos deve dar uma clareada nas verdades que', INT(10), 'vocês vão ver lá na superfície.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.433998107910156), FLOAT(2.214999198913574), FLOAT(10.470996856689453), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.303997039794922), FLOAT(100.93597412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.44999992847442627), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.437000274658203), FLOAT(2.2129993438720703), FLOAT(10.45199966430664), INT(15), INT(2), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-9.183998107910156), FLOAT(98.7760009765625), FLOAT(-0.0), INT(15), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(5), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-11.952999114990234), FLOAT(-0.0), FLOAT(10.641998291015625), FLOAT(323.3209228515625)])
    Command("Cmd_text_06", [INT(200), '<#E_4#M_0#B_0>', INT(11), INT(41081), 'Só que eu vou ter que me despedir de você e dos seus', INT(10), 'amigos por um tempo desta vez.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(200), '<#E[1]#M_0#B_0>', INT(11), INT(41082), 'Não é lá um grande presente de despedida, mas...', INT(10), 'Pensa nisso como um último favor meu.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(200), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(200), INT(159), FLOAT(1.0)])
    CallFunction("chr_set_look_ik_influence", [INT(200), FLOAT(0.25), FLOAT(1.0)])
    Command("SetAnimation", [INT(200), INT(2), 'AniEv01175', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.730998992919922), FLOAT(1.5139999389648438), FLOAT(10.7969970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.343997955322266), FLOAT(1.2029995918273926), FLOAT(11.968997955322266), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.95199966430664), FLOAT(1.2969999313354492), FLOAT(10.704998016357422), FLOAT(2.5), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-13.250999450683594), FLOAT(0.0), FLOAT(12.230998992919922), FLOAT(135.0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.049999237060547), FLOAT(0.0), FLOAT(12.18899917602539), FLOAT(127.03598022460938)])
    CallFunction("chr_set_pos", [INT(200), FLOAT(-11.439998626708984), FLOAT(1.3499999046325684), FLOAT(10.439998626708984), FLOAT(315.0)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(-11.952999114990234), FLOAT(-0.0), FLOAT(10.641998291015625), FLOAT(323.3209228515625)])
    CallFunction("chr_look_reset", [INT(159), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(159), '#E[1]#M_0#B_0'])
    CallFunction("chr_set_alpha", [INT(159), INT(1), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(41319), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41013), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("EFFECT_PLAY_ATTACH", [INT(65535), INT(3011), INT(-2), INT(159), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), FLOAT(0.0), '', INT(3)])
    CallFunction("wait_f", [INT(10)])
    CallFunction("sound_play_se", [INT(41280), FLOAT(-8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_reset_flag", [INT(159), INT(2)])
    CallFunction("chr_set_alpha", [INT(159), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("EMO_BIKHATE", [INT(159), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(159), '#E_E#M_0#B_0'])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(2), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(3), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(4), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(5), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(6), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(10), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(12), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(19), INT(159), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.933998107910156), FLOAT(1.3459997177124023), FLOAT(10.67300033569336), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.052000045776367), FLOAT(125.427978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8819999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0309996604919434), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(200), INT(0), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(200), FLOAT(0.5), FLOAT(0.5)])
    Command("SetAnimation", [INT(200), INT(2), 'AniEvWait', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(3), '<#E_8#M_0#B_0><K>', 'Nem ferrando...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L_0#G[2]#M_4#B_0><K>', 'Jorda! Você tá bem!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.5)])
    CallFunction("CHR_HEAD_AROUND_R", [INT(159), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_0#B_0>', INT(11), INT(41083), 'Ué? Vocês?! Aquela fada me chamou, e quando eu vi...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_A#B_0>', '<KR>A gente temeu o pior ao te deixar pra trás pra descer pro', INT(10), 'centro de controle subterrâneo... mas pelo visto não deu nada.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(11), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(159), '<#E[99999999999998]#M_0#B_0>', INT(11), INT(41084), 'É-É. Eu tinha acabado de despachar os soldados e', INT(10), 'encontrar os estudantes...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.454998016357422), FLOAT(1.8299999237060547), FLOAT(10.409000396728516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.869998931884766), FLOAT(145.87799072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6889998912811279), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.435997009277344), FLOAT(1.8299999237060547), FLOAT(10.4219970703125), INT(15), INT(2), INT(-1)])
    CallFunction("chr_look_chr", [INT(0), INT(200), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Heh. Então você tava servindo de balsa da fada, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(2), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(200), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(200), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(200), '<#E[998[autoE8]]#M_0#B[7]>', 'Pois é — não consegui trazer a sua garota favorita, pra', INT(10), 'surpresa de ninguém. Mas fiz a segunda melhor coisa.'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.497997283935547), FLOAT(3.7309999465942383), FLOAT(11.861000061035156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-16.722000122070312), FLOAT(0.5389997959136963), FLOAT(18.919998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(38.69999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-12.520999908447266), FLOAT(2.783999443054199), FLOAT(11.845996856689453), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(100.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_display_name", [INT(40601), 'Voz do Sistema'])
    Command("Cmd_text_06", [INT(40601), '<#E_0#M_0#B_0>', INT(11), INT(41085), '<C1>Intervenção detectada. Agnès Claudel foi registrada', INT(10), 'novamente no sistema de avatar da fundação.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(40601), ''])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_reset", [INT(159), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(0), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(2), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(3), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(4), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(6), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(10), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(5), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(12), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(19), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(11), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(159), INT(35), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(12), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_E#M_2#B_0'])
    CallFunction("chr_face", [INT(159), '#E_E#M_2#B_0'])
    CallFunction("EMO_WBIKKURI", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_WBIKKURI", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_WBIKKURI", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(11), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.04999999701976776)])
    CallFunction("EMO_WBIKKURI", [INT(12), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_WBIKKURI", [INT(159), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(10), '<#E_E#M_2#B_0>', '<K>I-Isso quer dizer que a Agnès tá bem, igual aos outros times?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_0#B_0>', '<K>Graças a Deus... M-Mas espera, isso não significa que ela', INT(10), 'tá aqui de verdade, né?'])
    CallFunction("wait", [FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E[1]#M_2#B_0>', '<KR>Imagino que ela esteja se movendo com a Dominique', INT(10), 'agora mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.012996673583984), FLOAT(1.4839997291564941), FLOAT(11.93499755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-12.17599868774414), FLOAT(1.7659997940063477), FLOAT(12.225997924804688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-14.03499984741211), FLOAT(1.431999683380127), FLOAT(12.141998291015625), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvTekosi', FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(19), '<#E[110[autoE0]]#M_0#B_0>', 'Mesmo assim, enquanto o sistema estiver usável, vai', INT(10), 'continuar ligado a ela em segundo plano.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', '<K>E mais, no momento em que a Srta. Claudel se conectar,', INT(10), 'todas as infos serão compartilhadas entre ela e o avatar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_A#B_0>', '<K>Certo... Então tecnicamente, a Agnès pode se juntar a nós', INT(10), 'pro nosso próximo ataque final.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumi'])
    Command("Cmd_text_06", [INT(3), '<#E[1110[autoE0]]#M_0#B_0>', 'Não dá pra terminar esse 4SPG grande pra cacete sem a sua', INT(10), 'assistente número um, dá?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(12), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(200), '#E_0#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(2), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(12), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(11), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(5), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(12), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(0), INT(200), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[998[autoE8]]#M_0#B_0>', 'Com certeza. Valeu mesmo, Marezinha.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.449996948242188), FLOAT(1.8399996757507324), FLOAT(10.440998077392578), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.530998229980469), FLOAT(1.7579998970031738), FLOAT(10.838996887207031), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.448997497558594), FLOAT(1.8399996757507324), FLOAT(10.441997528076172), INT(20), INT(2), INT(-1)])
    CallFunction("camera_eye", [FLOAT(-11.611000061035156), FLOAT(1.7859997749328613), FLOAT(10.814998626708984), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(200), '<#L[7]#G[4]#M_2#B_0>', INT(11), INT(41086), 'Eu canso de FALAR pra não me chamar de... Ah, esquece.', INT(10), 'Até mais, Van.'])
    CallFunction("wait", [FLOAT(2.799999237060547)])
    CallFunction("chr_face", [INT(200), '#E[98[autoE8]]#M_0#B[7]'])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_face", [INT(200), '#E[PP4[autoE4]]#M_4#B[0]'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.441997528076172), FLOAT(1.8389997482299805), FLOAT(10.430999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-11.552997589111328), FLOAT(138.052978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.556999921798706), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(15.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(-11.441997528076172), FLOAT(1.8329997062683105), FLOAT(10.428997039794922), INT(10), INT(2), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7039999961853027), INT(10), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [INT(4), FLOAT(0.0), INT(3)])
    Command("Cmd_text_06", [INT(200), '<#E[1111111111111111112]#M_0#B_0>', INT(11), INT(41087), 'Me promete... que você vai manter o seu jeito até o fim —', INT(10), 'ou até depois dele, onde quer que isso te leve.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(41164), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3007), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(-2), INT(200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("chr_set_alpha", [INT(200), INT(0), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("chr_set_stealth", [INT(200), INT(1), FLOAT(0.3999999761581421), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("flag", [INT(33566)])
    JumpWhenFalse("Loc_16", LoadResult(0))
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])

    Label("Loc_16")

    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41200), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("WHITE_FADE_OUT", [FLOAT(2.0), FLOAT(2.0)])
    CallFunction("flag", [INT(33566)])
    JumpWhenFalse("Loc_17", LoadResult(0))
    CallFunction("wait", [INT(2)])

    Label("Loc_17")

    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12f08
    set_current_function("SB_09G_03_00_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system2.ED9_3_04_01_SetUpadate_AGNES', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33566), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_09G_03_00_END

    CallFunctionFromAnotherScript("system2", "ED9_3_04_01_SetUpadate_AGNES", [])
    CallFunction("flag", [INT(33566)])
    JumpWhenFalse("Loc_18", isfalse(LoadResult(0)))
    CallFunction("event_reset_allskip", [])
    CallFunction("game_update_free_dungeon_clear_state", [])
    CallFunction("wait", [INT(0)])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(5)])
    CallFunction("game_end_free_dungeon", [])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(1)])

    Label("Loc_18")

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13000
    set_current_function("FD_BTL_09_SP")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(6060), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_09_SP

    CallFunction("EVENT_BEGIN", [INT(6060)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1302d
    set_current_function("FD_BTL_09_SP_END")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33564), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33566), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(33568), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2070), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(2066), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions FD_BTL_09_SP_END

    CallFunction("flag", [INT(33564)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(33566)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_0"), isfalse(LoadResult(0))))
    CallFunction("flag", [INT(33568)])
    JumpWhenFalse("Loc_20", LoadResult(0))
    CallFunction("EVENT_NEXT", [INT(2070), INT(0)])
    JUMP('Loc_21')

    Label("Loc_20")

    CallFunction("EVENT_NEXT", [INT(2066), INT(0)])

    Label("Loc_21")

    JUMP('Loc_22')

    Label("Loc_19")

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("game_open_free_dungeon_floor_reward", [INT(5)])
    CallFunction("EVENT_END", [])
    CallFunction("game_open_free_dungeon_menu", [INT(3), INT(1)])

    Label("Loc_22")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()