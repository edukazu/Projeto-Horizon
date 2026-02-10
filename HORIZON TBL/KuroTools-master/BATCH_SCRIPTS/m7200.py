from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "m7200",
	varin= [],
	varout= [],
    )
    add_function(
	name= "AV_02C_0010",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "EV_02C_13_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_02C_13_02_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "IS_PARTY_IN_1P",
	input_args  = [UNDEF(0x1), UNDEF(0x5)],
	output_args = [],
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
	name= "SB_01_08_02",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SB_01_08_02_END",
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
	name= "ST_Go_Exit",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "ST_PLAY",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "avoice_play",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "chr_curve_add",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_reset",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_animeclip_frame_ratio",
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
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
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
	name= "map_event_box_set_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_get_event_box_index",
	input_args  = [UNDEF(0xa)],
	output_args = [''],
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x62e0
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
#original file addr: 0x62f2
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
#original file addr: 0x6308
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
#original file addr: 0x631e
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
#original file addr: 0x6348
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
#original file addr: 0x6363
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
#original file addr: 0x637e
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
#original file addr: 0x63a3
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
#original file addr: 0x63c3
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
#original file addr: 0x63de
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
#original file addr: 0x6412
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
#original file addr: 0x642d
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
#original file addr: 0x6457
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
#original file addr: 0x646d
    set_current_function("chr_curve_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_reset

    Command("Cmd_characters_11", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6483
    set_current_function("chr_curve_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_add

    Command("Cmd_characters_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x64a8
    set_current_function("chr_curve_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_to

    Command("Cmd_characters_13", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x64cd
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
#original file addr: 0x64fc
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
#original file addr: 0x652b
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
#original file addr: 0x6550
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
#original file addr: 0x6575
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
#original file addr: 0x6590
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
#original file addr: 0x65b5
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
#original file addr: 0x65da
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
#original file addr: 0x65f0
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
#original file addr: 0x660b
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
#original file addr: 0x6618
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
#original file addr: 0x6638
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
#original file addr: 0x6671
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
#original file addr: 0x668c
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
#original file addr: 0x66a2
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
#original file addr: 0x66af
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
#original file addr: 0x66c6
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
#original file addr: 0x66dc
    set_current_function("map_event_box_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_event_box_set_enable

    Command("Cmd_map_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x66f7
    set_current_function("map_get_event_box_index")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_get_event_box_index

    Command("Cmd_map_67", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6709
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
#original file addr: 0x672e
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
#original file addr: 0x6749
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
#original file addr: 0x676e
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
#original file addr: 0x678e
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
#original file addr: 0x67a9
    set_current_function("ST_PLAY")
    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = ['', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.StopperPlay', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ST_PLAY

    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("map_get_event_box_index", [''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunctionFromAnotherScript("system", "StopperPlay", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("VAR_3"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x67f9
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
#original file addr: 0x6818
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
#original file addr: 0x683f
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
#original file addr: 0x6857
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
#original file addr: 0x687b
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
#original file addr: 0x6888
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
#original file addr: 0x68a8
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
#original file addr: 0x68c3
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
#original file addr: 0x6903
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
#original file addr: 0x6937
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
#original file addr: 0x694d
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
#original file addr: 0x6972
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
#original file addr: 0x699c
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
#original file addr: 0x69c6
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
#original file addr: 0x69dc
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
#original file addr: 0x69fc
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
#original file addr: 0x6a21
    set_current_function("avoice_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_play

    Command("Cmd_activevoice_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6a38
    set_current_function("DOF_ON")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 66,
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
#original file addr: 0x6ae6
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
#original file addr: 0x6b1c
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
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
#original file addr: 0x6b65
    set_current_function("CHR_SHOW")
    add_struct(
	id = 44,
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
#original file addr: 0x6ba4
    set_current_function("CHR_ERASE")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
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
#original file addr: 0x6be3
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6c25
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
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
#original file addr: 0x6d10
    set_current_function("IS_PARTY_IN_1P")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions IS_PARTY_IN_1P

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(9024))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JumpWhenFalse("Loc_2", equal(LoadVar("PARAM_1"), INT(1)))
    AssignVar("VAR_3", INT(9011))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_2")

    JumpWhenFalse("Loc_4", equal(LoadVar("PARAM_1"), INT(2)))
    AssignVar("VAR_3", INT(9012))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("PARAM_1"), INT(3)))
    AssignVar("VAR_3", INT(9013))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("PARAM_1"), INT(6)))
    AssignVar("VAR_3", INT(9014))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("PARAM_1"), INT(4)))
    AssignVar("VAR_3", INT(9015))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("PARAM_1"), INT(10)))
    AssignVar("VAR_3", INT(9016))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_1"), INT(5)))
    AssignVar("VAR_3", INT(9017))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("PARAM_1"), INT(19)))
    AssignVar("VAR_3", INT(9023))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_3')

    Label("Loc_10")

    AssignVar("VAR_3", 'パーティ離脱判定が設定されていないキャラです')
    POP2(1)
    AssignVar("VAR_3", INT(0))
    SAVERESULT(0)
    Return()

    Label("Loc_3")

    CallFunction("flag", [LoadVar("VAR_2")])
    JumpWhenFalse("Loc_11", isfalse(LoadResult(0)))
    JumpWhenFalse("Loc_12", equal(LoadVar2("PARAM_0"), INT(65535)))
    AssignVar("VAR_3", LoadVar("PARAM_1"))
    WriteAtIndex("VAR_3", index="PARAM_0")

    Label("Loc_12")

    AssignVar("VAR_3", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_11")

    AssignVar("VAR_3", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6e89
    set_current_function("Init")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = ['t_mon_m7200', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_m7200'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6ea7
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1), UNDEF(0x0), INT(2858), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(2858), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(1), INT(2858), INT(0)])
    CallFunction("set_flag", [INT(2858)])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_13", LoadResult(0))

    Label("Loc_13")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6f35
    set_current_function("LPST_setting")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_14", LoadResult(0))

    Label("Loc_14")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6f5a
    set_current_function("OBJECT_setting")
    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_15", LoadResult(0))

    Label("Loc_15")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6f7f
    set_current_function("AV_02C_0010")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = ['AV_02C_0010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(389), UNDEF(0x0)],
    )

#Instructions AV_02C_0010

    CallFunction("map_event_box_set_enable", ['AV_02C_0010', INT(0)])
    CallFunction("avoice_play", [INT(389), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6fbe
    set_current_function("EV_02C_13_02")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(528), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(150.08795166015625), UNDEF(0x0), FLOAT(-4.125999450683594), UNDEF(0x0), FLOAT(-28.173995971679688), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.494998931884766), UNDEF(0x0), FLOAT(-44.339996337890625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.058998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), 'mon0020_c01', UNDEF(0x0), 'mon0020_c01_20_e', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEFactor', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), 'npc_setting.monster_free_move', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(166.3399658203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.795989990234375), UNDEF(0x0), FLOAT(326.7509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(166.83197021484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.322998046875), UNDEF(0x0), FLOAT(326.375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(167.3719482421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-46.2239990234375), UNDEF(0x0), FLOAT(326.6929931640625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(169.32598876953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-48.19599914550781), UNDEF(0x0), FLOAT(327.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(168.64398193359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.9429931640625), UNDEF(0x0), FLOAT(327.89794921875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(167.46795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-49.92399597167969), UNDEF(0x0), FLOAT(326.4219970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(166.64898681640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-48.50599670410156), UNDEF(0x0), FLOAT(327.5869140625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(169.33294677734375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-49.63600158691406), UNDEF(0x0), FLOAT(326.0189208984375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(167.74298095703125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-48.623992919921875), UNDEF(0x0), FLOAT(326.9239501953125), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(168.67596435546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.02899169921875), UNDEF(0x0), FLOAT(326.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(168.67596435546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.02899169921875), UNDEF(0x0), FLOAT(326.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(168.67596435546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-47.02899169921875), UNDEF(0x0), FLOAT(326.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0), FLOAT(55.75799560546875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0269994735717773), UNDEF(0x0), FLOAT(239.8509521484375), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The group proceeded into the shortcut, making their', UNDEF(0x0), INT(10), UNDEF(0x0), 'way to the Blacklight District, a secret underground', UNDEF(0x0), INT(10), UNDEF(0x0), 'area of the city.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(163.98699951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.964996337890625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(163.7979736328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.67498779296875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(164.52099609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.78999328613281), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(163.61700439453125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.485992431640625), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(166.0379638671875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.93199157714844), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(163.739990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-44.279998779296875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(165.59197998046875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.40399169921875), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(164.57196044921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.5159912109375), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(165.48797607421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.00099182128906), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(166.333984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.10099792480469), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(165.48797607421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.00099182128906), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(166.44500732421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.40899658203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(165.48797607421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.00099182128906), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(166.44500732421875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.40899658203125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(67108864), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x1)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(153.13800048828125), UNDEF(0x0), FLOAT(0.6009998321533203), UNDEF(0x0), FLOAT(-25.608993530273438), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.465000152587891), UNDEF(0x0), FLOAT(-35.615997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.28399658203125), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(47200), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(4017), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(154.78594970703125), UNDEF(0x0), FLOAT(1.559999942779541), UNDEF(0x0), FLOAT(-26.461997985839844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.636999130249023), UNDEF(0x0), FLOAT(-58.00799560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.969999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(155.6109619140625), UNDEF(0x0), FLOAT(1.559999942779541), UNDEF(0x0), FLOAT(-25.4219970703125), UNDEF(0x0), INT(20), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(163.88995361328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.9639892578125), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(163.43695068359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.89299011230469), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(164.83099365234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.654998779296875), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(164.91595458984375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.57398986816406), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(165.94097900390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.54798889160156), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(165.81597900390625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.542999267578125), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), FLOAT(163.927001953125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-44.27299499511719), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(162.9229736328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.89898681640625), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(165.51898193359375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.67698669433594), UNDEF(0x0), FLOAT(311.9339599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(164.39599609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-43.39799499511719), UNDEF(0x0), FLOAT(326.9249267578125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>What are monsters doing here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Back when Pandemonium happened, there were a', UNDEF(0x0), INT(10), UNDEF(0x0), 'buncha devils swarming all over.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(163.6739501953125), UNDEF(0x0), FLOAT(1.3319997787475586), UNDEF(0x0), FLOAT(-42.787994384765625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.4079999923706055), UNDEF(0x0), FLOAT(134.449951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.179999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(16.884994506835938), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>But Isabelle, you said you passed through here this', UNDEF(0x0), INT(10), UNDEF(0x0), 'morning, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiF', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E[3#80w2[autoE2]]#M_2#B_0>', UNDEF(0x0), 'Right. None of those things were here earlier. They', UNDEF(0x0), INT(10), UNDEF(0x0), 'must have something to do with the attack.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(5), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5850), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSian', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5850), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'It almost reminds me of the Geofront down here...', UNDEF(0x0), INT(10), UNDEF(0x0), 'That monster over there looks especially strange,', UNDEF(0x0), INT(10), UNDEF(0x0), 'though.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.43199157714844), UNDEF(0x0), FLOAT(1.744999885559082), UNDEF(0x0), FLOAT(2.3319997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(12.391998291015625), UNDEF(0x0), FLOAT(96.29898071289062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.3639984130859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(55.43598937988281), UNDEF(0x0), FLOAT(1.744999885559082), UNDEF(0x0), FLOAT(2.8309993743896484), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40501), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvAttack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(41277), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(41560), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "<K>Ugh, it's those pieces of shit again!", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), '<K>Wait, those things are here?!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>So they've appeared again!", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "<KR>Zin, that's the monster from the report.", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(163.08697509765625), UNDEF(0x0), FLOAT(1.4270000457763672), UNDEF(0x0), FLOAT(-43.77099609375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-7.19999885559082), UNDEF(0x0), FLOAT(128.00994873046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2259998321533203), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(163.88995361328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.9639892578125), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(163.47198486328125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.87300109863281), UNDEF(0x0), FLOAT(16.884994506835938), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(164.83697509765625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.6409912109375), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(166.3800048828125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(-42.4739990234375), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(165.84100341796875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.707000732421875), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(163.3389892578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.972991943359375), UNDEF(0x0), FLOAT(310.3909912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(164.89300537109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.58599853515625), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(164.89300537109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.58599853515625), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(164.89300537109375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-42.58599853515625), UNDEF(0x0), FLOAT(326.75), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(40501), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'The thing that Alvis ran into that appeared in the', UNDEF(0x0), INT(10), UNDEF(0x0), 'culvert and junction areas?', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(8), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "Really is a weird-looking thing, isn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(163.67999267578125), UNDEF(0x0), FLOAT(1.5349998474121094), UNDEF(0x0), FLOAT(-41.615997314453125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.95699691772461), UNDEF(0x0), FLOAT(104.94497680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0029997825622559), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5850), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9013), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9016), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "They're a pain to deal with, but there's no time for", UNDEF(0x0), INT(10), UNDEF(0x0), "other options. We'll just have to push through!", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), 'Right!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "I'm picking up signals from a large number of entities", UNDEF(0x0), INT(10), UNDEF(0x0), 'ahead. Be on your guard, everyone!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(163.00994873046875), UNDEF(0x0), FLOAT(1.2649998664855957), UNDEF(0x0), FLOAT(-42.45298767089844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.121999740600586), UNDEF(0x0), FLOAT(129.8599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), 'Please be sure to keep to the back, both of you!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5850), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(35), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5850), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGunArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5850), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(245), UNDEF(0x0), 'sound.EvTimingSE_01', UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(41052), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5850), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), 'All right... But please allow me to provide at least a', UNDEF(0x0), INT(10), UNDEF(0x0), 'bit of supporting fire.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11133), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11133), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11133), UNDEF(0x0), '<#E_2#M_4#B_0>', UNDEF(0x0), "And if anyone needs it, I'll be ready with some quick", UNDEF(0x0), INT(10), UNDEF(0x0), 'first aid!', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_13_02

    CallFunction("EVENT_BEGIN", [INT(528)])
    CallFunction("camera_lookat", [FLOAT(150.08795166015625), FLOAT(-4.125999450683594), FLOAT(-28.173995971679688), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.494998931884766), FLOAT(-44.339996337890625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(27.058998107910156), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(65535))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(3), LoadInt(-16)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(10), LoadInt(-20)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("IS_PARTY_IN_1P", [INT(5), LoadInt(-24)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(8), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(5850), '', '', INT(0)])
    CallFunction("chr_create", [INT(11133), '', '', INT(0)])
    JumpWhenFalse("Loc_16", LoadVar("VAR_1"))
    CallFunction("chr_create", [INT(3), '', '', INT(0)])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", LoadVar("VAR_2"))
    CallFunction("chr_create", [INT(10), '', '', INT(0)])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", LoadVar("VAR_3"))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_18")

    CallFunction("chr_create", [INT(40501), 'mon0020_c01', 'mon0020_c01_20_e', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(8), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5850), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11133), INT(0), INT(0)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_19", isfalse(LoadResult(0)))
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_19")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_20", isfalse(LoadResult(0)))
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_20")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_21", isfalse(LoadResult(0)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_21")

    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(8), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])
    CallFunction("event_entry_chr", [INT(40501), INT(0), INT(0)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEFactor', INT(0), INT(0), INT(1)])
    CallFunction("event_entry_chr", [add(INT(60000), INT(12)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(12)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(13)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(13)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(0)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(0)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(1)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(1)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(2)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(2)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(3)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(3)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("event_entry_chr", [add(INT(60000), INT(4)), INT(0), INT(0)])
    Command("Cmd_system_03", [add(INT(60000), INT(4)), INT(0), 'npc_setting.monster_free_move'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(8), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(5850), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(11133), '#E_2#M_2#B_0'])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_22", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])

    Label("Loc_22")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_23", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])

    Label("Loc_23")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_24", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])

    Label("Loc_24")

    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(1), INT(16)])
    CallFunction("chr_set_flag", [INT(2), INT(16)])
    CallFunction("chr_set_flag", [INT(4), INT(16)])
    CallFunction("chr_set_flag", [INT(6), INT(16)])
    CallFunction("chr_set_flag", [INT(11), INT(16)])
    CallFunction("chr_set_flag", [INT(8), INT(16)])
    CallFunction("chr_set_flag", [INT(5850), INT(16)])
    CallFunction("chr_set_flag", [INT(11133), INT(16)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_25", isfalse(LoadResult(0)))
    CallFunction("chr_set_flag", [INT(3), INT(16)])

    Label("Loc_25")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_26", isfalse(LoadResult(0)))
    CallFunction("chr_set_flag", [INT(10), INT(16)])

    Label("Loc_26")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_27", isfalse(LoadResult(0)))
    CallFunction("chr_set_flag", [INT(5), INT(16)])

    Label("Loc_27")

    CallFunction("chr_set_pos", [INT(0), FLOAT(166.3399658203125), FLOAT(0.0), FLOAT(-45.795989990234375), FLOAT(326.7509765625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(166.83197021484375), FLOAT(0.0), FLOAT(-47.322998046875), FLOAT(326.375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(167.3719482421875), FLOAT(0.0), FLOAT(-46.2239990234375), FLOAT(326.6929931640625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(169.32598876953125), FLOAT(0.0), FLOAT(-48.19599914550781), FLOAT(327.0499267578125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(168.64398193359375), FLOAT(0.0), FLOAT(-45.9429931640625), FLOAT(327.89794921875)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(167.46795654296875), FLOAT(-0.0), FLOAT(-49.92399597167969), FLOAT(326.4219970703125)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(166.64898681640625), FLOAT(-0.0), FLOAT(-48.50599670410156), FLOAT(327.5869140625)])
    CallFunction("chr_set_pos", [INT(5850), FLOAT(169.33294677734375), FLOAT(0.0), FLOAT(-49.63600158691406), FLOAT(326.0189208984375)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(167.74298095703125), FLOAT(0.0), FLOAT(-48.623992919921875), FLOAT(326.9239501953125)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_28", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(3), FLOAT(168.67596435546875), FLOAT(0.0), FLOAT(-47.02899169921875), FLOAT(326.3919677734375)])

    Label("Loc_28")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_29", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(10), FLOAT(168.67596435546875), FLOAT(0.0), FLOAT(-47.02899169921875), FLOAT(326.3919677734375)])

    Label("Loc_29")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_30", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(5), FLOAT(168.67596435546875), FLOAT(0.0), FLOAT(-47.02899169921875), FLOAT(326.3919677734375)])

    Label("Loc_30")

    CallFunction("chr_set_pos", [INT(40501), FLOAT(55.75799560546875), FLOAT(0.0), FLOAT(3.0269994735717773), FLOAT(239.8509521484375)])
    CallFunction("CHR_ERASE", [INT(40501)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65535), '<C1>O grupo seguiu pelo atalho, indo em direção', INT(10), 'ao Distrito Blacklight, uma área subterrânea', INT(10), 'secreta da cidade.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(0), FLOAT(163.98699951171875), FLOAT(0.0), FLOAT(-41.964996337890625), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(1), FLOAT(163.7979736328125), FLOAT(0.0), FLOAT(-42.67498779296875), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(2), FLOAT(164.52099609375), FLOAT(0.0), FLOAT(-41.78999328613281), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(11), FLOAT(163.61700439453125), FLOAT(0.0), FLOAT(-43.485992431640625), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(4), FLOAT(166.0379638671875), FLOAT(0.0), FLOAT(-42.93199157714844), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(8), FLOAT(163.739990234375), FLOAT(0.0), FLOAT(-44.279998779296875), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(5850), FLOAT(165.59197998046875), FLOAT(0.0), FLOAT(-43.40399169921875), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(11133), FLOAT(164.57196044921875), FLOAT(0.0), FLOAT(-43.5159912109375), FLOAT(4.0), INT(3), INT(67108864)])
    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_46"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(0), LoadResult(0)])

    Label("Loc_46")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_47"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(1), LoadResult(0)])

    Label("Loc_47")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_48"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(2), LoadResult(0)])

    Label("Loc_48")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_49"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(11), LoadResult(0)])

    Label("Loc_49")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_50"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(4), LoadResult(0)])

    Label("Loc_50")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_51"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(8), LoadResult(0)])

    Label("Loc_51")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_52"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(5850), LoadResult(0)])

    Label("Loc_52")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_53"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(11133), LoadResult(0)])

    Label("Loc_53")

    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_31", isfalse(LoadResult(0)))
    CallFunction("chr_move_to", [INT(3), FLOAT(165.48797607421875), FLOAT(0.0), FLOAT(-42.00099182128906), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(166.333984375), FLOAT(0.0), FLOAT(-42.10099792480469), FLOAT(4.0), INT(3), INT(67108864)])
    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_54"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(3), LoadResult(0)])

    Label("Loc_54")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_31"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(6), LoadResult(0)])

    Label("Loc_31")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_32", isfalse(LoadResult(0)))
    CallFunction("chr_move_to", [INT(10), FLOAT(165.48797607421875), FLOAT(0.0), FLOAT(-42.00099182128906), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(166.44500732421875), FLOAT(0.0), FLOAT(-42.40899658203125), FLOAT(4.0), INT(3), INT(67108864)])
    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_55"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(10), LoadResult(0)])

    Label("Loc_55")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_32"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(6), LoadResult(0)])

    Label("Loc_32")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_33", isfalse(LoadResult(0)))
    CallFunction("chr_move_to", [INT(5), FLOAT(165.48797607421875), FLOAT(0.0), FLOAT(-42.00099182128906), FLOAT(4.0), INT(3), INT(67108864)])
    CallFunction("chr_move_to", [INT(6), FLOAT(166.44500732421875), FLOAT(0.0), FLOAT(-42.40899658203125), FLOAT(4.0), INT(3), INT(67108864)])
    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_56"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(5), LoadResult(0)])

    Label("Loc_56")

    AssignVar("VAR_4", CallerID())
    AssignVar("VAR_5", ReturnAddress("Loc_33"))
    AssignVar("VAR_6", INT(0))
    CallFunction("rand", [FLOAT(0.0), FLOAT(1.0)])
    CallFunctionWithoutReturnAddr("chr_set_animeclip_frame_ratio", [TopVar("VAR_7"), INT(6), LoadResult(0)])

    Label("Loc_33")

    CallFunction("camera_lookat", [FLOAT(153.13800048828125), FLOAT(0.6009998321533203), FLOAT(-25.608993530273438), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.465000152587891), FLOAT(-35.615997314453125), FLOAT(-0.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(26.28399658203125), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(200), INT(0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(47200)])
    CallFunction("SOUND_PLAY_BGM", [INT(4017), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(154.78594970703125), FLOAT(1.559999942779541), FLOAT(-26.461997985839844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.636999130249023), FLOAT(-58.00799560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.969999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(155.6109619140625), FLOAT(1.559999942779541), FLOAT(-25.4219970703125), INT(20), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(100), INT(50)])
    CallFunction("chr_stop_move", [INT(0), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(1), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(2), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(11), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(4), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(8), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(5850), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(11133), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(3), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(6), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(163.88995361328125), FLOAT(0.0), FLOAT(-41.9639892578125), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(163.43695068359375), FLOAT(0.0), FLOAT(-42.89299011230469), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(164.83099365234375), FLOAT(0.0), FLOAT(-41.654998779296875), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(164.91595458984375), FLOAT(0.0), FLOAT(-42.57398986816406), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(165.94097900390625), FLOAT(0.0), FLOAT(-42.54798889160156), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(165.81597900390625), FLOAT(0.0), FLOAT(-41.542999267578125), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(8), FLOAT(163.927001953125), FLOAT(0.0), FLOAT(-44.27299499511719), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(162.9229736328125), FLOAT(0.0), FLOAT(-43.89898681640625), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(5850), FLOAT(165.51898193359375), FLOAT(0.0), FLOAT(-43.67698669433594), FLOAT(311.9339599609375)])
    CallFunction("chr_set_pos", [INT(11133), FLOAT(164.39599609375), FLOAT(0.0), FLOAT(-43.39799499511719), FLOAT(326.9249267578125)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvUdegumiLoop', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', '<K>O que monstros estão fazendo aqui?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<KR>Na época em que o Pandemonium aconteceu, tinha um', INT(10), 'monte de demônios infestando tudo.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(163.6739501953125), FLOAT(1.3319997787475586), FLOAT(-42.787994384765625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.4079999923706055), FLOAT(134.449951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.179999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [INT(20), INT(1)])
    CallFunction("chr_look_chr", [INT(1), INT(11133), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(11133), INT(1), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(5850), INT(0), INT(-5), FLOAT(0.0)])
    CallFunction("chr_turn_to", [INT(1), FLOAT(16.884994506835938), FLOAT(120.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<K>Mas Isabelle, você disse que passou por aqui hoje', INT(10), 'de manhã, né?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvUdegumiF', INT(-1), FLOAT(1.0)])
    CallFunction("CHR_HEAD_YES", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(11133), '<#E[3#80w2[autoE2]]#M_2#B_0>', 'Certo. Nenhuma dessas coisas estava aqui antes. Elas', INT(10), 'devem ter algo a ver com o ataque.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(5850), INT(5), INT(15), FLOAT(0.6999998092651367)])
    Command("SetAnimation", [INT(5850), INT(2), 'AniEvSian', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5850), '<#E_2#M_2#B_0>', 'Aqui embaixo quase me lembra o Geofront...', INT(10), 'Aquele monstro ali parece especialmente estranho,', INT(10), 'no entanto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(55.43199157714844), FLOAT(1.744999885559082), FLOAT(2.3319997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(12.391998291015625), FLOAT(96.29898071289062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.3639984130859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(55.43598937988281), FLOAT(1.744999885559082), FLOAT(2.8309993743896484), INT(6), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(0.5)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(4.0), FLOAT(0.0), INT(3)])
    CallFunction("CHR_SHOW", [INT(40501)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(40501), INT(2), 'AniEvAttack2', INT(-1), FLOAT(1.0)])
    CallFunction("sound_play_se", [INT(41277), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41560), FLOAT(-14.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_stop_se", [INT(41560), FLOAT(0.5)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_34", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(3), '<#E_6#M_2#B_0>', '<K>Aff, são aquelas merdas de novo!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_35')

    Label("Loc_34")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_36", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', '<K>Espera, aquelas coisas estão aqui?!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_35')

    Label("Loc_36")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_35", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<K>Então eles apareceram de novo!'])
    CallFunction("wait_prompt", [])

    Label("Loc_35")

    Command("Cmd_text_06", [INT(11), '<#E_6#M_2#B_0>', '<KR>Zin, esse é o monstro do relatório.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(163.08697509765625), FLOAT(1.4270000457763672), FLOAT(-43.77099609375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-7.19999885559082), FLOAT(128.00994873046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2259998321533203), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(20.0), FLOAT(1.0)])
    CallFunction("screen_dof_set_blur_level", [FLOAT(3.0), FLOAT(0.0), INT(3)])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_37", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])

    Label("Loc_37")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_38", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])

    Label("Loc_38")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_39", isfalse(LoadResult(0)))
    CallFunction("chr_face", [INT(5), '#E_0#M_2#B_0'])

    Label("Loc_39")

    CallFunction("chr_look_reset", [INT(1), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(163.88995361328125), FLOAT(0.0), FLOAT(-41.9639892578125), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(163.47198486328125), FLOAT(0.0), FLOAT(-42.87300109863281), FLOAT(16.884994506835938)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(164.83697509765625), FLOAT(0.0), FLOAT(-41.6409912109375), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(166.3800048828125), FLOAT(-0.0), FLOAT(-42.4739990234375), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(165.84100341796875), FLOAT(0.0), FLOAT(-41.707000732421875), FLOAT(326.75)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(163.3389892578125), FLOAT(0.0), FLOAT(-42.972991943359375), FLOAT(310.3909912109375)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_40", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(3), FLOAT(164.89300537109375), FLOAT(0.0), FLOAT(-42.58599853515625), FLOAT(326.75)])

    Label("Loc_40")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_41", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(10), FLOAT(164.89300537109375), FLOAT(0.0), FLOAT(-42.58599853515625), FLOAT(326.75)])

    Label("Loc_41")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_42", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(5), FLOAT(164.89300537109375), FLOAT(0.0), FLOAT(-42.58599853515625), FLOAT(326.75)])

    Label("Loc_42")

    CallFunction("chr_look_reset", [INT(5850), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(11133), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(5850), INT(1), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(11133), INT(1), FLOAT(0.0)])
    CallFunction("CHR_ERASE", [INT(40501)])
    Command("SetAnimation", [INT(11), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("SetAnimation", [INT(8), INT(2), 'AniEvUdegumiEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8), '<#E_2#M_2#B_0>', 'A coisa que o Alvis encontrou e que apareceu nas', INT(10), 'áreas do escoadouro e da junção?'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(8), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(8), '<#E_6#M_2#B_0>', 'É mesmo um bicho esquisito, não é?'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(163.67999267578125), FLOAT(1.5349998474121094), FLOAT(-41.615997314453125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.95699691772461), FLOAT(104.94497680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0029997825622559), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(5850), INT(2), 'AniEvSianEnd', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(2), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(4), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(6), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(1), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("flag", [INT(9013)])
    JumpWhenFalse("Loc_43", isfalse(LoadResult(0)))
    Command("SetAnimation", [INT(3), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])

    Label("Loc_43")

    CallFunction("flag", [INT(9016)])
    JumpWhenFalse("Loc_44", isfalse(LoadResult(0)))
    Command("SetAnimation", [INT(10), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])

    Label("Loc_44")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_45", isfalse(LoadResult(0)))
    Command("SetAnimation", [INT(5), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0)])

    Label("Loc_45")

    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_6#M_2#B_0>', 'Eles são um saco de lidar, mas não temos tempo para', INT(10), 'outras opções. Vamos ter que forçar a passagem!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_6#M_6#B_0>', 'Certo!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_6#M_2#B_0>', 'Estou captando sinais de um grande número de entidades', INT(10), 'à frente. Fiquem atentos, pessoal!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(163.00994873046875), FLOAT(1.2649998664855957), FLOAT(-42.45298767089844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.121999740600586), FLOAT(129.8599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(1), INT(-5), INT(10), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B[3]>', 'Por favor, certifiquem-se de ficar atrás, vocês dois!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(5850), INT(-5), INT(35), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(5850), INT(2), 'AniEvGunArmed', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(5850), INT(2), 'AniAttachEqu0211', INT(-1), FLOAT(1.0)])
    Command("Cmd_system_03", [INT(65535), INT(245), 'sound.EvTimingSE_01', FLOAT(1.0), INT(41052), FLOAT(-5.0), INT(0), FLOAT(0.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(5850), '<#E_6#M_2#B_0>', 'Tudo bem... Mas, por favor, me permita fornecer pelo menos um', INT(10), 'pouco de fogo de cobertura.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11133), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_reset", [INT(11133), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(11133), INT(2), 'AniEvUdegumiFEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11133), '<#E_2#M_4#B_0>', 'E se alguém precisar, estarei pronta com', INT(10), 'primeiros socorros rápidos!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0x9c78
    set_current_function("EV_02C_13_02_END")
    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(163.98699951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-41.964996337890625), UNDEF(0x0), FLOAT(325.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.599998474121094), UNDEF(0x0), FLOAT(-35.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_02C_13_02_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(163.98699951171875), FLOAT(0.0), FLOAT(-41.964996337890625), FLOAT(325.0)])
    CallFunction("camera_rotate", [FLOAT(7.599998474121094), FLOAT(-35.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9cf0
    set_current_function("SB_01_08_02")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(2530), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_1504', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0785', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0786', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0787a', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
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
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(31.41399383544922), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(11.417999267578125), UNDEF(0x0), FLOAT(56.85699462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(31.46099853515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.777000427246094), UNDEF(0x0), FLOAT(45.27198791503906), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(30.165000915527344), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(11.653999328613281), UNDEF(0x0), FLOAT(77.3599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(30.761993408203125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(11.993999481201172), UNDEF(0x0), FLOAT(92.96099853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(29.727996826171875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(12.430999755859375), UNDEF(0x0), FLOAT(93.18399047851562), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(30.969993591308594), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.247997283935547), UNDEF(0x0), FLOAT(37.654998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(30.406997680664062), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.741996765136719), UNDEF(0x0), FLOAT(59.0369873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(32.66499328613281), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(12.350997924804688), UNDEF(0x0), FLOAT(244.63800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(34.769989013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(29.959999084472656), UNDEF(0x0), FLOAT(167.77496337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(32.44898986816406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(29.875), UNDEF(0x0), FLOAT(40.04998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(23.464996337890625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(13.239997863769531), UNDEF(0x0), FLOAT(316.1219482421875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitUnko', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobIdleOowarai', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(34.769989013671875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(14.83599853515625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.51399230957031), UNDEF(0x0), FLOAT(3.4029998779296875), UNDEF(0x0), FLOAT(17.17499542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-13.400997161865234), UNDEF(0x0), FLOAT(15.635997772216797), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.208999633789062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.07499694824219), UNDEF(0x0), FLOAT(3.1999998092651367), UNDEF(0x0), FLOAT(16.9949951171875), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.018997192382812), UNDEF(0x0), FLOAT(19.865997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.163997650146484), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(41.09999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(47200), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(308), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.667999267578125), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0), FLOAT(11.474998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-4.590000152587891), UNDEF(0x0), FLOAT(-93.63897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0029993057250977), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.679000854492188), UNDEF(0x0), FLOAT(2.1999998092651367), UNDEF(0x0), FLOAT(11.74899673461914), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(31.38299560546875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(9.580997467041016), UNDEF(0x0), FLOAT(270.5579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(28.009994506835938), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(9.613998413085938), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(25.84099578857422), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(10.98299789428711), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(20.823997497558594), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(11.031997680664062), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(-0.8880000114440918), UNDEF(0x0), FLOAT(11.0), UNDEF(0x0), FLOAT(11.256999969482422), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosi', UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M[0011010001101010]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(11.529998779296875), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(21.15399932861328), UNDEF(0x0), FLOAT(196.9029541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(23.93000030517578), UNDEF(0x0), FLOAT(2.0920000076293945), UNDEF(0x0), FLOAT(11.049999237060547), UNDEF(0x0), FLOAT(264.251953125), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(23.886993408203125), UNDEF(0x0), FLOAT(2.0839996337890625), UNDEF(0x0), FLOAT(10.292999267578125), UNDEF(0x0), FLOAT(255.01995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(25.63299560546875), UNDEF(0x0), FLOAT(1.1510000228881836), UNDEF(0x0), FLOAT(11.458000183105469), UNDEF(0x0), FLOAT(289.5579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(24.43799591064453), UNDEF(0x0), FLOAT(1.809000015258789), UNDEF(0x0), FLOAT(11.820999145507812), UNDEF(0x0), FLOAT(289.5579833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(26.06499481201172), UNDEF(0x0), FLOAT(0.9389998912811279), UNDEF(0x0), FLOAT(10.45699691772461), UNDEF(0x0), FLOAT(264.10498046875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(25.535995483398438), UNDEF(0x0), FLOAT(1.2430000305175781), UNDEF(0x0), FLOAT(10.007999420166016), UNDEF(0x0), FLOAT(234.251953125), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(24.881996154785156), UNDEF(0x0), FLOAT(1.5469999313354492), UNDEF(0x0), FLOAT(10.805999755859375), UNDEF(0x0), FLOAT(255.63397216796875), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(33.42799377441406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(13.005996704101562), UNDEF(0x0), FLOAT(13.740997314453125), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Having exited the Blacklight District, Van and crew', UNDEF(0x0), INT(10), UNDEF(0x0), 'parted ways with Elaine, who returned to the guild', UNDEF(0x0), INT(10), UNDEF(0x0), 'to report on all that transpired.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The group then rode the subway to the Chardin', UNDEF(0x0), INT(10), UNDEF(0x0), "District, northwest of the capital's center.", UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(33.42799377441406), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(22.294998168945312), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(10.705997467041016), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(11.049999237060547), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(10.661998748779297), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(10.292999267578125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(12.407997131347656), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(11.458000183105469), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(11.212997436523438), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(11.820999145507812), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(12.84000015258789), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(10.45699691772461), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(12.310997009277344), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(10.007999420166016), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(11.656997680664062), UNDEF(0x0), FLOAT(6.750999450683594), UNDEF(0x0), FLOAT(10.805999755859375), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.572998046875), UNDEF(0x0), FLOAT(2.246999740600586), UNDEF(0x0), FLOAT(12.212997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.18199920654297), UNDEF(0x0), FLOAT(-100.75), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.056999206542969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.483001708984375), UNDEF(0x0), FLOAT(4.081998825073242), UNDEF(0x0), FLOAT(12.129997253417969), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7400000095367432), UNDEF(0x0), FLOAT(-90.5059814453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0999999046325684), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_01_08_02

    CallFunction("EVENT_BEGIN", [INT(2530)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_1504'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0785', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0786', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0787a', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(31.41399383544922), FLOAT(1.0), FLOAT(11.417999267578125), FLOAT(56.85699462890625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(31.46099853515625), FLOAT(1.0), FLOAT(10.777000427246094), FLOAT(45.27198791503906)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(30.165000915527344), FLOAT(1.0), FLOAT(11.653999328613281), FLOAT(77.3599853515625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(30.761993408203125), FLOAT(1.0), FLOAT(11.993999481201172), FLOAT(92.96099853515625)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(29.727996826171875), FLOAT(1.0), FLOAT(12.430999755859375), FLOAT(93.18399047851562)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(30.969993591308594), FLOAT(1.0), FLOAT(10.247997283935547), FLOAT(37.654998779296875)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(30.406997680664062), FLOAT(1.0), FLOAT(10.741996765136719), FLOAT(59.0369873046875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(32.66499328613281), FLOAT(1.0), FLOAT(12.350997924804688), FLOAT(244.63800048828125)])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvWait2Loop', FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvWait2Loop', FLOAT(0.0)])
    Command("SetAnimation", [INT(5), INT(2), 'AniEvUdegumiLoop', FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(34.769989013671875), FLOAT(1.0), FLOAT(29.959999084472656), FLOAT(167.77496337890625)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(32.44898986816406), FLOAT(1.0), FLOAT(29.875), FLOAT(40.04998779296875)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(23.464996337890625), FLOAT(1.0), FLOAT(13.239997863769531), FLOAT(316.1219482421875)])
    Command("SetAnimation", [INT(40302), INT(2), 'AniMobSitUnko', FLOAT(0.0)])
    Command("SetAnimation", [INT(40303), INT(2), 'AniMobIdleOowarai', FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_move_to", [INT(40301), FLOAT(34.769989013671875), FLOAT(1.0), FLOAT(14.83599853515625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(34.51399230957031), FLOAT(3.4029998779296875), FLOAT(17.17499542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-13.400997161865234), FLOAT(15.635997772216797), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.208999633789062), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(41.09999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(35.07499694824219), FLOAT(3.1999998092651367), FLOAT(16.9949951171875), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.018997192382812), FLOAT(19.865997314453125), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.163997650146484), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(41.09999084472656), INT(3), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(47200)])
    CallFunction("SOUND_PLAY_BGM", [INT(308), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("chr_look_chr", [INT(0), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(2), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(3), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(4), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(5), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(10), INT(11), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_lookat", [FLOAT(31.667999267578125), FLOAT(2.1999998092651367), FLOAT(11.474998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-4.590000152587891), FLOAT(-93.63897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.0029993057250977), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(31.679000854492188), FLOAT(2.1999998092651367), FLOAT(11.74899673461914), INT(6), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(31.38299560546875), FLOAT(1.0), FLOAT(9.580997467041016), FLOAT(270.5579833984375)])
    CallFunction("chr_curve_reset", [INT(40301)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(28.009994506835938), FLOAT(1.0), FLOAT(9.613998413085938)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(25.84099578857422), FLOAT(1.0), FLOAT(10.98299789428711)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(20.823997497558594), FLOAT(1.0), FLOAT(11.031997680664062)])
    CallFunction("chr_curve_add", [INT(40301), FLOAT(-0.8880000114440918), FLOAT(11.0), FLOAT(11.256999969482422)])
    CallFunction("chr_curve_to", [INT(40301), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(40301), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvTekosi', INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_0#M[0011010001101010]#B_0'])
    CallFunction("wait", [INT(1)])
    CallFunction("CHR_LOOK_RESET", [INT(40301), FLOAT(0.5999999046325684)])
    CallFunction("wait", [INT(1)])
    CallFunction("CHR_HEAD_YES", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("chr_look_reset", [INT(0), INT(0)])
    CallFunction("chr_look_reset", [INT(2), INT(0)])
    CallFunction("chr_look_reset", [INT(3), INT(0)])
    CallFunction("chr_look_reset", [INT(4), INT(0)])
    CallFunction("chr_look_reset", [INT(5), INT(0)])
    CallFunction("chr_look_reset", [INT(6), INT(0)])
    CallFunction("chr_look_reset", [INT(10), INT(0)])
    CallFunction("chr_look_reset", [INT(11), INT(0)])
    CallFunction("chr_stop_move", [INT(40301), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(11.529998779296875), FLOAT(1.0), FLOAT(21.15399932861328), FLOAT(196.9029541015625)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(23.93000030517578), FLOAT(2.0920000076293945), FLOAT(11.049999237060547), FLOAT(264.251953125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(23.886993408203125), FLOAT(2.0839996337890625), FLOAT(10.292999267578125), FLOAT(255.01995849609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(25.63299560546875), FLOAT(1.1510000228881836), FLOAT(11.458000183105469), FLOAT(289.5579833984375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(24.43799591064453), FLOAT(1.809000015258789), FLOAT(11.820999145507812), FLOAT(289.5579833984375)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(26.06499481201172), FLOAT(0.9389998912811279), FLOAT(10.45699691772461), FLOAT(264.10498046875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(25.535995483398438), FLOAT(1.2430000305175781), FLOAT(10.007999420166016), FLOAT(234.251953125)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(24.881996154785156), FLOAT(1.5469999313354492), FLOAT(10.805999755859375), FLOAT(255.63397216796875)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(33.42799377441406), FLOAT(1.0), FLOAT(13.005996704101562), FLOAT(13.740997314453125)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(65535), '<C1>Tendo saído do Distrito Blacklight, Van e sua equipe', INT(10), 'se separaram de Elaine, que voltou à guilda', INT(10), 'para relatar tudo o que aconteceu.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>O grupo então pegou o metrô para o Distrito', INT(10), 'Chardin, a noroeste do centro da capital.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_move_to", [INT(11), FLOAT(33.42799377441406), FLOAT(1.0), FLOAT(22.294998168945312), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(0), FLOAT(10.705997467041016), FLOAT(6.750999450683594), FLOAT(11.049999237060547), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(2), FLOAT(10.661998748779297), FLOAT(6.750999450683594), FLOAT(10.292999267578125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(3), FLOAT(12.407997131347656), FLOAT(6.750999450683594), FLOAT(11.458000183105469), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(4), FLOAT(11.212997436523438), FLOAT(6.750999450683594), FLOAT(11.820999145507812), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(5), FLOAT(12.84000015258789), FLOAT(6.750999450683594), FLOAT(10.45699691772461), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(6), FLOAT(12.310997009277344), FLOAT(6.750999450683594), FLOAT(10.007999420166016), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(10), FLOAT(11.656997680664062), FLOAT(6.750999450683594), FLOAT(10.805999755859375), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("camera_lookat", [FLOAT(34.572998046875), FLOAT(2.246999740600586), FLOAT(12.212997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(20.18199920654297), FLOAT(-100.75), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.056999206542969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(33.483001708984375), FLOAT(4.081998825073242), FLOAT(12.129997253417969), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7400000095367432), FLOAT(-90.5059814453125), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    CallFunction("sound_set_voice_volume", [INT(20), FLOAT(0.0), INT(1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(4.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_set_voice_volume", [INT(24), FLOAT(-60.0), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("PTRT_SHOW", [INT(0), INT(0), FLOAT(1.0999999046325684), INT(5)])
    CallFunction("wait", [INT(3)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb247
    set_current_function("SB_01_08_02_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Elaine has left the party.', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SB_01_08_02_END

    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("sound_play_se", [INT(40313), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_08", [INT(65535), '<C1>Elaine deixou o grupo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb322
    set_current_function("ST_Go_Exit")
    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(9036), UNDEF(0x0), FLOAT(-41.0), UNDEF(0x0)],
    )

#Instructions ST_Go_Exit

    CallFunction("ST_PLAY", [INT(9036), FLOAT(-41.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()