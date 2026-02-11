from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d0500",
	varin= [],
	varout= [],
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
	name= "EVENT_BEGIN",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "MP_SPOT_099",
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
	name= "QSV101_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV101_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV101_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV101_04_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "QSV101_04_01_SELECT_00",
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
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to_chr",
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
	name= "party_is_reserve",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_alignment_select",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_set_alignment_select_item",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
#original file addr: 0x5c78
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
#original file addr: 0x5c8a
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
#original file addr: 0x5ca0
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
#original file addr: 0x5cb6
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
#original file addr: 0x5ce0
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
#original file addr: 0x5cfb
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
#original file addr: 0x5d1b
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
#original file addr: 0x5d4f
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
#original file addr: 0x5d65
    set_current_function("chr_turn_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_chr

    Command("Cmd_characters_0F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5d8f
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
#original file addr: 0x5da5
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
#original file addr: 0x5dd4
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
#original file addr: 0x5e03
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
#original file addr: 0x5e28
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
#original file addr: 0x5e4d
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
#original file addr: 0x5e68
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
#original file addr: 0x5e7e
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
#original file addr: 0x5ea3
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
#original file addr: 0x5ec8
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
#original file addr: 0x5ede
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
#original file addr: 0x5eeb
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
#original file addr: 0x5f24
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
#original file addr: 0x5f36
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
#original file addr: 0x5f51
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
#original file addr: 0x5f67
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
#original file addr: 0x5f74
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
#original file addr: 0x5f8a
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
#original file addr: 0x5fa0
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
#original file addr: 0x5fbb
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
#original file addr: 0x5fe0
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
#original file addr: 0x5ffb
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
#original file addr: 0x6016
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
#original file addr: 0x602d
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
#original file addr: 0x6048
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
#original file addr: 0x6068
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
#original file addr: 0x6087
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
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
#original file addr: 0x60e8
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
#original file addr: 0x6100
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
#original file addr: 0x6124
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
#original file addr: 0x6131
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
#original file addr: 0x6151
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
#original file addr: 0x616c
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
#original file addr: 0x6182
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
#original file addr: 0x619d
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
#original file addr: 0x61c2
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
#original file addr: 0x6202
    set_current_function("ui_open_alignment_select")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_alignment_select

    Command("Cmd_ui_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6219
    set_current_function("ui_set_alignment_select_item")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_set_alignment_select_item

    Command("Cmd_ui_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6234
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
#original file addr: 0x626a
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
#original file addr: 0x62a0
    set_current_function("Init")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = ['t_npc_d0500', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0500', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_npc_table", ['t_npc_d0500'])
    CallFunction("map_load_mons_table", ['t_mon_d0500'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x62d3
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_0", isfalse(LoadResult(0)))

    Label("Loc_0")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6326
    set_current_function("LPST_setting")
    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_1", LoadResult(0))

    Label("Loc_1")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x634b
    set_current_function("OBJECT_setting")
    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_2", LoadResult(0))

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x6370
    set_current_function("QSV101_04_00")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(7005), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(182.27496337890625), UNDEF(0x0), FLOAT(1.1039996147155762), UNDEF(0x0), FLOAT(-609.15185546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.694999694824219), UNDEF(0x0), FLOAT(-91.46499633789062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.674999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(179.7459716796875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.501953125), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(178.70599365234375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.380859375), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(179.1829833984375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-599.638916015625), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(180.55499267578125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.3408203125), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(178.1309814453125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-599.7978515625), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(181.03997802734375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-599.580810546875), UNDEF(0x0), FLOAT(181.6510009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(177.71697998046875), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(-599.77294921875), UNDEF(0x0), FLOAT(179.052978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), FLOAT(178.27899169921875), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-608.372802734375), UNDEF(0x0), FLOAT(209.33697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), FLOAT(183.17999267578125), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-606.801025390625), UNDEF(0x0), FLOAT(93.1409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), FLOAT(179.958984375), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-607.52783203125), UNDEF(0x0), FLOAT(183.26995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), FLOAT(180.1619873046875), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-611.348876953125), UNDEF(0x0), FLOAT(169.1309814453125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), FLOAT(178.37896728515625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-610.846923828125), UNDEF(0x0), FLOAT(183.38800048828125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), FLOAT(177.25799560546875), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-608.928955078125), UNDEF(0x0), FLOAT(227.58697509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), FLOAT(181.94097900390625), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-610.164794921875), UNDEF(0x0), FLOAT(158.35400390625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), FLOAT(183.2149658203125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-609.02880859375), UNDEF(0x0), FLOAT(129.9649658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(183.93896484375), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(-606.791015625), UNDEF(0x0), FLOAT(272.1259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(182.2469482421875), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(-610.926025390625), UNDEF(0x0), FLOAT(338.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(178.3070068359375), UNDEF(0x0), FLOAT(0.9689998626708984), UNDEF(0x0), FLOAT(-611.657958984375), UNDEF(0x0), FLOAT(7.411998748779297), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(176.50994873046875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-609.7998046875), UNDEF(0x0), FLOAT(44.214996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(178.32598876953125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-611.743896484375), UNDEF(0x0), FLOAT(7.458000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), FLOAT(183.99298095703125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-606.823974609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), FLOAT(183.907958984375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-609.576904296875), UNDEF(0x0), FLOAT(303.951904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), FLOAT(182.24298095703125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-611.011962890625), UNDEF(0x0), FLOAT(338.218994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), FLOAT(180.385986328125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-612.197998046875), UNDEF(0x0), FLOAT(346.409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), FLOAT(183.907958984375), UNDEF(0x0), FLOAT(0.9679999351501465), UNDEF(0x0), FLOAT(-609.576904296875), UNDEF(0x0), FLOAT(303.951904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), FLOAT(180.40899658203125), UNDEF(0x0), FLOAT(0.9709999561309814), UNDEF(0x0), FLOAT(-612.19482421875), UNDEF(0x0), FLOAT(347.25390625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), FLOAT(176.56097412109375), UNDEF(0x0), FLOAT(0.9700000286102295), UNDEF(0x0), FLOAT(-609.656005859375), UNDEF(0x0), FLOAT(47.537994384765625), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62997), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTekosiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>And so they carefully made their way along the old', UNDEF(0x0), INT(10), UNDEF(0x0), 'sewer system.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Eventually, they arrived in a wide chamber deep', UNDEF(0x0), INT(10), UNDEF(0x0), 'inside.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(182.2979736328125), UNDEF(0x0), FLOAT(1.1039996147155762), UNDEF(0x0), FLOAT(-609.8740234375), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.694999694824219), UNDEF(0x0), FLOAT(-91.46499633789062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.674999237060547), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), '#E_0#M[00110011001100110011000011001100]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(30500), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(539), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'So, it was you guys—the Dolor Family!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(180.052001953125), UNDEF(0x0), FLOAT(0.7289998531341553), UNDEF(0x0), FLOAT(-604.782958984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.8489990234375), UNDEF(0x0), FLOAT(169.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.855998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(179.844970703125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.75390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(178.80499267578125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.6328125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(179.281982421875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.891845703125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(180.65399169921875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.593994140625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(178.22998046875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.051025390625), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(181.13897705078125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.8330078125), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(177.71697998046875), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(-600.751953125), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62997), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneTalkEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneHoldEnd', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62991), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62992), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62993), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62995), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62996), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(62997), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_2#M_6#B_0>', UNDEF(0x0), '<K>Who are you?!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), "<KR>It's the damn spriggan! Why's he here?!", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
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
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHuan', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>This is the gang that Ronald was a part of, before he', UNDEF(0x0), INT(10), UNDEF(0x0), 'was arrested for the Aramis incident.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>So, you're the ones behind the gun peddling, huh?", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvYareyare', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[A]#M_0#B_0>', UNDEF(0x0), '<KR>Here I was, all psyched up for a big-shot mastermind', UNDEF(0x0), INT(10), UNDEF(0x0), "showdown, but you're just the same third-rate mafia", UNDEF(0x0), INT(10), UNDEF(0x0), "gutter trash we've fought a million times before.", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(180.35198974609375), UNDEF(0x0), FLOAT(0.9249999523162842), UNDEF(0x0), FLOAT(-609.458984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.41299819946289), UNDEF(0x0), FLOAT(160.25299072265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.937999725341797), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(179.83599853515625), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.789794921875), UNDEF(0x0), FLOAT(175.57598876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(178.88397216796875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.809814453125), UNDEF(0x0), FLOAT(175.57598876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(179.64398193359375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.85693359375), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(180.68896484375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.471923828125), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(178.22698974609375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.036865234375), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(181.70599365234375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.91796875), UNDEF(0x0), FLOAT(175.574951171875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKintyo2Teburi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62992), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), 'S-Say that again, I dare you!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTeburiRyote', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62993), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), "We've had enough trouble as is being on the police", UNDEF(0x0), INT(10), UNDEF(0x0), "and guild's radar, thanks to that damn spoiled brat.", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62994), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62994), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "There's no way we're gonna let you ruin this", UNDEF(0x0), INT(10), UNDEF(0x0), 'golden-egg-laying scheme we thought up on', UNDEF(0x0), INT(10), UNDEF(0x0), 'our own!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(178.39398193359375), UNDEF(0x0), FLOAT(0.9249999523162842), UNDEF(0x0), FLOAT(-609.25390625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.036998748779297), UNDEF(0x0), FLOAT(44.9639892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.381999969482422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(177.73394775390625), UNDEF(0x0), FLOAT(0.9249999523162842), UNDEF(0x0), FLOAT(-608.578857421875), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.036998748779297), UNDEF(0x0), FLOAT(44.9639892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.381999969482422), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62990), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62991), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62992), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62993), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62994), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62995), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62996), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(62997), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvArmed', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(179.45599365234375), UNDEF(0x0), FLOAT(1.2369999885559082), UNDEF(0x0), FLOAT(-601.56494140625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.856999397277832), UNDEF(0x0), FLOAT(19.875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2179994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'On your own?', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "Gathering people's personal info? Using fear to force", UNDEF(0x0), INT(10), UNDEF(0x0), 'them to commit crimes?', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_A#M_2#B_0>', UNDEF(0x0), "Buddy, that's right outta Almata's playbook.", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'You just missed one crucial lesson: in the end, they', UNDEF(0x0), INT(10), UNDEF(0x0), 'got wiped out.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'Now, as for the dirt you have on all the people you', UNDEF(0x0), INT(10), UNDEF(0x0), 'dragged into your criminal enterprise...', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "You're going to give it all to us!", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>And we want all the hardware you used for these', UNDEF(0x0), INT(10), UNDEF(0x0), 'jobs, too!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(180.3719482421875), UNDEF(0x0), FLOAT(0.7049999237060547), UNDEF(0x0), FLOAT(-605.5458984375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.819000244140625), UNDEF(0x0), FLOAT(163.14599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.987998962402344), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(180.8699951171875), UNDEF(0x0), FLOAT(0.7049999237060547), UNDEF(0x0), FLOAT(-605.3779296875), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.819000244140625), UNDEF(0x0), FLOAT(163.14599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.987998962402344), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(10), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(180.50994873046875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.1689453125), UNDEF(0x0), FLOAT(175.574951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(62990), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62990), UNDEF(0x0), '<#E_6#M_6#B_0>', UNDEF(0x0), '<KR>Go to hell!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(62991), UNDEF(0x0), '<#E_6#M_2#B_0>', UNDEF(0x0), "<K>You think we're gonna let you stop us?!", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(9014), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>Eight hostiles confirmed. We'll have to intercept", UNDEF(0x0), INT(10), UNDEF(0x0), 'them quickly!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), "<K>There's nothin' to worry about. Let's just get this", UNDEF(0x0), INT(10), UNDEF(0x0), 'over with!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<KR>They have superior numbers, but that shouldn't be a", UNDEF(0x0), INT(10), UNDEF(0x0), 'problem for us!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "<K>Of course not! Let's take 'em down!", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV101_04_00

    CallFunction("EVENT_BEGIN", [INT(7005)])
    CallFunction("camera_lookat", [FLOAT(182.27496337890625), FLOAT(1.1039996147155762), FLOAT(-609.15185546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.694999694824219), FLOAT(-91.46499633789062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.674999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_3")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_4", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_4")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_6")

    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40804), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40805), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40806), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40807), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40808), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40809), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40810), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40811), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40812), 'e09kmo90b', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_8")

    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62990), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62991), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62992), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62993), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62994), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62995), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62996), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(62997), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40804), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40805), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40806), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40807), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40808), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40809), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40810), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40811), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40812), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(179.7459716796875), FLOAT(-0.07799997925758362), FLOAT(-600.501953125), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(178.70599365234375), FLOAT(-0.07799997925758362), FLOAT(-600.380859375), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(179.1829833984375), FLOAT(-0.07799997925758362), FLOAT(-599.638916015625), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(180.55499267578125), FLOAT(-0.07799997925758362), FLOAT(-600.3408203125), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(178.1309814453125), FLOAT(-0.07799997925758362), FLOAT(-599.7978515625), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(181.03997802734375), FLOAT(-0.07799997925758362), FLOAT(-599.580810546875), FLOAT(181.6510009765625)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(177.71697998046875), FLOAT(0.744999885559082), FLOAT(-599.77294921875), FLOAT(179.052978515625)])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_0"), '#E_2#M_2#B_0'])
    CallFunction("chr_set_pos", [INT(62990), FLOAT(178.27899169921875), FLOAT(-0.03899998962879181), FLOAT(-608.372802734375), FLOAT(209.33697509765625)])
    CallFunction("chr_set_pos", [INT(62991), FLOAT(183.17999267578125), FLOAT(-0.03899998962879181), FLOAT(-606.801025390625), FLOAT(93.1409912109375)])
    CallFunction("chr_set_pos", [INT(62992), FLOAT(179.958984375), FLOAT(-0.03899998962879181), FLOAT(-607.52783203125), FLOAT(183.26995849609375)])
    CallFunction("chr_set_pos", [INT(62993), FLOAT(180.1619873046875), FLOAT(-0.03899998962879181), FLOAT(-611.348876953125), FLOAT(169.1309814453125)])
    CallFunction("chr_set_pos", [INT(62994), FLOAT(178.37896728515625), FLOAT(0.0), FLOAT(-610.846923828125), FLOAT(183.38800048828125)])
    CallFunction("chr_set_pos", [INT(62995), FLOAT(177.25799560546875), FLOAT(-0.03899998962879181), FLOAT(-608.928955078125), FLOAT(227.58697509765625)])
    CallFunction("chr_set_pos", [INT(62996), FLOAT(181.94097900390625), FLOAT(-0.03899998962879181), FLOAT(-610.164794921875), FLOAT(158.35400390625)])
    CallFunction("chr_set_pos", [INT(62997), FLOAT(183.2149658203125), FLOAT(0.0), FLOAT(-609.02880859375), FLOAT(129.9649658203125)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(183.93896484375), FLOAT(1.0029997825622559), FLOAT(-606.791015625), FLOAT(272.1259765625)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(182.2469482421875), FLOAT(1.0029997825622559), FLOAT(-610.926025390625), FLOAT(338.865966796875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(178.3070068359375), FLOAT(0.9689998626708984), FLOAT(-611.657958984375), FLOAT(7.411998748779297)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(176.50994873046875), FLOAT(-0.07799997925758362), FLOAT(-609.7998046875), FLOAT(44.214996337890625)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(178.32598876953125), FLOAT(-0.07799997925758362), FLOAT(-611.743896484375), FLOAT(7.458000183105469)])
    CallFunction("chr_set_pos", [INT(40806), FLOAT(183.99298095703125), FLOAT(-0.07799997925758362), FLOAT(-606.823974609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40807), FLOAT(183.907958984375), FLOAT(-0.07799997925758362), FLOAT(-609.576904296875), FLOAT(303.951904296875)])
    CallFunction("chr_set_pos", [INT(40808), FLOAT(182.24298095703125), FLOAT(-0.07799997925758362), FLOAT(-611.011962890625), FLOAT(338.218994140625)])
    CallFunction("chr_set_pos", [INT(40809), FLOAT(180.385986328125), FLOAT(-0.07799997925758362), FLOAT(-612.197998046875), FLOAT(346.409912109375)])
    CallFunction("chr_set_pos", [INT(40810), FLOAT(183.907958984375), FLOAT(0.9679999351501465), FLOAT(-609.576904296875), FLOAT(303.951904296875)])
    CallFunction("chr_set_pos", [INT(40811), FLOAT(180.40899658203125), FLOAT(0.9709999561309814), FLOAT(-612.19482421875), FLOAT(347.25390625)])
    CallFunction("chr_set_pos", [INT(40812), FLOAT(176.56097412109375), FLOAT(0.9700000286102295), FLOAT(-609.656005859375), FLOAT(47.537994384765625)])
    CallFunction("chr_set_flag", [INT(40801), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40802), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40803), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40810), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40811), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40812), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(64), or1(INT(4), INT(8))])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvPhoneTalkLoop'])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvPhoneTalkLoop'])
    Command("SetAnimation", [INT(62997), INT(2), 'AniEvPhoneTalkLoop'])
    Command("SetAnimation", [INT(62995), INT(2), 'AniEvPhoneHoldLoop'])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvTekosiLoop'])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvTekosiLoop'])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvUdegumiLoop'])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvUdegumiLoop'])
    CallFunction("chr_set_display_name", [INT(62990), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62991), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62992), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62993), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62994), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62995), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62996), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(62997), 'Família Dolor'])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(65535), '<C1>E assim eles avançaram com cuidado pelo antigo', INT(10), 'sistema de esgoto.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Por fim, chegaram a uma câmara ampla nas', INT(10), 'profundezas.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(182.2979736328125), FLOAT(1.1039996147155762), FLOAT(-609.8740234375), INT(3), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.694999694824219), FLOAT(-91.46499633789062), FLOAT(-0.0), INT(3), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.674999237060547), INT(3), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(3), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(62997), '#E_0#M[00110011001100110011000011001100]#B_0'])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(30500)])
    CallFunction("SOUND_PLAY_BGM", [INT(539), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvTeburiRyote'])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Então eram vocês — a Família Dolor!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(180.052001953125), FLOAT(0.7289998531341553), FLOAT(-604.782958984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.8489990234375), FLOAT(169.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.855998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_move_to", [INT(0), FLOAT(179.844970703125), FLOAT(-0.07799997925758362), FLOAT(-601.75390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(1), FLOAT(178.80499267578125), FLOAT(-0.07799997925758362), FLOAT(-601.6328125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(2), FLOAT(179.281982421875), FLOAT(-0.07799997925758362), FLOAT(-600.891845703125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_move_to", [INT(3), FLOAT(180.65399169921875), FLOAT(-0.07799997925758362), FLOAT(-601.593994140625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(4), FLOAT(178.22998046875), FLOAT(-0.07799997925758362), FLOAT(-601.051025390625), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [LoadVar("VAR_0"), FLOAT(181.13897705078125), FLOAT(-0.07799997925758362), FLOAT(-600.8330078125), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_move_to", [INT(64), FLOAT(177.71697998046875), FLOAT(0.744999885559082), FLOAT(-600.751953125), FLOAT(0.7999999523162842), INT(1), INT(0)])
    CallFunction("chr_look_chr", [INT(62990), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62991), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62992), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62993), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62994), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62995), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62996), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_chr", [INT(62997), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_turn_to_chr", [INT(62991), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62992), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62996), INT(0), FLOAT(170.0), INT(0), INT(3)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvPhoneTalkEnd'])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvPhoneTalkEnd'])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvPhoneTalkEnd'])
    Command("SetAnimation", [INT(62997), INT(2), 'AniEvPhoneTalkEnd'])
    Command("SetAnimation", [INT(62995), INT(2), 'AniEvPhoneHoldEnd'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_turn_to_chr", [INT(62990), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62993), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62994), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_turn_to_chr", [INT(62995), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_turn_to_chr", [INT(62997), INT(0), FLOAT(170.0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [INT(62990)])
    CallFunction("chr_wait_turn", [INT(62991)])
    CallFunction("chr_wait_turn", [INT(62992)])
    CallFunction("chr_wait_turn", [INT(62993)])
    CallFunction("chr_wait_turn", [INT(62994)])
    CallFunction("chr_wait_turn", [INT(62995)])
    CallFunction("chr_wait_turn", [INT(62996)])
    CallFunction("chr_wait_turn", [INT(62997)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvKintyo'])
    Command("Cmd_text_06", [INT(62990), '<#E_2#M_6#B_0>', '<K>Quem são vocês?!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62991), '<#E_6#M_6#B_0>', '<KR>É o maldito spriggan! Por que ele está aqui?!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_wait_move", [INT(0)])
    CallFunction("chr_wait_move", [INT(1)])
    CallFunction("chr_wait_move", [INT(2)])
    CallFunction("chr_wait_move", [INT(3)])
    CallFunction("chr_wait_move", [INT(4)])
    CallFunction("chr_wait_move", [LoadVar("VAR_0")])
    CallFunction("chr_wait_move", [INT(64)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvHuan'])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', '<K>Essa é a gangue da qual o Ronald fazia parte, antes de', INT(10), 'ser preso pelo incidente da Aramis.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<K>Então, vocês que estão por trás do tráfico de armas, hein?'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvYareyare'])
    Command("Cmd_text_06", [INT(3), '<#E[A]#M_0#B_0>', '<KR>E eu aqui, todo empolgado para um confronto com ', INT(10), 'um grande vilão, mas vocês são só o mesmo lixo de ', INT(10), 'máfia de terceira que já enfrentamos um milhão de vezes.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(180.35198974609375), FLOAT(0.9249999523162842), FLOAT(-609.458984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.41299819946289), FLOAT(160.25299072265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.937999725341797), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(179.83599853515625), FLOAT(-0.07799997925758362), FLOAT(-601.789794921875), FLOAT(175.57598876953125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(178.88397216796875), FLOAT(-0.07799997925758362), FLOAT(-601.809814453125), FLOAT(175.57598876953125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(179.64398193359375), FLOAT(-0.07799997925758362), FLOAT(-600.85693359375), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(180.68896484375), FLOAT(-0.07799997925758362), FLOAT(-601.471923828125), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(178.22698974609375), FLOAT(-0.07799997925758362), FLOAT(-601.036865234375), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(181.70599365234375), FLOAT(-0.07799997925758362), FLOAT(-600.91796875), FLOAT(175.574951171875)])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvKintyo2Teburi'])
    Command("Cmd_text_06", [INT(62992), '<#E_6#M_6#B_0>', 'R-Repete isso se tiver coragem!'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvTeburiRyote'])
    Command("Cmd_text_06", [INT(62993), '<#E[7]#M_2#B_0>', 'Já tivemos problemas suficientes ficando na mira da polícia', INT(10), 'e da guilda, graças àquele moleque mimado maldito.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(62994), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(62994), '<#E_6#M_2#B_0>', 'De jeito nenhum vamos deixar vocês arruinarem esse', INT(10), 'esquema da galinha dos ovos de ouro que bolamos', INT(10), 'sozinhos!'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(178.39398193359375), FLOAT(0.9249999523162842), FLOAT(-609.25390625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.036998748779297), FLOAT(44.9639892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.381999969482422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(177.73394775390625), FLOAT(0.9249999523162842), FLOAT(-608.578857421875), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.036998748779297), FLOAT(44.9639892578125), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.381999969482422), INT(8), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(8), INT(3), INT(-1)])
    Command("SetAnimation", [INT(62990), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62991), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62992), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62993), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62994), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62995), INT(2), 'AniEvArmed'])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(62996), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(62997), INT(2), 'AniEvArmed'])
    CallFunction("wait", [INT(1)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvArmed'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvArmed'])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("camera_lookat", [FLOAT(179.45599365234375), FLOAT(1.2369999885559082), FLOAT(-601.56494140625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.856999397277832), FLOAT(19.875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.2179994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(28.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E[9]#M_0#B_0>', 'Sozinhos?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', 'Coletar informações pessoais? Usar o medo pra forçar', INT(10), 'as pessoas a cometer crimes?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_A#M_2#B_0>', 'Cara, isso saiu direto da cartilha da Almata.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', 'Você só perdeu uma lição crucial: no final, eles', INT(10), 'foram aniquilados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E[3]#M_2#B_0>', 'Agora, quanto aos podres que têm sobre todas as pessoas que', INT(10), 'vocês arrastaram para sua empresa criminosa...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'Vocês vão entregar tudo pra gente!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<KR>E queremos todo o equipamento que usaram nesses', INT(10), 'serviços também!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("camera_lookat", [FLOAT(180.3719482421875), FLOAT(0.7049999237060547), FLOAT(-605.5458984375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.819000244140625), FLOAT(163.14599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.987998962402344), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(180.8699951171875), FLOAT(0.7049999237060547), FLOAT(-605.3779296875), INT(10), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.819000244140625), FLOAT(163.14599609375), FLOAT(-0.0), INT(10), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.987998962402344), INT(10), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(10), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(180.50994873046875), FLOAT(-0.07799997925758362), FLOAT(-600.1689453125), FLOAT(175.574951171875)])
    CallFunction("CHR_HEAD_NO", [INT(62990), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(62990), '<#E_6#M_6#B_0>', '<KR>Vão pro inferno!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(62991), '<#E_6#M_2#B_0>', '<K>Acham que vamos deixar vocês nos pararem?!'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_battle_bgmset", [INT(40), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("flag", [INT(9014)])
    JumpWhenFalse("Loc_9", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', '<KR>Oito hostis confirmados. Teremos que interceptá-los', INT(10), 'rapidamente!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', '<K>Não tem com o que se preocupar. Vamos acabar', INT(10), 'logo com isso!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_10')

    Label("Loc_9")

    CallFunction("flag", [INT(9017)])
    JumpWhenFalse("Loc_10", isfalse(LoadResult(0)))
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<KR>Eles têm vantagem numérica, mas isso não deve ser', INT(10), 'problema para nós!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', '<K>Claro que não! Vamos derrubar eles!'])
    CallFunction("wait_prompt", [])

    Label("Loc_10")

    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_stop", [INT(-1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x8a0a
    set_current_function("QSV101_04_00_END")
    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_QSV101_04_00', UNDEF(0x0), 'btl_QSV101_04_00', UNDEF(0x0)],
    )

#Instructions QSV101_04_00_END

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_END_BTL", ['BT_AREA_QSV101_04_00', 'btl_QSV101_04_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8a67
    set_current_function("QSV101_04_01")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(7006), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [FLOAT(179.8919677734375), UNDEF(0x0), FLOAT(0.5309998989105225), UNDEF(0x0), FLOAT(-603.783935546875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.102996826171875), UNDEF(0x0), FLOAT(161.69195556640625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.504999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0727', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0727_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0727', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0727_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0727', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr0727_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr0727', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr0727_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), 'g00obj02', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), 'e09kmo90b', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.136962890625), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.93896484375), UNDEF(0x0), FLOAT(175.57598876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(180.14794921875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.22900390625), UNDEF(0x0), FLOAT(175.57598876953125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(179.032958984375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-602.391845703125), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(178.010986328125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.739013671875), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(179.0050048828125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-600.576904296875), UNDEF(0x0), FLOAT(175.5849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(181.13397216796875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-601.6728515625), UNDEF(0x0), FLOAT(175.574951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(178.37896728515625), UNDEF(0x0), FLOAT(0.744999885559082), UNDEF(0x0), FLOAT(-600.4599609375), UNDEF(0x0), FLOAT(179.052978515625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(178.9019775390625), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-607.255859375), UNDEF(0x0), FLOAT(17.518997192382812), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(181.9169921875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-606.3408203125), UNDEF(0x0), FLOAT(76.31597900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(180.2760009765625), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-606.575927734375), UNDEF(0x0), FLOAT(176.44195556640625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(179.96295166015625), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-609.60791015625), UNDEF(0x0), FLOAT(42.83000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), FLOAT(178.45599365234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-610.014892578125), UNDEF(0x0), FLOAT(314.14990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(177.49395751953125), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-607.93798828125), UNDEF(0x0), FLOAT(25.9219970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(181.28497314453125), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-609.138916015625), UNDEF(0x0), FLOAT(349.2579345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(182.2349853515625), UNDEF(0x0), FLOAT(-0.03899998962879181), UNDEF(0x0), FLOAT(-608.3759765625), UNDEF(0x0), FLOAT(339.866943359375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(183.93896484375), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(-606.791015625), UNDEF(0x0), FLOAT(272.1259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), FLOAT(182.2469482421875), UNDEF(0x0), FLOAT(1.0029997825622559), UNDEF(0x0), FLOAT(-610.926025390625), UNDEF(0x0), FLOAT(338.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), FLOAT(178.3070068359375), UNDEF(0x0), FLOAT(0.9689998626708984), UNDEF(0x0), FLOAT(-611.657958984375), UNDEF(0x0), FLOAT(7.411998748779297), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40804), UNDEF(0x0), FLOAT(176.50994873046875), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-609.7998046875), UNDEF(0x0), FLOAT(44.214996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40805), UNDEF(0x0), FLOAT(178.32598876953125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-611.743896484375), UNDEF(0x0), FLOAT(7.458000183105469), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40806), UNDEF(0x0), FLOAT(183.99298095703125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-606.823974609375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), FLOAT(183.907958984375), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-609.576904296875), UNDEF(0x0), FLOAT(303.951904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40808), UNDEF(0x0), FLOAT(182.24298095703125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-611.011962890625), UNDEF(0x0), FLOAT(338.218994140625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40809), UNDEF(0x0), FLOAT(180.385986328125), UNDEF(0x0), FLOAT(-0.07799997925758362), UNDEF(0x0), FLOAT(-612.197998046875), UNDEF(0x0), FLOAT(346.409912109375), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), FLOAT(183.907958984375), UNDEF(0x0), FLOAT(0.9679999351501465), UNDEF(0x0), FLOAT(-609.576904296875), UNDEF(0x0), FLOAT(303.951904296875), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), FLOAT(180.40899658203125), UNDEF(0x0), FLOAT(0.9709999561309814), UNDEF(0x0), FLOAT(-612.19482421875), UNDEF(0x0), FLOAT(347.25390625), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), FLOAT(176.56097412109375), UNDEF(0x0), FLOAT(0.9700000286102295), UNDEF(0x0), FLOAT(-609.656005859375), UNDEF(0x0), FLOAT(47.537994384765625), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40802), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40803), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40810), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40811), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40812), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40301), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40302), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40304), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40305), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40306), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40307), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40308), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTaore1', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'Dolor Family', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(30500), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(539), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40301), UNDEF(0x0), '<#E[7]#M_2#B_0>', UNDEF(0x0), "<K>Urgh... They're tough...", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(40302), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<KR>Our... Our money!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>Phew... Hostiles suppressed!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Hah. Is this really all they're good for?", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<KR>Now we need to figure out what to do with all this', UNDEF(0x0), INT(10), UNDEF(0x0), 'data and hardware.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>We made an agreement with our clients. Their', UNDEF(0x0), INT(10), UNDEF(0x0), 'personal information and records of their criminal', UNDEF(0x0), INT(10), UNDEF(0x0), 'activity goes.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>But as for the rest of it... Might as well let the guild', UNDEF(0x0), INT(10), UNDEF(0x0), 'decide.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>You're right... And they can decide what to do with", UNDEF(0x0), INT(10), UNDEF(0x0), 'them, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>We should cooperate with the police, too, so that', UNDEF(0x0), INT(10), UNDEF(0x0), "they can make sure something like this doesn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'happen again.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "<KR>Yeah, that's a good idea.", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), '<KR>...Actually, it might be best just to leave it to our', UNDEF(0x0), INT(10), UNDEF(0x0), 'clients.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<KR>Gigs like this can usually be avoided just by being', UNDEF(0x0), INT(10), UNDEF(0x0), 'informed and prepared.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "<KR>It'll be up to our clients to figure out how they want", UNDEF(0x0), INT(10), UNDEF(0x0), 'to face their part in something like this.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<K>That works for me. The idea of letting them off the', UNDEF(0x0), INT(10), UNDEF(0x0), "hook completely didn't sit right with me anyway.", UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>It might be good to have them pay some sort of price', UNDEF(0x0), INT(10), UNDEF(0x0), 'so they can reflect on their actions.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<KR>I say we destroy it all. Rather nip this in the bud than', UNDEF(0x0), INT(10), UNDEF(0x0), 'have it come back to bite us down the line.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<K>Hell yeah. It doesn't get much quicker and dirtier", UNDEF(0x0), INT(10), UNDEF(0x0), 'than to smash shit up!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<KR>There's some quality material here, so admittedly, I", UNDEF(0x0), INT(10), UNDEF(0x0), 'do have my reservations about that approa—', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<K>No mercy. I will burn it all to the ground!', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(40807), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>After that, they anonymously reported the Dolor', UNDEF(0x0), INT(10), UNDEF(0x0), 'Family and left...', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Then they returned to their client to make a report.', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV101_04_01

    CallFunction("EVENT_BEGIN", [INT(7006)])
    CallFunction("camera_lookat", [FLOAT(179.8919677734375), FLOAT(0.5309998989105225), FLOAT(-603.783935546875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.102996826171875), FLOAT(161.69195556640625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.504999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("party_is_reserve", [INT(5), INT(-1)])
    JumpWhenFalse("Loc_11", LoadResult(0))
    AssignVar("VAR_1", INT(6))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_11")

    CallFunction("party_is_reserve", [INT(6), INT(-1)])
    JumpWhenFalse("Loc_12", LoadResult(0))
    AssignVar("VAR_1", INT(5))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_12")

    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("chr_create", [INT(6), '', '', INT(0)])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("chr_create", [INT(5), '', '', INT(0)])

    Label("Loc_14")

    CallFunction("chr_create", [INT(64), '', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0727', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0727_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0727', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0727_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0727', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr0727_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr0727', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr0727_c01', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40802), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40803), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40804), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40805), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40806), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40807), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40808), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40809), 'g00obj02', '', INT(0)])
    CallFunction("chr_create", [INT(40810), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40811), 'e09kmo90b', '', INT(0)])
    CallFunction("chr_create", [INT(40812), 'e09kmo90b', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])

    Label("Loc_16")

    CallFunction("event_entry_chr", [INT(64), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40301), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40302), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40303), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40304), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40305), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40306), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40307), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40308), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40802), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40803), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40804), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40805), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40806), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40807), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40808), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40809), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40810), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40811), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40812), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(180.136962890625), FLOAT(-0.07799997925758362), FLOAT(-601.93896484375), FLOAT(175.57598876953125)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(180.14794921875), FLOAT(-0.07799997925758362), FLOAT(-600.22900390625), FLOAT(175.57598876953125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(179.032958984375), FLOAT(-0.07799997925758362), FLOAT(-602.391845703125), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(178.010986328125), FLOAT(-0.07799997925758362), FLOAT(-601.739013671875), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(179.0050048828125), FLOAT(-0.07799997925758362), FLOAT(-600.576904296875), FLOAT(175.5849609375)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(181.13397216796875), FLOAT(-0.07799997925758362), FLOAT(-601.6728515625), FLOAT(175.574951171875)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(178.37896728515625), FLOAT(0.744999885559082), FLOAT(-600.4599609375), FLOAT(179.052978515625)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(178.9019775390625), FLOAT(-0.03899998962879181), FLOAT(-607.255859375), FLOAT(17.518997192382812)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(181.9169921875), FLOAT(0.0), FLOAT(-606.3408203125), FLOAT(76.31597900390625)])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(180.2760009765625), FLOAT(-0.03899998962879181), FLOAT(-606.575927734375), FLOAT(176.44195556640625)])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(179.96295166015625), FLOAT(-0.03899998962879181), FLOAT(-609.60791015625), FLOAT(42.83000183105469)])
    CallFunction("chr_set_pos", [INT(40305), FLOAT(178.45599365234375), FLOAT(0.0), FLOAT(-610.014892578125), FLOAT(314.14990234375)])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(177.49395751953125), FLOAT(-0.03899998962879181), FLOAT(-607.93798828125), FLOAT(25.9219970703125)])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(181.28497314453125), FLOAT(-0.03899998962879181), FLOAT(-609.138916015625), FLOAT(349.2579345703125)])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(182.2349853515625), FLOAT(-0.03899998962879181), FLOAT(-608.3759765625), FLOAT(339.866943359375)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(183.93896484375), FLOAT(1.0029997825622559), FLOAT(-606.791015625), FLOAT(272.1259765625)])
    CallFunction("chr_set_pos", [INT(40802), FLOAT(182.2469482421875), FLOAT(1.0029997825622559), FLOAT(-610.926025390625), FLOAT(338.865966796875)])
    CallFunction("chr_set_pos", [INT(40803), FLOAT(178.3070068359375), FLOAT(0.9689998626708984), FLOAT(-611.657958984375), FLOAT(7.411998748779297)])
    CallFunction("chr_set_pos", [INT(40804), FLOAT(176.50994873046875), FLOAT(-0.07799997925758362), FLOAT(-609.7998046875), FLOAT(44.214996337890625)])
    CallFunction("chr_set_pos", [INT(40805), FLOAT(178.32598876953125), FLOAT(-0.07799997925758362), FLOAT(-611.743896484375), FLOAT(7.458000183105469)])
    CallFunction("chr_set_pos", [INT(40806), FLOAT(183.99298095703125), FLOAT(-0.07799997925758362), FLOAT(-606.823974609375), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40807), FLOAT(183.907958984375), FLOAT(-0.07799997925758362), FLOAT(-609.576904296875), FLOAT(303.951904296875)])
    CallFunction("chr_set_pos", [INT(40808), FLOAT(182.24298095703125), FLOAT(-0.07799997925758362), FLOAT(-611.011962890625), FLOAT(338.218994140625)])
    CallFunction("chr_set_pos", [INT(40809), FLOAT(180.385986328125), FLOAT(-0.07799997925758362), FLOAT(-612.197998046875), FLOAT(346.409912109375)])
    CallFunction("chr_set_pos", [INT(40810), FLOAT(183.907958984375), FLOAT(0.9679999351501465), FLOAT(-609.576904296875), FLOAT(303.951904296875)])
    CallFunction("chr_set_pos", [INT(40811), FLOAT(180.40899658203125), FLOAT(0.9709999561309814), FLOAT(-612.19482421875), FLOAT(347.25390625)])
    CallFunction("chr_set_pos", [INT(40812), FLOAT(176.56097412109375), FLOAT(0.9700000286102295), FLOAT(-609.656005859375), FLOAT(47.537994384765625)])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [INT(4), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvBtlWait'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlWait'])
    CallFunction("chr_set_flag", [INT(40801), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40802), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40803), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40810), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40811), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(40812), or1(INT(4), INT(8))])
    CallFunction("chr_set_flag", [INT(64), or1(INT(4), INT(8))])
    Command("SetAnimation", [INT(40301), INT(2), 'AniEvTaore3'])
    Command("SetAnimation", [INT(40302), INT(2), 'AniEvTaore1'])
    Command("SetAnimation", [INT(40303), INT(2), 'AniEvTaore3'])
    Command("SetAnimation", [INT(40304), INT(2), 'AniEvTaore1'])
    Command("SetAnimation", [INT(40305), INT(2), 'AniEvTaore2'])
    Command("SetAnimation", [INT(40306), INT(2), 'AniEvTaore3'])
    Command("SetAnimation", [INT(40307), INT(2), 'AniEvTaore2'])
    Command("SetAnimation", [INT(40308), INT(2), 'AniEvTaore1'])
    CallFunction("chr_set_display_name", [INT(40301), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40302), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40303), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40304), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40305), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40306), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40307), 'Família Dolor'])
    CallFunction("chr_set_display_name", [INT(40308), 'Família Dolor'])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(30500)])
    CallFunction("SOUND_PLAY_BGM", [INT(539), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_06", [INT(40301), '<#E[7]#M_2#B_0>', '<K>Urgh... Eles são durões...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(40302), '<#E[9]#M_2#B_0>', '<KR>Nosso... Nosso dinheiro!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(2), '<#E_0#M_0#B_0>', '<K>Ufa... Hostis suprimidos!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', '<K>Hah. É só pra isso que eles servem?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', '<KR>Agora precisamos decidir o que fazer com todos esses', INT(10), 'dados e equipamentos.'])
    CallFunction("wait_prompt", [])
    CallFunction("fade_out", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.2999999523162842), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("QSV101_04_01_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.2999999523162842), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_17", equal(LoadResult(0), INT(0)))
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<KR>Fizemos um acordo com nossos clientes. As informações', INT(10), 'pessoais e registros de atividades criminosas deles', INT(10), 'serão descartados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Mas quanto ao resto... É melhor deixar a guilda', INT(10), 'decidir.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E[1]#M_2#B_0>', '<KR>Tem razão... E eles podem decidir o que fazer com', INT(10), 'os bandidos também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<KR>Devemos cooperar com a polícia também, para que', INT(10), 'possam garantir que algo assim não aconteça', INT(10), 'de novo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_0#M_A#B_0>', '<KR>Sim, é uma boa ideia.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_18')

    Label("Loc_17")

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_19", equal(LoadResult(0), INT(1)))
    Command("SetAnimation", [INT(0), INT(2), 'AniEvDisarm'])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<KR>...Na verdade, talvez seja melhor deixar isso para os nossos', INT(10), 'clientes.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_2#B_0>', '<KR>Trabalhos assim geralmente podem ser evitados apenas', INT(10), 'estando informado e preparado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', '<KR>Caberá aos nossos clientes decidir como querem', INT(10), 'encarar a participação deles em algo assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', '<K>Por mim tudo bem. A ideia de deixá-los impunes', INT(10), 'completamente não me agradava mesmo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', '<KR>Talvez seja bom fazê-los pagar algum preço para', INT(10), 'que possam refletir sobre suas ações.'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_18')

    Label("Loc_19")

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_18", equal(LoadResult(0), INT(2)))
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', '<KR>Eu digo pra destruirmos tudo. Melhor cortar o mal pela raiz', INT(10), 'do que ter problemas com isso mais tarde.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', '<K>Com certeza. Não existe jeito mais rápido e sujo', INT(10), 'do que quebrar tudo!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', '<KR>Tem material de qualidade aqui, então confesso que', INT(10), 'tenho minhas reservas sobre essa aborda—'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', '<K>Sem piedade. Vou queimar tudo até o chão!'])
    CallFunction("wait_prompt", [])

    Label("Loc_18")

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_20", equal(LoadResult(0), INT(2)))
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_play_se", [INT(40041), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40807), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    JUMP('Loc_21')

    Label("Loc_20")

    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])

    Label("Loc_21")

    Command("Cmd_text_06", [INT(65535), '<C1>Depois disso, eles denunciaram anonimamente a Família', INT(10), 'Dolor e foram embora...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65535), '<C1>Então eles voltaram ao cliente para fazer o relatório.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xa4ec
    set_current_function("QSV101_04_01_END")
    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(34409), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(34410), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions QSV101_04_01_END

    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(2)])
    CallFunction("QSV101_04_01_SELECT_00", [])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(2)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_22", equal(LoadResult(0), INT(0)))
    CallFunction("set_flag", [INT(34409)])
    JUMP('Loc_23')

    Label("Loc_22")

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_23", equal(LoadResult(0), INT(1)))
    CallFunction("set_flag", [INT(34410)])
    JUMP('Loc_23')

    Label("Loc_23")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa662
    set_current_function("QSV101_04_01_SELECT_00")
    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Apagar os dados e deixar o assunto para a Guilda', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Entregar os dados às partes afetadas', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Destruir o hardware', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = ['O que devemos fazer aqui?', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Apagar os dados e deixar o assunto para a Guilda', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Entregar os dados às partes afetadas', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'Destruir o hardware', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = ['O que devemos fazer aqui?', UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions QSV101_04_01_SELECT_00

    CallFunction("global_work", [INT(0)])
    JumpWhenFalse("Loc_24", equal(LoadResult(0), INT(-1)))
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), FLOAT(0.2999999523162842)])
    CallFunction("ui_set_alignment_select_item", [INT(0), 'Apagar os dados e deixar o assunto para a Guilda'])
    CallFunction("ui_set_alignment_select_item", [INT(1), 'Entregar os dados às partes afetadas'])
    CallFunction("ui_set_alignment_select_item", [INT(2), 'Destruir o hardware'])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("ui_open_alignment_select", ['O que devemos fazer aqui?', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("set_global_work", [INT(0), LoadVar("VAR_0")])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    POP(4)

    Label("Loc_24")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa765
    set_current_function("MP_SPOT_099")
    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3600), UNDEF(0x0)],
    )

#Instructions MP_SPOT_099

    CallFunction("set_flag", [INT(3600)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()