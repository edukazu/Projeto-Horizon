from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0101",
	varin= [['chrNum', UNDEF(0x0)],['chrX', UNDEF(0x0)],['chrZ', UNDEF(0x0)],['standardX', UNDEF(0x0)],['standardZ', UNDEF(0x0)],['lastMenuSel', UNDEF(0x0)],['lastMotSel', UNDEF(0x0)],['lastBtlMotSel', UNDEF(0x0)],['moveOnFlag', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "Init",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestBattleMenu",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MotionTestMenu",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "PutChrs",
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
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Front2",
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
	name= "end_async",
	input_args  = [],
	output_args = [],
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
	name= "putArrangeChr",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "putChr",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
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
#original file addr: 0x7a68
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
#original file addr: 0x7a7e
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
#original file addr: 0x7a94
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
#original file addr: 0x7aaf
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
#original file addr: 0x7aca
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
#original file addr: 0x7ae0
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
#original file addr: 0x7af6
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
#original file addr: 0x7b20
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
#original file addr: 0x7b3b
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
#original file addr: 0x7b56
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
#original file addr: 0x7b80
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
#original file addr: 0x7baa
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
#original file addr: 0x7bd9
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
#original file addr: 0x7bfe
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
#original file addr: 0x7c0b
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
#original file addr: 0x7c21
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
#original file addr: 0x7c2e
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
#original file addr: 0x7c45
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
#original file addr: 0x7c5b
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
#original file addr: 0x7c80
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
#original file addr: 0x7c97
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
#original file addr: 0x7cb8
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
#original file addr: 0x7cf1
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
#original file addr: 0x7d11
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
#original file addr: 0x7d2c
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
#original file addr: 0x7d42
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
#original file addr: 0x7d7b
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
#original file addr: 0x7db4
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
#original file addr: 0x7dde
    set_current_function("TALK_END")
    add_struct(
	id = 30,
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
#original file addr: 0x7e27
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
#original file addr: 0x7e30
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
#original file addr: 0x7e55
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
#original file addr: 0x7e75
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
#original file addr: 0x7e9f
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
#original file addr: 0x7eb5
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
#original file addr: 0x7ec7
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
#original file addr: 0x7ed9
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
#original file addr: 0x7ef4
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
#original file addr: 0x7f06
    set_current_function("Init")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a0101', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_a0101'])
    AssignVar("VAR_0", INT(0))
    STORE32(1)
    AssignVar("VAR_0", INT(0))
    STORE32(2)
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    AssignVar("VAR_0", INT(-20))
    STORE32(3)
    AssignVar("VAR_0", INT(-10))
    STORE32(4)
    AssignVar("VAR_0", INT(0))
    STORE32(5)
    AssignVar("VAR_0", INT(0))
    STORE32(6)
    AssignVar("VAR_0", INT(0))
    STORE32(7)
    AssignVar("VAR_0", INT(1))
    STORE32(8)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7f87
    set_current_function("Reinit")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40300), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40300), UNDEF(0x0), FLOAT(-5.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), FLOAT(5.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), FLOAT(15.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a0101.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40300), UNDEF(0x0), 'a0101.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'a0101.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'a0101.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'a00kag99', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'PutChrs', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_create", [INT(40300), 'chr9990', '', INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr9990', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-15.0), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40300), FLOAT(-5.5), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), FLOAT(5.5), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40302), FLOAT(15.5), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a0101.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40300), 'a0101.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40301), 'a0101.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40302), 'a0101.TK_Front2'])
    CallFunction("chr_create", [INT(40303), 'a00kag99', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40303), INT(2)])
    Command("Cmd_system_03", [INT(65535), INT(241), 'PutChrs'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x81b5
    set_current_function("PutChrs")
    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c70', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0123_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0124_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0124_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0124_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0124_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0124_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0125', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c70', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0125_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0126_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0126_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0126_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0126_c71', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0126_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0127', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0307_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0129', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0011', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0130_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0130_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0130', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0010', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0010_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0306', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c63', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0306_c73', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0121', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0121_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0298', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0303_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0303_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0120', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c12', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0120_c63', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0122', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0009', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0009_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0111', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0112', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0112_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0112_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0113_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0114_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0115_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0115_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0115_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0115_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0115_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0117_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0117', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0117_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0118', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0119', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['chr0299', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0299_c00', UNDEF(0x0)],
    )

#Instructions PutChrs

    AssignVar("VAR_0", 'PutChrs')
    POP2(1)
    CallFunction("putChr", ['chr0123', INT(0)])
    CallFunction("putArrangeChr", ['chr0123_c00'])
    CallFunction("putArrangeChr", ['chr0123_c01'])
    CallFunction("putArrangeChr", ['chr0123_c02'])
    AssignVar("VAR_0", INT(4))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0123_c07'])
    CallFunction("putArrangeChr", ['chr0123_c70'])
    CallFunction("putArrangeChr", ['chr0123_c71'])
    CallFunction("putArrangeChr", ['chr0123_c73'])
    CallFunction("putChr", ['chr0124', INT(0)])
    CallFunction("putArrangeChr", ['chr0124_c00'])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0124_c02'])
    AssignVar("VAR_0", INT(4))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0124_c07'])
    CallFunction("putArrangeChr", ['chr0124_c71'])
    CallFunction("putArrangeChr", ['chr0124_c73'])
    CallFunction("putChr", ['chr0125', INT(0)])
    CallFunction("putArrangeChr", ['chr0125_c00'])
    CallFunction("putArrangeChr", ['chr0125_c01'])
    CallFunction("putArrangeChr", ['chr0125_c02'])
    CallFunction("putArrangeChr", ['chr0125_c70'])
    CallFunction("putArrangeChr", ['chr0125_c71'])
    CallFunction("putArrangeChr", ['chr0125_c73'])
    CallFunction("putChr", ['chr0126', INT(0)])
    CallFunction("putArrangeChr", ['chr0126_c00'])
    CallFunction("putArrangeChr", ['chr0126_c01'])
    CallFunction("putArrangeChr", ['chr0126_c02'])
    CallFunction("putArrangeChr", ['chr0126_c71'])
    CallFunction("putArrangeChr", ['chr0126_c73'])
    CallFunction("putChr", ['chr0127', INT(0)])
    CallFunction("putChr", ['chr0307', INT(0)])
    CallFunction("putArrangeChr", ['chr0307_c99'])
    CallFunction("putChr", ['chr0336', INT(0)])
    CallFunction("putChr", ['chr0129', INT(0)])
    CallFunction("putChr", ['chr0011', INT(0)])
    CallFunction("putChr", ['chr0130_c11', INT(0)])
    CallFunction("putArrangeChr", ['chr0130_c10'])
    CallFunction("putArrangeChr", ['chr0130'])
    CallFunction("putChr", ['chr0010', INT(0)])
    CallFunction("putArrangeChr", ['chr0010_c00'])
    CallFunction("putChr", ['chr0306', INT(0)])
    CallFunction("putArrangeChr", ['chr0306_c00'])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0306_c02'])
    CallFunction("putArrangeChr", ['chr0306_c03'])
    CallFunction("putArrangeChr", ['chr0306_c04'])
    CallFunction("putArrangeChr", ['chr0306_c63'])
    CallFunction("putArrangeChr", ['chr0306_c73'])
    CallFunction("putChr", ['chr0121', INT(0)])
    CallFunction("putArrangeChr", ['chr0121_c00'])
    AssignVar("VAR_0", add(Load32(1), FLOAT(0.5)))
    STORE32(1)
    CallFunction("putChr", ['chr0298', INT(0)])
    AssignVar("VAR_0", add(Load32(1), FLOAT(0.5)))
    STORE32(1)
    CallFunction("putChr", ['chr0303', INT(0)])
    CallFunction("putArrangeChr", ['chr0303_c00'])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0303_c02'])
    CallFunction("putChr", ['chr0120', INT(0)])
    CallFunction("putArrangeChr", ['chr0120_c01'])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0120_c02'])
    CallFunction("putArrangeChr", ['chr0120_c03'])
    AssignVar("VAR_0", INT(4))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0120_c12'])
    CallFunction("putArrangeChr", ['chr0120_c63'])
    CallFunction("putChr", ['chr0122_c10', INT(0)])
    CallFunction("putArrangeChr", ['chr0122_c00'])
    CallFunction("putArrangeChr", ['chr0122_c01'])
    CallFunction("putArrangeChr", ['chr0122'])
    CallFunction("putArrangeChr", ['chr0122_c11'])
    AssignVar("VAR_0", add(Load32(1), INT(1)))
    STORE32(1)
    CallFunction("putChr", ['chr0009', INT(0)])
    CallFunction("putArrangeChr", ['chr0009_c00'])
    CallFunction("putChr", ['chr0111', INT(0)])
    CallFunction("putChr", ['chr0112', INT(0)])
    CallFunction("putArrangeChr", ['chr0112_c00'])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0112_c02'])
    CallFunction("putChr", ['chr0113', INT(0)])
    AssignVar("VAR_0", INT(2))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0113_c02'])
    CallFunction("putChr", ['chr0114_c10', INT(0)])
    CallFunction("putArrangeChr", ['chr0114'])
    CallFunction("putChr", ['chr0115_c10', INT(0)])
    CallFunction("putArrangeChr", ['chr0115_c11'])
    CallFunction("putArrangeChr", ['chr0115'])
    CallFunction("putArrangeChr", ['chr0115_c01'])
    CallFunction("putArrangeChr", ['chr0115_c02'])
    CallFunction("putArrangeChr", ['chr0115_c03'])
    CallFunction("putChr", ['chr0116', INT(0)])
    CallFunction("putArrangeChr", ['chr0116_c00'])
    CallFunction("putArrangeChr", ['chr0116_c01'])
    CallFunction("putArrangeChr", ['chr0116_c02'])
    CallFunction("putChr", ['chr0117_c10', INT(0)])
    CallFunction("putArrangeChr", ['chr0117'])
    CallFunction("putArrangeChr", ['chr0117_c00'])
    CallFunction("putChr", ['chr0118', INT(0)])
    CallFunction("putChr", ['chr0119', INT(0)])
    CallFunction("putChr", ['chr0299', INT(0)])
    CallFunction("putArrangeChr", ['chr0299_c00'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8a51
    set_current_function("putChr")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0101.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0101.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions putChr

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40001), Load32(0)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_2"), LoadVar("PARAM_1"), '', INT(1024)])
    CallFunction("chr_create", [add(LoadVar("VAR_2"), INT(500)), 'g00isu01', '', or1(INT(2), INT(4))])
    CallFunction("end_async", [])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(256)])
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(Load32(3), multiply(Load32(1), FLOAT(1.5))))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", Load32(4))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    JumpWhenFalse("Loc_2", LoadVar("PARAM_0"))
    AssignVar("VAR_6", FLOAT(1.1999998092651367))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), INT(8)])

    Label("Loc_2")

    CallFunction("chr_set_pos", [LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEvWait', FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [LoadVar("VAR_2"), 'a0101.TK_Front'])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_2"), INT(500)), LoadVar("VAR_3"), INT(0), LoadVar("VAR_5"), INT(0)])
    AssignVar("VAR_6", add(Load32(0), INT(1)))
    STORE32(0)
    AssignVar("VAR_6", add(Load32(1), INT(1)))
    STORE32(1)
    AssignVar("VAR_6", INT(0))
    STORE32(2)
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8c35
    set_current_function("putArrangeChr")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0101.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0101.TK_Front', UNDEF(0x0)],
    )

#Instructions putArrangeChr

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40001), Load32(0)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_1"), LoadVar("PARAM_0"), '', INT(1024)])
    CallFunction("end_async", [])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), add(Load32(3), multiply(subtract(Load32(1), INT(1)), FLOAT(1.5))), INT(0), subtract(Load32(4), multiply(add(Load32(2), INT(1)), FLOAT(3.0))), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvWait', FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [LoadVar("VAR_1"), 'a0101.TK_Front'])
    AssignVar("VAR_2", add(Load32(0), INT(1)))
    STORE32(0)
    AssignVar("VAR_2", add(Load32(2), INT(1)))
    STORE32(2)
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8d65
    set_current_function("TK_Front")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Lip Synchronization Test', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (no weapon)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (with weapon)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attach local axis for testing', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Skin Check Motion', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Movement OFF in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Move ON in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachAxis', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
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
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions TK_Front

    CallFunction("TALK_BEGIN", [or1(INT(512), INT(1024)), FLOAT(4.0)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_17")

    JumpWhenFalse("Loc_3", INT(1))
    JumpWhenFalse("Loc_4", equal(LoadVar("VAR_1"), INT(0)))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste de Sincronia Labial', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (sem arma)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (com arma)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Anexar eixo local para teste', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Movimento de Checagem de Pele', INT(4)])
    JumpWhenFalse("Loc_5", Load32(8))
    CallFunction("menu_additem", [INT(0), 'Movimento DESLIGADO no teste de movimento', INT(5)])
    JUMP('Loc_6')

    Label("Loc_5")

    CallFunction("menu_additem", [INT(0), 'Movimento LIGADO no teste de movimento', INT(5)])

    Label("Loc_6")

    CallFunction("menu_set_cursor_pos", [INT(0), Load32(5)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_7", LoadResult(0))
    JUMP('Loc_3')

    Label("Loc_7")

    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", LoadVar("VAR_3"))
    STORE32(5)

    Label("Loc_4")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("MotionTestMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("MotionTestBattleMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_1"), INT(3)))
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_12")

    JumpWhenFalse("Loc_11", lowerthan(LoadVar("VAR_4"), Load32(0)))
    Command("SetAnimation", [add(INT(40001), LoadVar("VAR_4")), INT(2), 'AniAttachAxis', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_5", add(LoadVar("VAR_4"), INT(1)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_12')

    Label("Loc_11")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", INT(1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    POP(4)

    Label("Loc_10")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("SkinCheckMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_1"), INT(5)))
    AssignVar("VAR_4", subtract(INT(1), Load32(8)))
    STORE32(8)
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_1"), INT(6)))
    CallFunction("SpeechMouthTestMenu", [])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_3')

    Label("Loc_16")

    JUMP('Loc_17')

    Label("Loc_3")

    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("terminate", [INT(65534), INT(1)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x919b
    set_current_function("TK_Front2")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions TK_Front2

    CallFunction("TK_Front", [INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x91b9
    set_current_function("MotionTestMenu")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair (with desk)', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Camera: Leaning', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Camera: Normal', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-35), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(35), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage (unarmed)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair (with desk)', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 35 degrees', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 35 degrees', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right 140 degrees', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left 140 degrees', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Camera: Leaning', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Camera: Normal', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait2End', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniFall', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'landWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-35), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(35), UNDEF(0x0), FLOAT(120.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(140), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions MotionTestMenu

    JumpWhenFalse("Loc_18", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_18")

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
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
    CallFunction("menu_additem", [INT(0), 'Sentando numa cadeira (com mesa)', INT(17)])
    CallFunction("menu_additem", [INT(0), 'Queda', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 35 graus', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 35 graus', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita 140 graus', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda 140 graus', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Câmera: Inclinando', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Câmera: Normal', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(6)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_close", [INT(0)])
    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_19", or2(or2(or2(nonequal(LoadVar("VAR_4"), INT(5)), nonequal(LoadVar("VAR_4"), INT(6))), nonequal(LoadVar("VAR_4"), INT(7))), or3(or3(equal(Load32(6), INT(2)), equal(Load32(6), INT(3))), equal(Load32(6), INT(4)))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0)])
    CallFunction("chr_update", [INT(65534)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_19")

    AssignVar("VAR_6", LoadVar("VAR_5"))
    STORE32(6)
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_20", or3(LoadResult(0), equal(LoadVar("VAR_4"), INT(100))))
    AssignVar("VAR_7", INT(0))
    STORE32(5)
    AssignVar("VAR_7", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_20")

    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(65534))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_21", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_8", INT(40001))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")

    Label("Loc_21")

    JumpWhenFalse("Loc_22", INT(1))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_4"), INT(0)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvWait2End', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_4"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvWait2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_4"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvWalk', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_25", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_4"), INT(3)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvRun', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_4"), INT(4)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvDash', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', INT(12)])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_4"), INT(5)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_4"), INT(6)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(-90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_4"), INT(7)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(90), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_4"), INT(8)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_31")

    JumpWhenFalse("Loc_32", or3(equal(LoadVar("VAR_4"), INT(9)), equal(LoadVar("VAR_4"), INT(17))))
    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_109"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(500))])

    Label("Loc_109")

    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    JUMP('Loc_33')

    Label("Loc_32")

    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_33"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(500))])

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("VAR_4"), INT(10)))
    AssignVar("VAR_8", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(1)])
    AssignVar("VAR_9", LoadResult(0))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    AssignVar("VAR_9", UNDEF(0x0))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(3)])
    AssignVar("VAR_10", LoadResult(0))
    SetVarToAnotherVarValue("VAR_9", input="VAR_10")
    AssignVar("VAR_10", UNDEF(0x0))
    AssignVar("VAR_11", INT(5))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")
    CallFunction("chr_set_pos", [LoadVar("VAR_7"), LoadVar("VAR_8"), LoadVar("VAR_10"), LoadVar("VAR_9"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniFall', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(2), 'landWait', LoadVar("VAR_7"), LoadVar("VAR_10")])
    CallFunction("wait_terminate", [LoadVar("VAR_7"), INT(2)])
    POP(12)

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("VAR_4"), INT(11)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(-35), FLOAT(120.0), INT(32), INT(3)])

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("VAR_4"), INT(12)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(35), FLOAT(120.0), INT(32), INT(3)])

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("VAR_4"), INT(13)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(-140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("VAR_4"), INT(14)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(140), FLOAT(170.0), INT(32), INT(3)])

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("VAR_4"), INT(15)))

    Label("Loc_39")

    JumpWhenFalse("Loc_40", equal(LoadVar("VAR_4"), INT(16)))

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("VAR_4"), INT(17)))
    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_110"))
    AssignVar("VAR_10", INT(0))
    AssignVar("VAR_11", INT(1))
    AssignVar("VAR_12", INT(0))
    AssignVar("VAR_13", FLOAT(0.75))
    AssignVar("VAR_14", INT(0))
    AssignVar("VAR_15", INT(0))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_move_to_chr_pos", [TopVar("VAR_11"),TopVar("VAR_12"),TopVar("VAR_13"),TopVar("VAR_14"),TopVar("VAR_15"),TopVar("VAR_16"), INT(40303), add(LoadResult(0), INT(500))])

    Label("Loc_110")

    CallFunction("chr_reset_flag", [INT(40303), INT(2)])
    JUMP('Loc_42')

    Label("Loc_41")

    CallFunction("chr_set_flag", [INT(40303), INT(2)])

    Label("Loc_42")

    AssignVar("VAR_8", add(LoadVar("VAR_7"), INT(1)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_43", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_7"), add(INT(40001), Load32(0)))))
    JUMP('Loc_22')

    Label("Loc_43")

    JUMP('Loc_21')

    Label("Loc_22")

    AssignVar("VAR_8", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9e48
    set_current_function("MoveLoop")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions MoveLoop

    JumpWhenFalse("Loc_44", equal(Load32(8), INT(0)))
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_44")

    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_flag", [INT(65534), INT(4)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", multiply(LoadVar("PARAM_0"), FLOAT(7.5)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_46")

    JumpWhenFalse("Loc_45", INT(1))
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), INT(0), INT(0), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(65534), LoadVar("VAR_1"), LoadVar("PARAM_0"), INT(0), INT(128)])
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), LoadVar("VAR_1"), divide(LoadVar("VAR_1"), LoadVar("PARAM_0")), INT(0), INT(-1)])
    CallFunction("wait", [divide(LoadVar("VAR_1"), LoadVar("PARAM_0"))])
    CallFunction("chr_move_forward", [INT(65534), negative(LoadVar("VAR_1")), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(1), INT(1)])
    JUMP('Loc_46')

    Label("Loc_45")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9fdb
    set_current_function("landWait")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniLand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions landWait


    Label("Loc_48")

    JumpWhenFalse("Loc_47", greaterthan(LoadVar("PARAM_0"), INT(1)))
    CallFunction("chr_info", [LoadVar("PARAM_1"), INT(2)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("PARAM_0", input="VAR_2")
    CallFunction("wait_f", [INT(1)])
    JUMP('Loc_48')

    Label("Loc_47")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniLand', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa05b
    set_current_function("MotionTestBattleMenu")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon (fast)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Retreat with weapon', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk left with weapon', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk right with weapon', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 1', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 2', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack 3', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack charge', UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Field attack jump', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(28), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Forward roll dodge', UNDEF(0x0), INT(33), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Backflip dodge', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Use item', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), INT(41), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), INT(42), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Center_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlArmed', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDisarmShort', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkBack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkLeft', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWalkRight', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFattackCharge', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvJumpAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlBackStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlFrontStep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlBackRolling', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlItem', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MotionTestBattleMenu

    JumpWhenFalse("Loc_49", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_49")

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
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
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(7)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_6")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    JumpWhenFalse("Loc_50", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_reset_flag", [INT(65534), INT(4)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_50", or2(or2(nonequal(LoadVar("VAR_4"), INT(39)), nonequal(LoadVar("VAR_4"), INT(40))), nonequal(LoadVar("VAR_4"), INT(43))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0)])
    CallFunction("camera_lookat_chr2", [INT(65534), 'Center_Point', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_50")

    AssignVar("VAR_6", LoadVar("VAR_5"))
    STORE32(7)
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_51", or3(LoadResult(0), equal(LoadVar("VAR_4"), INT(100))))
    CallFunction("menu_close", [INT(0)])
    AssignVar("VAR_7", INT(0))
    STORE32(5)
    AssignVar("VAR_7", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_51")

    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(65534))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_52", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_8", INT(40001))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")

    Label("Loc_52")

    JumpWhenFalse("Loc_53", INT(1))
    JumpWhenFalse("Loc_54", nonequal(LoadVar("VAR_4"), INT(12)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_4"), INT(12)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_4"), INT(13)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_4"), INT(14)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_4"), INT(15)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDisarmShort', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_58")

    JumpWhenFalse("Loc_59", equal(LoadVar("VAR_4"), INT(16)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWaitAction', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_59")

    JumpWhenFalse("Loc_60", equal(LoadVar("VAR_4"), INT(17)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWalk', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_60", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_60")

    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_4"), INT(18)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWalkBack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_61")

    JumpWhenFalse("Loc_62", equal(LoadVar("VAR_4"), INT(19)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWalkLeft', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_62")

    JumpWhenFalse("Loc_63", equal(LoadVar("VAR_4"), INT(20)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlWalkRight', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_63")

    JumpWhenFalse("Loc_64", equal(LoadVar("VAR_4"), INT(21)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvFattack1', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_64")

    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_4"), INT(22)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvFattack2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_65")

    JumpWhenFalse("Loc_66", equal(LoadVar("VAR_4"), INT(23)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvFattack3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_66")

    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_4"), INT(24)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvFattackCharge', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_67")

    JumpWhenFalse("Loc_68", equal(LoadVar("VAR_4"), INT(25)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvJumpAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_68")

    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_4"), INT(26)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlBackStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_69")

    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_4"), INT(27)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlFrontStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_4"), INT(28)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_4"), INT(29)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDead', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("VAR_4"), INT(30)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("VAR_4"), INT(31)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDamageWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_74")

    JumpWhenFalse("Loc_75", equal(LoadVar("VAR_4"), INT(32)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlKnockDown', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(3), 'knockDownEndWait', LoadVar("VAR_7")])

    Label("Loc_75")

    JumpWhenFalse("Loc_76", equal(LoadVar("VAR_4"), INT(33)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_76")

    JumpWhenFalse("Loc_77", equal(LoadVar("VAR_4"), INT(34)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlBackRolling', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_4"), INT(35)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("VAR_4"), INT(36)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDamageAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("VAR_4"), INT(37)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlArts', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_80")

    JumpWhenFalse("Loc_81", equal(LoadVar("VAR_4"), INT(38)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlItem', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_81")

    JumpWhenFalse("Loc_82", equal(LoadVar("VAR_4"), INT(39)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlTurnR', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(-90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_82")

    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_4"), INT(40)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlTurnL', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_83")

    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_4"), INT(41)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlRun', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_84", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_84")

    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_4"), INT(42)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlDash', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_85", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(12.0)])

    Label("Loc_85")

    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_4"), INT(43)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniBtlStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_86")

    JumpWhenFalse("Loc_87", equal(LoadVar("VAR_4"), INT(44)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvBtlAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_87")

    AssignVar("VAR_8", add(LoadVar("VAR_7"), INT(1)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_88", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_7"), add(INT(40001), Load32(0)))))
    JUMP('Loc_53')

    Label("Loc_88")

    JUMP('Loc_52')

    Label("Loc_53")

    AssignVar("VAR_8", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb100
    set_current_function("knockDownEndWait")
    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlKnockDownEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions knockDownEndWait

    CallFunction("wait_f", [INT(100)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniBtlKnockDownEnd', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("wait_terminate", [LoadVar("PARAM_0"), INT(2)])
    Command("SetAnimation", [LoadVar("PARAM_0"), INT(2), 'AniBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb18c
    set_current_function("SkinCheckMenu")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Neck → arms → waist → legs', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck6', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Neck → arms → waist → legs', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck3', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniWeightCheck6', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWeightCheck6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions SkinCheckMenu

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Confirmação de Corpo Inteiro', INT(1)])
    CallFunction("menu_additem", [INT(0), 'CW', INT(2)])
    CallFunction("menu_additem", [INT(0), 'rotação do ombro esquerdo', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Pescoço → braços → cintura → pernas', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(800), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_89", or3(LoadResult(0), equal(LoadVar("VAR_1"), INT(100))))
    AssignVar("VAR_2", INT(0))
    STORE32(5)
    AssignVar("VAR_2", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_89")

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(65534))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_90", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_4", INT(40001))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_90")

    JumpWhenFalse("Loc_91", INT(1))
    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck2'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_92")

    JumpWhenFalse("Loc_93", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck3'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_93")

    JumpWhenFalse("Loc_94", equal(LoadVar("VAR_1"), INT(3)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck4'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_94")

    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck6'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck6', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_95")

    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_96", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_3"), add(INT(40001), Load32(0)))))
    JUMP('Loc_91')

    Label("Loc_96")

    JUMP('Loc_90')

    Label("Loc_91")

    AssignVar("VAR_4", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb4e9
    set_current_function("SpeechMouthTestMenu")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Head_Point', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6710000038146973), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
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
    JumpWhenFalse("Loc_97", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(5)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_97")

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
    JumpWhenFalse("Loc_98", LoadResult(0))
    AssignVar("VAR_5", 'Ceccheccoli Cecchecorissa Lisa Samangan')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'Sansa manganese Houman chech')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_1"))
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", LoadVar("VAR_2"))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_98")

    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_99", LoadResult(0))
    AssignVar("VAR_5", 'Patchon Bo Mooi Noi Noi Chakareta Patong Pangkoraketong')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'nora lattu ture ley loton pola pola peton puro lattu tan tan')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'Phap lak Moi Noi Noi Chakareta Patton Pangkoraket Thong')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", 'Auracco porchettino popolattanso.')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_99")

    JumpWhenFalse("Loc_100", equal(LoadVar("VAR_0"), INT(1)))
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_100")

    JumpWhenFalse("Loc_101", equal(LoadVar("VAR_0"), INT(2)))
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_101")

    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_0"), INT(3)))
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_102")

    JumpWhenFalse("Loc_103", equal(LoadVar("VAR_0"), INT(4)))
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_103")

    JumpWhenFalse("Loc_104", equal(LoadVar("VAR_0"), INT(5)))
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_104")

    JumpWhenFalse("Loc_105", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_105")

    JumpWhenFalse("Loc_106", equal(LoadVar("VAR_0"), INT(7)))
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_106")

    JumpWhenFalse("Loc_107", equal(LoadVar("VAR_0"), INT(8)))
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_107")

    JumpWhenFalse("Loc_108", equal(LoadVar("VAR_0"), INT(9)))
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_108")

    CallFunction("reset_flag", [INT(3)])
    AssignVar("VAR_5", INT(0))
    SAVERESULT(0)
    POP(20)
    Return()

    compile()

script()