from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l4000",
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
	name= "CHR_SHOW",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CN_09_00_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_09_00_03_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_09_00_06",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CN_09_00_06_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "EV_01_09_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_09_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_31_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_01_31_00_END",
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
	name= "Insa_04",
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
	name= "chr_attach_set_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_reset_flag",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "map_start_loop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "movie_play",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "movie_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_is_reserve",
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
	name= "reset_flag_range",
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
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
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
	name= "ui_close_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_phone_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(0)],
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
#original file addr: 0x615c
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
#original file addr: 0x6172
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
#original file addr: 0x618d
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
#original file addr: 0x61a3
    set_current_function("reset_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag_range

    Command("Cmd_system_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x61be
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
#original file addr: 0x61e8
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
#original file addr: 0x6203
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
#original file addr: 0x621e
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
#original file addr: 0x6243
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
#original file addr: 0x6263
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
#original file addr: 0x627e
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
#original file addr: 0x62a8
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
#original file addr: 0x62c3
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
#original file addr: 0x62e3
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
#original file addr: 0x630d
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
#original file addr: 0x633c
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
#original file addr: 0x636b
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
#original file addr: 0x639a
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
#original file addr: 0x63bf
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
#original file addr: 0x63e4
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
#original file addr: 0x63ff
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
#original file addr: 0x6424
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
#original file addr: 0x6449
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
#original file addr: 0x645f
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
#original file addr: 0x646c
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
#original file addr: 0x64a5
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
#original file addr: 0x64c0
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
#original file addr: 0x64e0
    set_current_function("movie_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_play

    Command("Cmd_movies_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6500
    set_current_function("movie_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_wait

    Command("Cmd_movies_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6516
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
#original file addr: 0x652c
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
#original file addr: 0x6539
    set_current_function("map_start_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_start_loop_move

    Command("Cmd_map_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6554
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
#original file addr: 0x656f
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
#original file addr: 0x6594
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
#original file addr: 0x65b4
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
#original file addr: 0x65d9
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
#original file addr: 0x65fe
    set_current_function("chr_attach_set_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(93), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_offset

    Command("Cmd_characters_5D", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6642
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
#original file addr: 0x665d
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
#original file addr: 0x6678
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
#original file addr: 0x66a7
    set_current_function("party_is_reserve")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_reserve

    Command("Cmd_party_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x66be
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
#original file addr: 0x66d9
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
#original file addr: 0x66f8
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
#original file addr: 0x6710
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
#original file addr: 0x6734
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
#original file addr: 0x6741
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
#original file addr: 0x674e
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
#original file addr: 0x676e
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
#original file addr: 0x6784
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
#original file addr: 0x679f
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
#original file addr: 0x67df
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
#original file addr: 0x6813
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
#original file addr: 0x6829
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
#original file addr: 0x684e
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
#original file addr: 0x6878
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
#original file addr: 0x68a2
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
#original file addr: 0x68b8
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
#original file addr: 0x68d8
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
#original file addr: 0x68fd
    set_current_function("ui_open_phone_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_phone_cutin

    Command("Cmd_ui_0C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x692c
    set_current_function("ui_close_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_close_cutin

    Command("Cmd_ui_12", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6947
    set_current_function("DOF_ON")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 67,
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
#original file addr: 0x69f5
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
#original file addr: 0x6a2b
    set_current_function("CHR_SHOW")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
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
#original file addr: 0x6a6a
    set_current_function("CHR_ERASE")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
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
#original file addr: 0x6aa9
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6aeb
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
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
#original file addr: 0x6bd6
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6c06
    set_current_function("Init")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_start_loop_move", [FLOAT(-8.0), FLOAT(0.5)])
    CallFunction("map_start_loop_move", [FLOAT(32.0), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6c45
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6c5d
    set_current_function("EV_01_09_02")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(218), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.929999351501465), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(3.4670000076293945), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.783999443054199), UNDEF(0x0), FLOAT(165.27197265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1469993591308594), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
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
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(40311), UNDEF(0x0), 'chr0502', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr0501', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), 'chr5551', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), 'chr0590', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), 'chr0551_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), 'chr0530a', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), 'chr5590a', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'vtrain001', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'vtrain000', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.199996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40553), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'base00', UNDEF(0x0), INT(40554), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-18.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), FLOAT(-3.0239992141723633), UNDEF(0x0), FLOAT(0.18000000715255737), UNDEF(0x0), FLOAT(21.055999755859375), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), 'wait2', UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40313), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40319), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40312), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40311), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSleepSit', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40317), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKabemotareLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.751999855041504), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(0.5199999809265137), UNDEF(0x0), FLOAT(175.03594970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.9079999923706055), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-2.1379995346069336), UNDEF(0x0), FLOAT(51.683990478515625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.8909997940063477), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-1.3680000305175781), UNDEF(0x0), FLOAT(98.7039794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.7679996490478516), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-0.6089999675750732), UNDEF(0x0), FLOAT(46.64299011230469), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(4.1399993896484375), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-3.8929996490478516), UNDEF(0x0), FLOAT(278.9739990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(4.168998718261719), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-3.1919994354248047), UNDEF(0x0), FLOAT(264.1519775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(4.168998718261719), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-2.440999984741211), UNDEF(0x0), FLOAT(264.1519775390625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), FLOAT(4.161998748779297), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-6.670000076293945), UNDEF(0x0), FLOAT(288.6820068359375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40317), UNDEF(0x0), FLOAT(4.267000198364258), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-5.61199951171875), UNDEF(0x0), FLOAT(117.50997924804688), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40318), UNDEF(0x0), FLOAT(4.184999465942383), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-4.606998443603516), UNDEF(0x0), FLOAT(168.31597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40321), UNDEF(0x0), FLOAT(4.355998992919922), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-5.934000015258789), UNDEF(0x0), FLOAT(72.16497802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), FLOAT(4.13599967956543), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-1.3020000457763672), UNDEF(0x0), FLOAT(265.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), FLOAT(4.104000091552734), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(2.214999198913574), UNDEF(0x0), FLOAT(279.0880126953125), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), FLOAT(4.118999481201172), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(2.8199996948242188), UNDEF(0x0), FLOAT(270.125), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), INT(40317), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40319), UNDEF(0x0), INT(40312), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), INT(40319), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2479991912841797), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(3.4589996337890625), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.295000076293945), UNDEF(0x0), FLOAT(168.34295654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.281999588012695), UNDEF(0x0), FLOAT(2.1399993896484375), UNDEF(0x0), FLOAT(-3.2309999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.934999465942383), UNDEF(0x0), FLOAT(120.89999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5269994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.217998504638672), UNDEF(0x0), FLOAT(2.1359996795654297), UNDEF(0x0), FLOAT(-3.339999198913574), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E[11111110[autoE0]]#M[#60sW+4#70s0000+5010#60sW+4#70s00+50]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8819999694824219), UNDEF(0x0), FLOAT(2.0699996948242188), UNDEF(0x0), FLOAT(-1.934999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.6040000915527344), UNDEF(0x0), FLOAT(1.9699997901916504), UNDEF(0x0), FLOAT(-0.7009999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7579998970031738), UNDEF(0x0), FLOAT(2.0299997329711914), UNDEF(0x0), FLOAT(-1.741999626159668), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[G]#M[#60sW+4#70s000+5010#60sW+4#70s00+50]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookakiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[5]#M_4#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6739997863769531), UNDEF(0x0), FLOAT(2.5829992294311523), UNDEF(0x0), FLOAT(0.19499999284744263), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.02199999988079071), UNDEF(0x0), FLOAT(-17.93199920654297), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8940000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7729997634887695), UNDEF(0x0), FLOAT(2.5789995193481445), UNDEF(0x0), FLOAT(0.22699999809265137), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M[#60sW+4#70s00+501000#60sW+4#70s00+50]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[9]#M[#70sX232X2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6979999542236328), UNDEF(0x0), FLOAT(2.6669998168945312), UNDEF(0x0), FLOAT(0.4390000104904175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-10.657997131347656), UNDEF(0x0), FLOAT(-52.2919921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0479998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.178999900817871), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40552), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40553), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40554), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(150), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(40551), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_7#G[2]#M[H]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_09_02

    CallFunction("EVENT_BEGIN", [INT(218)])
    CallFunction("camera_lookat", [FLOAT(3.929999351501465), FLOAT(2.0), FLOAT(3.4670000076293945), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.783999443054199), FLOAT(165.27197265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.1469993591308594), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_2", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_2")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_3")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(40311), 'chr0502', '', INT(0)])
    CallFunction("chr_create", [INT(40312), 'chr0501', '', INT(0)])
    CallFunction("chr_create", [INT(40313), 'chr5551', '', INT(0)])
    CallFunction("chr_create", [INT(40317), 'chr0590', '', INT(0)])
    CallFunction("chr_create", [INT(40318), 'chr0551_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40319), 'chr0530a', '', INT(0)])
    CallFunction("chr_create", [INT(40321), 'chr5590a', '', INT(0)])
    CallFunction("chr_create", [INT(40551), 'vtrain000', '', INT(0)])
    CallFunction("chr_create", [INT(40552), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40553), 'vtrain001', '', INT(0)])
    CallFunction("chr_create", [INT(40554), 'vtrain000', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40313), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40317), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40318), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40321), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40311), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40312), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40319), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40551), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40552), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40553), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40554), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(40551), or1(INT(4), INT(8))])
    CallFunction("chr_attach_chr", [INT(40551), 'base00', INT(40552), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.199996948242188)])
    CallFunction("chr_attach_chr", [INT(40552), 'base00', INT(40553), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_attach_chr", [INT(40553), 'base00', INT(40554), FLOAT(0.0), FLOAT(0.0), FLOAT(-18.0)])
    CallFunction("chr_set_pos", [INT(40551), FLOAT(-3.0239992141723633), FLOAT(0.18000000715255737), FLOAT(21.055999755859375), FLOAT(180.0)])
    CallFunction("chr_play_animeclip", [INT(40551), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40552), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40553), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40554), 'wait2', INT(0), INT(0), INT(0)])
    CallFunction("CHR_ERASE", [INT(40551)])
    CallFunction("CHR_ERASE", [INT(40552)])
    CallFunction("CHR_ERASE", [INT(40553)])
    CallFunction("CHR_ERASE", [INT(40554)])
    CallFunction("chr_face", [INT(40311), '#E[1]#M_0#B_0'])
    CallFunction("chr_set_flag", [INT(40551), INT(16)])
    CallFunction("chr_set_flag", [INT(40552), INT(16)])
    CallFunction("chr_set_flag", [INT(40553), INT(16)])
    CallFunction("chr_set_flag", [INT(40554), INT(16)])
    Command("SetAnimation", [INT(40313), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40319), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40312), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(40311), INT(2), 'AniEvSleepSit', INT(0)])
    Command("SetAnimation", [INT(40317), INT(2), 'AniEvGyuRyoteLoop', INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniSitWait', INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvKabemotareLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiSitLoop', INT(0), FLOAT(1.0)])
    CallFunction("chr_face", [INT(40312), '#E_0#M_A#B_0'])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.751999855041504), FLOAT(1.0999999046325684), FLOAT(0.5199999809265137), FLOAT(175.03594970703125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(1.9079999923706055), FLOAT(1.0999999046325684), FLOAT(-2.1379995346069336), FLOAT(51.683990478515625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(1.8909997940063477), FLOAT(1.0999999046325684), FLOAT(-1.3680000305175781), FLOAT(98.7039794921875)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(1.7679996490478516), FLOAT(1.0999999046325684), FLOAT(-0.6089999675750732), FLOAT(46.64299011230469)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(4.1399993896484375), FLOAT(1.0999999046325684), FLOAT(-3.8929996490478516), FLOAT(278.9739990234375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(4.168998718261719), FLOAT(1.0999999046325684), FLOAT(-3.1919994354248047), FLOAT(264.1519775390625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(4.168998718261719), FLOAT(1.0999999046325684), FLOAT(-2.440999984741211), FLOAT(264.1519775390625)])
    CallFunction("chr_set_pos", [INT(40313), FLOAT(4.161998748779297), FLOAT(1.0999999046325684), FLOAT(-6.670000076293945), FLOAT(288.6820068359375)])
    CallFunction("chr_set_pos", [INT(40317), FLOAT(4.267000198364258), FLOAT(1.0999999046325684), FLOAT(-5.61199951171875), FLOAT(117.50997924804688)])
    CallFunction("chr_set_pos", [INT(40318), FLOAT(4.184999465942383), FLOAT(1.0999999046325684), FLOAT(-4.606998443603516), FLOAT(168.31597900390625)])
    CallFunction("chr_set_pos", [INT(40321), FLOAT(4.355998992919922), FLOAT(1.0999999046325684), FLOAT(-5.934000015258789), FLOAT(72.16497802734375)])
    CallFunction("chr_set_pos", [INT(40311), FLOAT(4.13599967956543), FLOAT(1.0999999046325684), FLOAT(-1.3020000457763672), FLOAT(265.3189697265625)])
    CallFunction("chr_set_pos", [INT(40312), FLOAT(4.104000091552734), FLOAT(1.0999999046325684), FLOAT(2.214999198913574), FLOAT(279.0880126953125)])
    CallFunction("chr_set_pos", [INT(40319), FLOAT(4.118999481201172), FLOAT(1.0999999046325684), FLOAT(2.8199996948242188), FLOAT(270.125)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(2), INT(0)])
    CallFunction("chr_look_chr", [INT(40313), INT(40317), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(5), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(4), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(5), INT(0)])
    CallFunction("chr_look_chr", [INT(40319), INT(40312), INT(0)])
    CallFunction("chr_look_chr", [INT(40312), INT(40319), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(5.0)])
    CallFunction("camera_lookat", [FLOAT(3.2479991912841797), FLOAT(2.0), FLOAT(3.4589996337890625), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.295000076293945), FLOAT(168.34295654296875), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(40601), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(4.281999588012695), FLOAT(2.1399993896484375), FLOAT(-3.2309999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.934999465942383), FLOAT(120.89999389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.5269994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.217998504638672), FLOAT(2.1359996795654297), FLOAT(-3.339999198913574), INT(10), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(4), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s0]#B_0'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTeburiSit', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(5), '#E[11111110[autoE0]]#M[#60sW+4#70s0000+5010#60sW+4#70s00+50]#B_0'])
    CallFunction("CHR_HEAD_YES", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8819999694824219), FLOAT(2.0699996948242188), FLOAT(-1.934999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(3.6040000915527344), FLOAT(1.9699997901916504), FLOAT(-0.7009999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7579998970031738), FLOAT(2.0299997329711914), FLOAT(-1.741999626159668), INT(10), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(2), '#E_0#M[#60sW+4#70s00+5010#60sW+4#70s0]#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(1), '#E[G]#M[#60sW+4#70s000+5010#60sW+4#70s00+50]#B_0'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHookakiSit', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("chr_face", [INT(2), '#E[5]#M_4#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.6739997863769531), FLOAT(2.5829992294311523), FLOAT(0.19499999284744263), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.02199999988079071), FLOAT(-17.93199920654297), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8940000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7729997634887695), FLOAT(2.5789995193481445), FLOAT(0.22699999809265137), INT(10), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(3), '#E_0#M[#60sW+4#70s00+501000#60sW+4#70s00+50]#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E[9]#M[#70sX232X2]#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_play_se", [INT(40201), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_0#G[2]#M_2#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_reset", [INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneLook', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(40201), FLOAT(0.09999999403953552)])
    CallFunction("camera_lookat", [FLOAT(1.6979999542236328), FLOAT(2.6669998168945312), FLOAT(0.4390000104904175), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-10.657997131347656), FLOAT(-52.2919921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0479998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.178999900817871), INT(10), INT(0), INT(-1)])
    CallFunction("CHR_SHOW", [INT(40551)])
    CallFunction("CHR_SHOW", [INT(40552)])
    CallFunction("CHR_SHOW", [INT(40553)])
    CallFunction("CHR_SHOW", [INT(40554)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_move_forward", [INT(40551), INT(150), INT(20), INT(0), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40551), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#L_7#G[2]#M[H]#B_0'])
    CallFunction("wait", [FLOAT(1.5)])
    CallFunction("sound_stop_se", [INT(40601), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x83c0
    set_current_function("EV_01_09_02_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(4406), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = ['insa_04', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_09_02_END

    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("event_reset_allskip", [])
    CallFunction("SOUND_PLAY_BGM", [INT(4406), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("movie_play", ['insa_04', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8504
    set_current_function("EV_01_31_00")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(264), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8909997940063477), UNDEF(0x0), FLOAT(2.6669998168945312), UNDEF(0x0), FLOAT(-4.840000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.476999282836914), UNDEF(0x0), FLOAT(2.802000045776367), UNDEF(0x0), FLOAT(-4.008998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_1113', UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#L_0#G[5]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.794999599456787), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-4.791999816894531), UNDEF(0x0), FLOAT(82.8179931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(1.8480000495910645), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-5.944999694824219), UNDEF(0x0), FLOAT(280.4659423828125), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_0#G[2]#M[2]#B_0>', UNDEF(0x0), '<K>(Oh. Look who it is.)', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10503), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), "Girl's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40594), UNDEF(0x0), '<C1>I apologize for calling you so late.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Is now a good time to talk?', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Er...', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0819997787475586), UNDEF(0x0), FLOAT(2.6009998321533203), UNDEF(0x0), FLOAT(-4.947999954223633), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[998]#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7979998588562012), UNDEF(0x0), FLOAT(2.4559993743896484), UNDEF(0x0), FLOAT(-5.944999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.42599868774414), UNDEF(0x0), FLOAT(160.85400390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8190000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9579999446868896), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#L_0#G[5]#M[2]#B_0>', UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8680000305175781), UNDEF(0x0), FLOAT(2.6619997024536133), UNDEF(0x0), FLOAT(-4.792999267578125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-6.58599853515625), UNDEF(0x0), FLOAT(-43.305999755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2379999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(17.899993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8969998359680176), UNDEF(0x0), FLOAT(2.658999443054199), UNDEF(0x0), FLOAT(-4.7649993896484375), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3999996185302734), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M[2+3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLook', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Sure, no problem.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Work just wrapped up for the day.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40222), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "<C1>Much appreciated. I'd like to follow up on the matter", UNDEF(0x0), INT(10), UNDEF(0x0), 'we previously discussed.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<C1>The team in charge of the Garten project—the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Crossbell branch of the Epstein Foundation—', UNDEF(0x0), INT(10), UNDEF(0x0), 'contacted me.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<C1>It seems they've successfully secured a route of attack", UNDEF(0x0), INT(10), UNDEF(0x0), 'into the Second Domain of the Grim Garten.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "<K><E0>That was fast. Though I guess it's only natural with a", UNDEF(0x0), INT(10), UNDEF(0x0), 'pair of geniuses on staff.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), '<C1>Hmm... You really are well informed.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), "<C1>You don't appear to have anyone else present, and", UNDEF(0x0), INT(10), UNDEF(0x0), "we're in no particular hurry.", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<C1>So you're welcome to address this at whatever time is", UNDEF(0x0), INT(10), UNDEF(0x0), 'convenient for you and your group from tomorrow', UNDEF(0x0), INT(10), UNDEF(0x0), 'onward.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), "<C1>Of course, if you're busy and need to deprioritize,", UNDEF(0x0), INT(10), UNDEF(0x0), "that's perfectly fine, too.", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<K>Well...', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>I'd like to show a couple people around the place, so", UNDEF(0x0), INT(10), UNDEF(0x0), 'we might actually get to it tonight.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>Kinda busy at the moment, though. I'll give you a", UNDEF(0x0), INT(10), UNDEF(0x0), 'ring if things line up.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E[11111110[autoE0]]#M_A#B_0>', UNDEF(0x0), "<C1>Acknowledged. Then if you'll excuse—", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), "Woman's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40595), UNDEF(0x0), "<C1>Hey, Alty, where's that Xipha standard", UNDEF(0x0), INT(10), UNDEF(0x0), 'communication unit again?', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#L[#70s10[autoL0]]#G[2]#M_0#B[07]', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-50), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40596), UNDEF(0x0), '<C1>I just wanna give the default settings a quick check', UNDEF(0x0), INT(10), UNDEF(0x0), 'before we touch down.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#L_0#G[2#150w4]#M_0#B[7]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40597), UNDEF(0x0), "<C1>Ah, it's, um—actually, could this wait a moment? I'm", UNDEF(0x0), INT(10), UNDEF(0x0), 'in the middle of a call right now.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), "Woman's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(183), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(40598), UNDEF(0x0), "<C1>Whoops, sorry! I'll just bug someone else about it.", UNDEF(0x0), INT(10), UNDEF(0x0), 'Hey, Crooow!', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[9]#M[G+8]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "<K>...I don't recognize that voice, but I think I can piece", UNDEF(0x0), INT(10), UNDEF(0x0), 'the situation together.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), "<C1>Well... I'll have to ask that you refrain from prying", UNDEF(0x0), INT(10), UNDEF(0x0), 'too deeply.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(21), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), '<C1>In any event, please get in touch if you decide to take', UNDEF(0x0), INT(10), UNDEF(0x0), 'on the Garten. Goodbye for now.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), '#E[1]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(21), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvMokurei', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuanLoop', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), '<K>Hoo boy... Things must be pretty hectic over there.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), '<K>(Pretty sure that was an aircraft engine I heard... No', UNDEF(0x0), INT(10), UNDEF(0x0), "doubt they're making their way on-site right now.)", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7669997215270996), UNDEF(0x0), FLOAT(2.37399959564209), UNDEF(0x0), FLOAT(-5.944999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.413997650146484), UNDEF(0x0), FLOAT(-166.865966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.040999412536621), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7029995918273926), UNDEF(0x0), FLOAT(2.37399959564209), UNDEF(0x0), FLOAT(-5.931999206542969), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7939996719360352), UNDEF(0x0), FLOAT(2.660999298095703), UNDEF(0x0), FLOAT(-4.847999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.385997772216797), UNDEF(0x0), FLOAT(-62.94599914550781), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0419998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.126999855041504), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M[0]#B_0>', UNDEF(0x0), "(Stuff's probably about to go down here, too, but I", UNDEF(0x0), INT(10), UNDEF(0x0), 'oughta squeeze in some virtual reality work when', UNDEF(0x0), INT(10), UNDEF(0x0), 'I can.)', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M[0]#B_0>', UNDEF(0x0), '(Should be able to access it from any of those remote', UNDEF(0x0), INT(10), UNDEF(0x0), 'portals out and about.)', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_31_00

    CallFunction("EVENT_BEGIN", [INT(264)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8909997940063477), FLOAT(2.6669998168945312), FLOAT(-4.840000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.476999282836914), FLOAT(2.802000045776367), FLOAT(-4.008998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_1113'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(21), '', '', INT(0)])
    CallFunction("chr_create", [INT(183), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(21), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(183), INT(0), INT(0)])
    CallFunction("chr_face", [INT(159), '#L_0#G[5]#M_2#B_0'])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneTalkLoop', INT(0)])
    CallFunction("CHR_ERASE", [INT(21)])
    CallFunction("CHR_ERASE", [INT(183)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.794999599456787), FLOAT(1.0999999046325684), FLOAT(-4.791999816894531), FLOAT(82.8179931640625)])
    CallFunction("chr_set_pos", [INT(159), FLOAT(1.8480000495910645), FLOAT(1.0999999046325684), FLOAT(-5.944999694824219), FLOAT(280.4659423828125)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(40601), FLOAT(-14.0), FLOAT(0.5), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_play_se", [INT(40201), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#L_0#G[2]#M[2]#B_0>', '<K>(Ah. Olha só quem é.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(40201), FLOAT(0.09999999403953552)])
    CallFunction("sound_play_se", [INT(10503), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_display_name", [INT(21), 'Voz de Garota'])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_0#B_0>', INT(11), INT(40594), '<C1>Peço desculpas por ligar tão tarde.', INT(10), 'Pode falar agora?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(21), ''])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0>', '<K>Er...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.0819997787475586), FLOAT(2.6009998321533203), FLOAT(-4.947999954223633), FLOAT(3.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(40601), FLOAT(-6.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_face", [INT(0), '#E[998]#M_2#B[3]'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7979998588562012), FLOAT(2.4559993743896484), FLOAT(-5.944999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-8.42599868774414), FLOAT(160.85400390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8190000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9579999446868896), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(159), '<#L_0#G[5]#M[2]#B_0>', '...'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(1.8680000305175781), FLOAT(2.6619997024536133), FLOAT(-4.792999267578125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-6.58599853515625), FLOAT(-43.305999755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2379999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(17.899993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8969998359680176), FLOAT(2.658999443054199), FLOAT(-4.7649993896484375), INT(10), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.3999996185302734)])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E[1]#M[2+3]#B_0'])
    CallFunction("wait", [FLOAT(0.8999998569488525)])
    CallFunction("chr_face", [INT(0), '#E_0#M[2]#B_0'])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(0), FLOAT(0.5)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneLook', FLOAT(1.0), INT(1), INT(64)])
    CallFunction("chr_set_animeclip_blend_easing", [INT(0), INT(3), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_se_volume", [INT(40601), FLOAT(-14.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Claro, sem problemas.', INT(10), 'O trabalho acabou de encerrar por hoje.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40222), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_open_phone_cutin", [INT(1), INT(1), INT(21), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_06", [INT(21), '<#E[1]#M_0#B_0>', '<C1>Agradeço muito. Eu gostaria de dar andamento ao assunto', INT(10), 'que discutimos anteriormente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_0#B_0>', '<C1>A equipe responsável pelo projeto Garten — a', INT(10), 'filial de Crossbell da Fundação Epstein —', INT(10), 'entrou em contato comigo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_A#B_0>', '<C1>Parece que conseguiram garantir uma rota de ataque', INT(10), 'para o Segundo Domínio do Grim Garten.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#L_0#G[2]#M_0#B_0>', '<K><E0>Isso foi rápido. Mas acho que é natural com', INT(10), 'uma dupla de gênios na equipe.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_A#B_0>', '<C1>Hmm... Você realmente está bem informado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E[1]#M_A#B_0>', '<C1>Não parece ter mais ninguém aí com você, e', INT(10), 'não estamos com pressa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_A#B_0>', '<C1>Então podem lidar com isso no horário que for', INT(10), 'mais conveniente para você e seu grupo a partir', INT(10), 'de amanhã.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#L_0#G[2]#M_A#B_0>', '<C1>Claro, se estiverem ocupados e precisarem despriorizar,', INT(10), 'tudo bem também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<K>Bem...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("sound_set_se_volume", [INT(40601), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunction("sound_set_se_volume", [INT(40601), FLOAT(-14.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(0.0)])
    CallFunction("ui_open_phone_cutin", [INT(1), INT(1), INT(21), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<K>Eu queria mostrar o lugar pra umas pessoas, então', INT(10), 'talvez a gente dê uma olhada ainda hoje à noite.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>Só tô meio ocupado agora. Eu te dou um', INT(10), 'toque se as coisas se acertarem.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(21), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(21), '<#E[11111110[autoE0]]#M_A#B_0>', '<C1>Entendido. Então com sua licença—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(183), 'Voz de Mulher'])
    Command("Cmd_text_06", [INT(183), '<#E_0#M_0#B_0>', INT(11), INT(40595), '<C1>Ei, Alty, cadê aquela unidade de comunicação', INT(10), 'padrão da Xipha mesmo?'])
    CallFunction("wait_prompt", [])
    CallFunction("terminate", [INT(21), INT(0)])
    CallFunction("chr_face", [INT(21), '#L[#70s10[autoL0]]#G[2]#M_0#B[07]'])
    CallFunction("chr_look_dir", [INT(21), INT(0), INT(-50), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(183), '<#E_0#M_0#B_0>', INT(11), INT(40596), '<C1>Só quero dar uma checada rápida nas configurações padrão', INT(10), 'antes de a gente pousar.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(183), ''])
    Command("Cmd_text_06", [INT(21), '<#L_0#G[2#150w4]#M_0#B[7]>', INT(11), INT(40597), '<C1>Ah, é, hum—na verdade, isso pode esperar? Estou', INT(10), 'no meio de uma ligação agora.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(183), 'Voz de Mulher'])
    Command("Cmd_text_06", [INT(183), '<#E_0#M_0#B_0>', INT(11), INT(40598), '<C1>Opa, foi mal! Vou perturbar outra pessoa então.', INT(10), 'Ei, Crooow!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(183), ''])
    CallFunction("chr_face", [INT(21), '#E[9]#M[G+8]#B_0'])
    CallFunction("chr_look_dir", [INT(21), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>...Não reconheço essa voz, mas acho que consigo', INT(10), 'entender a situação.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_8#M_A#B_0>', '<C1>Bem... vou ter que pedir para não investigar', INT(10), 'muito a fundo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(21), '<#E_0#M_A#B_0>', '<C1>De qualquer forma, entre em contato se decidirem', INT(10), 'encarar o Garten. Adeus por enquanto.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(21), FLOAT(0.5)])
    CallFunction("chr_face", [INT(21), '#E[1]#M_A#B_0'])
    Command("SetAnimation", [INT(21), INT(2), 'AniEvMokurei'])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_play_se", [INT(40223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(159), INT(-15), INT(0), INT(0)])
    Command("SetAnimation", [INT(0), INT(3), 'AniDetachPhone'])
    Command("SetAnimation", [INT(0), INT(2), 'AniWait', INT(0)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvHuanLoop', INT(0)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_0#B_0>', '<K>Vixe... As coisas devem estar bem agitadas por lá.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M[2]#B_0>', '<K>(Tenho quase certeza que ouvi o motor de uma aeronave... Sem', INT(10), 'dúvida estão indo pro local agora mesmo.)'])
    CallFunction("wait_prompt", [])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(1.7669997215270996), FLOAT(2.37399959564209), FLOAT(-5.944999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(13.413997650146484), FLOAT(-166.865966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.040999412536621), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7029995918273926), FLOAT(2.37399959564209), FLOAT(-5.931999206542969), INT(8), INT(0), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(0), INT(159), FLOAT(0.5)])
    CallFunction("sound_set_se_volume", [INT(40601), FLOAT(-6.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(1.7939996719360352), FLOAT(2.660999298095703), FLOAT(-4.847999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.385997772216797), FLOAT(-62.94599914550781), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0419998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.126999855041504), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_8#M[0]#B_0>', '(As coisas provavelmente vão esquentar por aqui também, mas eu', INT(10), 'deveria encaixar um trabalho de realidade virtual quando', INT(10), 'eu puder.)'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M[0]#B_0>', '(Deve dar pra acessar de qualquer um daqueles portais', INT(10), 'remotos por aí.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_se", [INT(40601), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ba5
    set_current_function("EV_01_31_00_END")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_01_31_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9bc9
    set_current_function("CN_09_00_03")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(3163), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5200), UNDEF(0x0), INT(5399), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5261), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7279999256134033), UNDEF(0x0), FLOAT(2.3269996643066406), UNDEF(0x0), FLOAT(-4.7649993896484375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.366998672485352), UNDEF(0x0), FLOAT(111.11898803710938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4019994735717773), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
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
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(4.130998611450195), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-8.030998229980469), UNDEF(0x0), FLOAT(276.368896484375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(4.105998992919922), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-7.409999847412109), UNDEF(0x0), FLOAT(250.21197509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(2.508999824523926), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'e11kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.6399998664855957), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7379999160766602), UNDEF(0x0), FLOAT(2.3269996643066406), UNDEF(0x0), FLOAT(-7.7089996337890625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.8470001220703125), UNDEF(0x0), FLOAT(95.85598754882812), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.4019994735717773), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40600), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40600), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.327999114990234), UNDEF(0x0), FLOAT(1.9730000495910645), UNDEF(0x0), FLOAT(-8.030998229980469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.823999404907227), UNDEF(0x0), FLOAT(127.37399291992188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.13700008392334), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0369997024536133), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachMemo', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(55.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M[00100100100110010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After that, Van and Renne rode the subway across the', UNDEF(0x0), INT(10), UNDEF(0x0), 'capital, gathering hints as they went along.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_03

    CallFunction("EVENT_BEGIN", [INT(3163)])
    CallFunction("reset_flag_range", [INT(5200), INT(5399)])
    CallFunction("set_flag", [INT(5261)])
    CallFunction("camera_lookat", [FLOAT(-0.7279999256134033), FLOAT(2.3269996643066406), FLOAT(-4.7649993896484375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.366998672485352), FLOAT(111.11898803710938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4019994735717773), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(4.130998611450195), FLOAT(1.0999999046325684), FLOAT(-8.030998229980469), FLOAT(276.368896484375)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(4.105998992919922), FLOAT(1.0999999046325684), FLOAT(-7.409999847412109), FLOAT(250.21197509765625)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(-30.0), FLOAT(0.0), FLOAT(0.09999999403953552)])
    CallFunction("chr_look_dir", [INT(19), FLOAT(-25.0), FLOAT(-30.0), FLOAT(0.09999999403953552)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(2.508999824523926), FLOAT(1.0999999046325684), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_load_model", [INT(0), INT(0), 'e11kmo02', INT(0)])
    CallFunction("chr_attach_obj", [INT(0), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(0), INT(0), FLOAT(-0.0), FLOAT(0.6399998664855957), FLOAT(0.3999999761581421), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(1.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvSianSitLoop', INT(0), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvPhoneLookSitLoop', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(1.7379999160766602), FLOAT(2.3269996643066406), FLOAT(-7.7089996337890625), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.8470001220703125), FLOAT(95.85598754882812), FLOAT(-0.0), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.4019994735717773), FLOAT(4.0), INT(3), INT(-1)])
    CallFunction("sound_play_se", [INT(40600), FLOAT(-2.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.5)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(40600), FLOAT(0.19999998807907104)])
    CallFunction("sound_play_se", [INT(40601), FLOAT(-2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.327999114990234), FLOAT(1.9730000495910645), FLOAT(-8.030998229980469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.823999404907227), FLOAT(127.37399291992188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.13700008392334), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.0369997024536133), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvToridasiKamiSit', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(3), 'AniAttachMemo', INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_look_dir", [INT(0), FLOAT(-20.0), FLOAT(55.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#E_0#M[00100100100110010]#B_0'])
    CallFunction("wait", [FLOAT(1.1999998092651367)])
    CallFunction("sound_stop_se", [INT(40601), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), '<C1>Depois disso, Van e Renne pegaram o metrô pela', INT(10), 'capital, reunindo pistas pelo caminho.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa3a3
    set_current_function("CN_09_00_03_END")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_03_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa3f4
    set_current_function("CN_09_00_06")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(3166), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5200), UNDEF(0x0), INT(5399), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(5261), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9989995956420898), UNDEF(0x0), FLOAT(2.1329994201660156), UNDEF(0x0), FLOAT(-7.257999420166016), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2760000228881836), UNDEF(0x0), FLOAT(-152.7039794921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8869998455047607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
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
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.9119997024536133), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-6.709999084472656), UNDEF(0x0), FLOAT(88.66000366210938), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(1.8869996070861816), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), FLOAT(-7.414999008178711), UNDEF(0x0), FLOAT(62.50299072265625), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), 'e11kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6399998664855957), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachMemo', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>'This is the final riddle.'", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>'The hidden treasure can be found where the kitty", UNDEF(0x0), INT(10), UNDEF(0x0), "and the spriggan first met.'", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_E#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>Now hold on a second.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'Heh. The other riddles have been rather indirect, but', UNDEF(0x0), INT(10), UNDEF(0x0), 'this one gets straight to the point.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8480000495910645), UNDEF(0x0), FLOAT(2.1889991760253906), UNDEF(0x0), FLOAT(-7.062999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1579999923706055), UNDEF(0x0), FLOAT(-67.427001953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4730000495910645), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvToridasiKamiSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "'Where the kitty and the spriggan first met.' Do you", UNDEF(0x0), INT(10), UNDEF(0x0), 'remember, Van?', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), 'How could I forget?', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Let's not waste any more time.", UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), 'Right.', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7259998321533203), UNDEF(0x0), FLOAT(2.184999465942383), UNDEF(0x0), FLOAT(-7.396999359130859), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5399999618530273), UNDEF(0x0), FLOAT(2.2529993057250977), UNDEF(0x0), FLOAT(-6.883998870849609), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6929998397827148), UNDEF(0x0), FLOAT(2.221999168395996), UNDEF(0x0), FLOAT(-7.342998504638672), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[8]#M[A]#B[7]>', UNDEF(0x0), '(Ever the trickster, I swear...)', UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(40601), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_06

    CallFunction("EVENT_BEGIN", [INT(3166)])
    CallFunction("reset_flag_range", [INT(5200), INT(5399)])
    CallFunction("set_flag", [INT(5261)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.9989995956420898), FLOAT(2.1329994201660156), FLOAT(-7.257999420166016), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.2760000228881836), FLOAT(-152.7039794921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8869998455047607), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(1.9119997024536133), FLOAT(1.0999999046325684), FLOAT(-6.709999084472656), FLOAT(88.66000366210938)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(1.8869996070861816), FLOAT(1.0999999046325684), FLOAT(-7.414999008178711), FLOAT(62.50299072265625)])
    CallFunction("chr_look_dir", [INT(19), FLOAT(-25.0), FLOAT(-30.0), FLOAT(0.09999999403953552)])
    CallFunction("chr_attach_load_model", [INT(0), INT(0), 'e11kmo02', INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniSitWait', INT(0), FLOAT(1.0)])
    CallFunction("chr_attach_obj", [INT(0), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(0), INT(0), FLOAT(0.0), FLOAT(0.6399998664855957), FLOAT(0.3999999761581421), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(1.0), FLOAT(0.5)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvToridasiKamiSitLoop', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(19), INT(3), 'AniAttachMemo', INT(0), FLOAT(1.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(0), INT(19), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(19), '#E_2#M[2]#B_0'])
    CallFunction("sound_play_se", [INT(40601), FLOAT(-4.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(65535), "<C1>'Esta é a charada final.'"])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), "<C1>'O tesouro escondido pode ser encontrado onde a gatinha", INT(10), "e o spriggan se encontraram pela primeira vez.'"])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_E#M[2]#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Agora espera um segundo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E[9]#M_0#B_0>', 'Heh. As outras charadas foram bem indiretas, mas', INT(10), 'essa vai direto ao ponto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.8480000495910645), FLOAT(2.1889991760253906), FLOAT(-7.062999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.1579999923706055), FLOAT(-67.427001953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4730000495910645), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(19), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvToridasiKamiSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(19), '<#E_0#M_0#B_0>', "'Onde a gatinha e o spriggan se encontraram pela primeira vez.' Você", INT(10), 'se lembra, Van?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_A#B_0>', 'Como eu poderia esquecer?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_A#B_0>', 'Não vamos perder mais tempo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E[1]#M_0#B_0>', 'Certo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.7259998321533203), FLOAT(2.184999465942383), FLOAT(-7.396999359130859), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.5399999618530273), FLOAT(2.2529993057250977), FLOAT(-6.883998870849609), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1.6929998397827148), FLOAT(2.221999168395996), FLOAT(-7.342998504638672), INT(10), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(19), '<#E[8]#M[A]#B[7]>', '(Sempre pregando peças, fala sério...)'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(40601), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xac4f
    set_current_function("CN_09_00_06_END")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CN_09_00_06_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xaca0
    set_current_function("Insa_04")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(9203), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.7199997901916504), UNDEF(0x0), FLOAT(2.059999465942383), UNDEF(0x0), FLOAT(-62.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.799999237060547), UNDEF(0x0), FLOAT(39.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.19999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7200000286102295), UNDEF(0x0), FLOAT(2.059999465942383), UNDEF(0x0), FLOAT(-61.47999572753906), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.099998474121094), UNDEF(0x0), FLOAT(50.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.569999694824219), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_04

    CallFunction("EVENT_BEGIN", [INT(9203)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(1.7199997901916504), FLOAT(2.059999465942383), FLOAT(-62.69999694824219), INT(0), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.799999237060547), FLOAT(39.5), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.19999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(0.7200000286102295), FLOAT(2.059999465942383), FLOAT(-61.47999572753906), INT(5), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.099998474121094), FLOAT(50.0), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.569999694824219), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_5")

    JumpWhenFalse("Loc_4", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_5')

    Label("Loc_4")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()