from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0102",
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
	input_args  = [UNDEF(0xa), UNDEF(0xa)],
	output_args = ['', ''],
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
#original file addr: 0x6d7c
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
#original file addr: 0x6d92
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
#original file addr: 0x6da8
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
#original file addr: 0x6dc3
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
#original file addr: 0x6dde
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
#original file addr: 0x6df4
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
#original file addr: 0x6e0a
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
#original file addr: 0x6e34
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
#original file addr: 0x6e4f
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
#original file addr: 0x6e6a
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
#original file addr: 0x6e94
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
#original file addr: 0x6ebe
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
#original file addr: 0x6eed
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
#original file addr: 0x6f12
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
#original file addr: 0x6f1f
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
#original file addr: 0x6f35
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
#original file addr: 0x6f42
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
#original file addr: 0x6f59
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
#original file addr: 0x6f7e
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
#original file addr: 0x6f95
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
#original file addr: 0x6fb6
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
#original file addr: 0x6fd6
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
#original file addr: 0x6ff1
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
#original file addr: 0x702a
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
#original file addr: 0x7063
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
#original file addr: 0x708d
    set_current_function("TALK_END")
    add_struct(
	id = 28,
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
#original file addr: 0x70d6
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
#original file addr: 0x70df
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
#original file addr: 0x7104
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
#original file addr: 0x7124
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
#original file addr: 0x714e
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
#original file addr: 0x7164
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
#original file addr: 0x7176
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
#original file addr: 0x7188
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
#original file addr: 0x71a3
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
#original file addr: 0x71b5
    set_current_function("Init")
#Instructions Init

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
    AssignVar("VAR_0", INT(12))
    STORE32(7)
    AssignVar("VAR_0", INT(1))
    STORE32(8)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7221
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
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(-15), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40300), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a0102.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40300), UNDEF(0x0), 'a0102.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'a0102.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'a0102.TK_Front2', UNDEF(0x0)],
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
    CallFunction("chr_set_pos", [INT(40000), INT(-15), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40300), INT(-5), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40301), INT(5), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_pos", [INT(40302), INT(15), FLOAT(0.0), INT(-5), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a0102.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40300), 'a0102.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40301), 'a0102.TK_Front2'])
    CallFunction("chr_set_talk_event", [INT(40302), 'a0102.TK_Front2'])
    Command("Cmd_system_03", [INT(65535), INT(241), 'PutChrs'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x740d
    set_current_function("PutChrs")
    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0131_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0132_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0132_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0300', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0301', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0302_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0304', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0304_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0305_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0305_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0305', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0840', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0307_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0310', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0311', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0311_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0311_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0311_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0312', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0312_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0312_c12', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0313', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0314', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0314_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0315', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0317', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0318_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0318_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0318_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0319', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0319_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0320', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0320_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0321', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0321_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0322', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0323', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0324', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0325', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0325_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0326', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0326_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0327', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0328', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0328_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0329', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0333', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0333_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0334', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0775', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0775_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0786', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0795', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0800', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0840', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0330', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0330_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0331', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0331_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr0331_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0332', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0335', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr0336', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5124_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5124_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5124', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5300_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5300_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5310', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5310_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5311_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5311_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5311_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5312', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5312_c12', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5313', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5313_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5313_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5313_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5313_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5314', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5315', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c06', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5315_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5316', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5317_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5317_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5317_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5317_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5318_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5318_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5319_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5320', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5321', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5321_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5322', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5322_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5323_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5323_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5324', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5324_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5325', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5325_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5327', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5327_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5327_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5328', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5329', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5330', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = ['chr5401', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5431', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['', UNDEF(0x0), 'chr5490', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = ['chr5750', UNDEF(0x0)],
    )

#Instructions PutChrs

    CallFunction("putChr", ['chr0131_c10', ''])
    CallFunction("putChr", ['chr0132_c10', ''])
    CallFunction("putArrangeChr", ['chr0132_c99'])
    CallFunction("putChr", ['chr0300', ''])
    CallFunction("putChr", ['chr0301', ''])
    CallFunction("putChr", ['chr0302', ''])
    CallFunction("putArrangeChr", ['chr0302_c02'])
    CallFunction("putChr", ['chr0304', ''])
    CallFunction("putArrangeChr", ['chr0304_c00'])
    CallFunction("putChr", ['chr0305_c01', ''])
    CallFunction("putArrangeChr", ['chr0305_c00'])
    CallFunction("putArrangeChr", ['chr0305'])
    AssignVar("VAR_0", INT(3))
    STORE32(2)
    CallFunction("putArrangeChr", ['chr0840'])
    CallFunction("putChr", ['chr0307', ''])
    CallFunction("putArrangeChr", ['chr0307_c99'])
    CallFunction("putChr", ['chr0310', ''])
    CallFunction("putChr", ['chr0311', ''])
    CallFunction("putArrangeChr", ['chr0311_c00'])
    CallFunction("putArrangeChr", ['chr0311_c10'])
    CallFunction("putArrangeChr", ['chr0311_c11'])
    CallFunction("putChr", ['chr0312', ''])
    CallFunction("putArrangeChr", ['chr0312_c00'])
    CallFunction("putArrangeChr", ['chr0312_c12'])
    CallFunction("putChr", ['chr0313', ''])
    CallFunction("putChr", ['chr0314', ''])
    CallFunction("putArrangeChr", ['chr0314_c00'])
    CallFunction("putChr", ['chr0315', ''])
    CallFunction("putChr", ['chr0316', ''])
    CallFunction("putChr", ['chr0317', ''])
    CallFunction("putChr", ['chr0318', ''])
    CallFunction("putArrangeChr", ['chr0318_c00'])
    CallFunction("putArrangeChr", ['chr0318_c03'])
    CallFunction("putArrangeChr", ['chr0318_c04'])
    CallFunction("putChr", ['chr0319', ''])
    CallFunction("putArrangeChr", ['chr0319_c00'])
    CallFunction("putChr", ['chr0320', ''])
    CallFunction("putArrangeChr", ['chr0320_c00'])
    CallFunction("putChr", ['chr0321', ''])
    CallFunction("putArrangeChr", ['chr0321_c00'])
    CallFunction("putChr", ['chr0322', ''])
    CallFunction("putChr", ['chr0323', ''])
    CallFunction("putChr", ['chr0324', ''])
    CallFunction("putChr", ['chr0325', ''])
    CallFunction("putArrangeChr", ['chr0325_c00'])
    CallFunction("putChr", ['chr0326', ''])
    CallFunction("putArrangeChr", ['chr0326_c00'])
    CallFunction("putChr", ['chr0327', ''])
    CallFunction("putChr", ['chr0328', ''])
    CallFunction("putArrangeChr", ['chr0328_c00'])
    CallFunction("putChr", ['chr0329', ''])
    CallFunction("putChr", ['chr0333', ''])
    CallFunction("putArrangeChr", ['chr0333_c00'])
    CallFunction("putChr", ['chr0334', ''])
    CallFunction("putChr", ['chr0775', ''])
    CallFunction("putArrangeChr", ['chr0775_c01'])
    CallFunction("putChr", ['chr0786', ''])
    CallFunction("putChr", ['chr0785', ''])
    CallFunction("putChr", ['chr0795', ''])
    CallFunction("putChr", ['chr0800', ''])
    CallFunction("putChr", ['chr0840', ''])
    CallFunction("putChr", ['chr0330', ''])
    CallFunction("putArrangeChr", ['chr0330_c00'])
    CallFunction("putChr", ['chr0331', ''])
    CallFunction("putArrangeChr", ['chr0331_c00'])
    CallFunction("putArrangeChr", ['chr0331_c01'])
    CallFunction("putChr", ['chr0332', ''])
    CallFunction("putChr", ['chr0335', ''])
    CallFunction("putChr", ['chr0336', ''])
    CallFunction("putChr", ['chr5124_c10', ''])
    CallFunction("putArrangeChr", ['chr5124_c11'])
    CallFunction("putArrangeChr", ['chr5124'])
    CallFunction("putArrangeChr", ['chr5300_c02'])
    CallFunction("putChr", ['chr5300', ''])
    CallFunction("putArrangeChr", ['chr5300_c02'])
    CallFunction("putChr", ['chr5301_c10', ''])
    CallFunction("putArrangeChr", ['chr5301_c00'])
    CallFunction("putArrangeChr", ['chr5301'])
    CallFunction("putArrangeChr", ['chr5301_c11'])
    CallFunction("putArrangeChr", ['chr5301_c99'])
    CallFunction("putChr", ['chr5310', ''])
    CallFunction("putArrangeChr", ['chr5310_c00'])
    CallFunction("putChr", ['chr5311', ''])
    CallFunction("putArrangeChr", ['chr5311_c00'])
    CallFunction("putArrangeChr", ['chr5311_c02'])
    CallFunction("putArrangeChr", ['chr5311_c07'])
    CallFunction("putChr", ['chr5312', ''])
    CallFunction("putArrangeChr", ['chr5312_c12'])
    CallFunction("putChr", ['chr5313', ''])
    CallFunction("putArrangeChr", ['chr5313_c00'])
    CallFunction("putArrangeChr", ['chr5313_c01'])
    CallFunction("putArrangeChr", ['chr5313_c02'])
    CallFunction("putArrangeChr", ['chr5313_c03'])
    CallFunction("putChr", ['chr5314', ''])
    CallFunction("putChr", ['chr5315', ''])
    CallFunction("putArrangeChr", ['chr5315_c01'])
    CallFunction("putArrangeChr", ['chr5315_c02'])
    CallFunction("putArrangeChr", ['chr5315_c03'])
    CallFunction("putArrangeChr", ['chr5315_c04'])
    CallFunction("putArrangeChr", ['chr5315_c05'])
    CallFunction("putArrangeChr", ['chr5315_c06'])
    CallFunction("putArrangeChr", ['chr5315_c07'])
    CallFunction("putArrangeChr", ['chr5315_c15'])
    CallFunction("putChr", ['chr5316', ''])
    CallFunction("putChr", ['chr5317', ''])
    CallFunction("putArrangeChr", ['chr5317_c00'])
    CallFunction("putArrangeChr", ['chr5317_c02'])
    CallFunction("putArrangeChr", ['chr5317_c04'])
    CallFunction("putArrangeChr", ['chr5317_c05'])
    CallFunction("putChr", ['chr5318', ''])
    CallFunction("putArrangeChr", ['chr5318_c00'])
    CallFunction("putArrangeChr", ['chr5318_c02'])
    CallFunction("putChr", ['chr5319', ''])
    CallFunction("putArrangeChr", ['chr5319_c00'])
    CallFunction("putChr", ['chr5320', ''])
    CallFunction("putChr", ['chr5321', ''])
    CallFunction("putArrangeChr", ['chr5321_c00'])
    CallFunction("putChr", ['chr5322', ''])
    CallFunction("putArrangeChr", ['chr5322_c02'])
    CallFunction("putChr", ['chr5323', ''])
    CallFunction("putArrangeChr", ['chr5323_c00'])
    CallFunction("putArrangeChr", ['chr5323_c03'])
    CallFunction("putChr", ['chr5324', ''])
    CallFunction("putArrangeChr", ['chr5324_c02'])
    CallFunction("putChr", ['chr5325', ''])
    CallFunction("putArrangeChr", ['chr5325_c15'])
    CallFunction("putChr", ['chr5326', ''])
    CallFunction("putChr", ['chr5327', ''])
    CallFunction("putArrangeChr", ['chr5327_c02'])
    CallFunction("putArrangeChr", ['chr5327_c07'])
    CallFunction("putChr", ['chr5328', ''])
    CallFunction("putChr", ['chr5329', ''])
    CallFunction("putChr", ['chr5330', ''])
    CallFunction("putChr", ['chr5401_c00', ''])
    CallFunction("putArrangeChr", ['chr5401_c01'])
    CallFunction("putArrangeChr", ['chr5401_c02'])
    CallFunction("putArrangeChr", ['chr5401'])
    CallFunction("putChr", ['chr5431', ''])
    CallFunction("putChr", ['', 'chr5490'])
    CallFunction("putChr", ['chr5750', ''])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8126
    set_current_function("putChr")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0)],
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
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'g00kag08', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0102.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0)],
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
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), 'g00kag08', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0102.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

#Instructions putChr

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40001), Load32(0)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    JumpWhenFalse("Loc_2", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [LoadVar("VAR_2"), '', LoadVar("PARAM_0"), INT(1024)])
    JUMP('Loc_3')

    Label("Loc_2")

    CallFunction("chr_create", [LoadVar("VAR_2"), LoadVar("PARAM_1"), '', INT(1024)])

    Label("Loc_3")

    CallFunction("chr_create", [add(LoadVar("VAR_2"), INT(500)), 'g00isu01', '', or1(INT(2), INT(4))])
    CallFunction("chr_create", [add(LoadVar("VAR_2"), INT(600)), 'g00kag08', '', or1(INT(2), INT(4))])
    CallFunction("end_async", [])
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(Load32(3), multiply(Load32(1), FLOAT(1.5))))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", Load32(4))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("chr_set_pos", [LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0), LoadVar("VAR_4"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEvWait', FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [LoadVar("VAR_2"), 'a0102.TK_Front'])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_2"), INT(500)), LoadVar("VAR_3"), INT(0), LoadVar("VAR_4"), INT(0)])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_2"), INT(600)), LoadVar("VAR_3"), INT(0), add(LoadVar("VAR_4"), FLOAT(0.559999942779541)), INT(0)])
    AssignVar("VAR_5", add(Load32(0), INT(1)))
    STORE32(0)
    AssignVar("VAR_5", add(Load32(1), INT(1)))
    STORE32(1)
    AssignVar("VAR_5", INT(0))
    STORE32(2)
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8358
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
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0102.TK_Front', UNDEF(0x0)],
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
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0102.TK_Front', UNDEF(0x0)],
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
    CallFunction("chr_set_talk_event", [LoadVar("VAR_1"), 'a0102.TK_Front'])
    AssignVar("VAR_2", add(Load32(0), INT(1)))
    STORE32(0)
    AssignVar("VAR_2", add(Load32(2), INT(1)))
    STORE32(2)
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8488
    set_current_function("TK_Front")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Lip Synchronization Test', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (no weapon)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Motion test (with weapon)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attach local axis for testing', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Skin Check Motion', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Movement OFF in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Move ON in motion test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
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
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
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

    Label("Loc_18")

    JumpWhenFalse("Loc_4", INT(1))
    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_1"), INT(0)))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste de Sincronia Labial', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (sem arma)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento (com arma)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Anexar eixo local para teste', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Movimento de Checagem de Pele', INT(4)])
    JumpWhenFalse("Loc_6", Load32(8))
    CallFunction("menu_additem", [INT(0), 'Movimento DESLIGADO no teste de movimento', INT(5)])
    JUMP('Loc_7')

    Label("Loc_6")

    CallFunction("menu_additem", [INT(0), 'Movimento LIGADO no teste de movimento', INT(5)])

    Label("Loc_7")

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
    JumpWhenFalse("Loc_8", LoadResult(0))
    JUMP('Loc_4')

    Label("Loc_8")

    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    AssignVar("VAR_4", LoadVar("VAR_3"))
    STORE32(5)

    Label("Loc_5")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("MotionTestMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("MotionTestBattleMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_1"), INT(3)))
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_13")

    JumpWhenFalse("Loc_12", lowerthan(LoadVar("VAR_4"), Load32(0)))
    Command("SetAnimation", [add(INT(40001), LoadVar("VAR_4")), INT(2), 'AniAttachAxis', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_5", add(LoadVar("VAR_4"), INT(1)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    JUMP('Loc_13')

    Label("Loc_12")

    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    POP(4)

    Label("Loc_11")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("SkinCheckMenu", [LoadVar("PARAM_0")])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_1"), INT(5)))
    AssignVar("VAR_4", subtract(INT(1), Load32(8)))
    STORE32(8)
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_4")
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_1"), INT(6)))
    CallFunction("SpeechMouthTestMenu", [])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_4')

    Label("Loc_17")

    JUMP('Loc_18')

    Label("Loc_4")

    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8898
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
#original file addr: 0x88b6
    set_current_function("MotionTestMenu")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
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
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniFall', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniLand', UNDEF(0x0)],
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
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Sitting in a chair', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Fall', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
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
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniFall', UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniLand', UNDEF(0x0)],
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
	id = 48,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MotionTestMenu

    JumpWhenFalse("Loc_19", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("camera_lookat_chr", [INT(65534), '', FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_19")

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
    CallFunction("menu_additem", [INT(0), 'Virar à direita', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Sentando numa cadeira', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Queda', INT(8)])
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
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_20", or2(nonequal(LoadVar("VAR_4"), INT(6)), nonequal(LoadVar("VAR_4"), INT(7))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0)])
    CallFunction("camera_lookat_chr", [INT(65534), '', FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_20")

    AssignVar("VAR_6", LoadVar("VAR_5"))
    STORE32(6)
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_21", or3(LoadResult(0), equal(LoadVar("VAR_4"), INT(100))))
    AssignVar("VAR_7", INT(0))
    STORE32(5)
    AssignVar("VAR_7", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_21")

    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", INT(65534))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_22", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_8", INT(40001))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")

    Label("Loc_22")

    JumpWhenFalse("Loc_23", INT(1))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniDetachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_4"), INT(0)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvWait2End', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_4"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEvWait2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_4"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniWalk', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_26", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_4"), INT(3)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniRun', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_27", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', FLOAT(6.0)])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_4"), INT(4)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniDash', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_28", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(1), 'MoveLoop', INT(12)])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_4"), INT(5)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(90), INT(140), INT(32), INT(3)])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_4"), INT(6)))
    CallFunction("chr_turn_to", [LoadVar("VAR_7"), INT(-90), INT(140), INT(32), INT(3)])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_4"), INT(7)))
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_87"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(500))])

    Label("Loc_87")

    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_88"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_reset_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(600))])

    Label("Loc_88")

    JUMP('Loc_32')

    Label("Loc_31")

    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_89"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(500))])

    Label("Loc_89")

    AssignVar("VAR_8", CallerID())
    AssignVar("VAR_9", ReturnAddress("Loc_32"))
    AssignVar("VAR_10", INT(2))
    CallFunction("chr_info", [LoadVar("VAR_7"), INT(0)])
    CallFunctionWithoutReturnAddr("chr_set_flag", [TopVar("VAR_11"), add(LoadResult(0), INT(600))])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("VAR_4"), INT(8)))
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
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_7"), 'AniFall'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_7"), 'AniLand'])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniFall', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [LoadVar("VAR_7"), INT(2), 'landWait', LoadVar("VAR_7"), LoadVar("VAR_10")])
    CallFunction("wait_terminate", [LoadVar("VAR_7"), INT(2)])
    POP(12)

    Label("Loc_33")

    AssignVar("VAR_8", add(LoadVar("VAR_7"), INT(1)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    JumpWhenFalse("Loc_34", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_7"), add(INT(40001), Load32(0)))))
    JUMP('Loc_23')

    Label("Loc_34")

    JUMP('Loc_22')

    Label("Loc_23")

    AssignVar("VAR_8", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x91f1
    set_current_function("landWait")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniLand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions landWait

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_36")

    JumpWhenFalse("Loc_35", or2(greaterthan(LoadVar("PARAM_0"), INT(1)), lowerthan(LoadVar("VAR_2"), INT(30))))
    CallFunction("chr_info", [LoadVar("PARAM_1"), INT(2)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("PARAM_0", input="VAR_3")
    CallFunction("wait_f", [INT(1)])
    AssignVar("VAR_3", add(LoadVar("VAR_2"), INT(1)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    JUMP('Loc_36')

    Label("Loc_35")

    Command("SetAnimation", [LoadVar("PARAM_1"), INT(2), 'AniLand', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x92a0
    set_current_function("MoveLoop")
    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.25), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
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
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions MoveLoop

    JumpWhenFalse("Loc_37", equal(Load32(8), INT(0)))
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_37")

    CallFunction("wait", [FLOAT(0.25)])
    CallFunction("chr_set_flag", [INT(65534), INT(4)])
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", multiply(LoadVar("PARAM_0"), FLOAT(7.5)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_39")

    JumpWhenFalse("Loc_38", INT(1))
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), INT(0), INT(0), INT(0), INT(-1)])
    CallFunction("chr_move_forward", [INT(65534), LoadVar("VAR_1"), LoadVar("PARAM_0"), INT(0), INT(128)])
    CallFunction("camera_lookat_chr", [INT(65534), '', INT(0), FLOAT(1.0), LoadVar("VAR_1"), divide(LoadVar("VAR_1"), LoadVar("PARAM_0")), INT(0), INT(-1)])
    CallFunction("wait", [divide(LoadVar("VAR_1"), LoadVar("PARAM_0"))])
    CallFunction("chr_move_forward", [INT(65534), negative(LoadVar("VAR_1")), INT(0), INT(0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(65534), INT(1), INT(1)])
    JUMP('Loc_39')

    Label("Loc_38")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9433
    set_current_function("MotionTestBattleMenu")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Take out weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat standby', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Action while waiting for battle', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Carrying weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Inability to fight', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying medium damage', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage during casting', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts activation', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dash with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Stop running with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack with weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step back', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Step forward', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Store weapon', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDead', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlDamageWeak', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'knockDownEndWait', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnR', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlTurnL', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDash', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), 'MoveLoop', UNDEF(0x0), FLOAT(12.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlStopRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MotionTestBattleMenu

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("camera_lookat_chr", [INT(65534), '', FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_40")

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
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Sacar arma', subtract(INT(12), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Standby de combate', subtract(INT(13), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Ação enquanto espera batalha', subtract(INT(14), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Carregando arma', subtract(INT(15), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Dano', subtract(INT(16), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Incapacidade de lutar', subtract(INT(17), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Morrendo', subtract(INT(18), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Morrendo dano médio', subtract(INT(19), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Sendo arremessado', subtract(INT(20), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Conjurando', subtract(INT(21), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Dano durante conjuração', subtract(INT(22), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Ativação de Arts', subtract(INT(23), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Virar à direita com arma', subtract(INT(24), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda com arma', subtract(INT(25), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Correr com arma', subtract(INT(26), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Disparada com arma', subtract(INT(27), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Parar de correr com arma', subtract(INT(28), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Ataque com arma', subtract(INT(29), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Passo pra trás', subtract(INT(30), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Passo pra frente', subtract(INT(31), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Guardar arma', subtract(INT(32), INT(12))])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(7)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("menu_close", [INT(0)])
    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("terminate", [INT(65534), INT(1)])
    CallFunction("chr_move_forward", [INT(65534), INT(0), INT(0), INT(1), INT(0)])
    JumpWhenFalse("Loc_41", or2(or2(nonequal(LoadVar("VAR_4"), INT(28)), nonequal(LoadVar("VAR_4"), INT(24))), nonequal(LoadVar("VAR_4"), INT(25))))
    CallFunction("chr_set_pos", [INT(65534), LoadVar("VAR_1"), LoadVar("VAR_2"), LoadVar("VAR_3"), INT(0)])
    CallFunction("camera_lookat_chr", [INT(65534), '', FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.5), INT(3), INT(-1)])

    Label("Loc_41")

    AssignVar("VAR_5", LoadVar("VAR_4"))
    STORE32(7)
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_42", or3(LoadResult(0), equal(LoadVar("VAR_4"), INT(100))))
    AssignVar("VAR_6", INT(0))
    STORE32(5)
    AssignVar("VAR_6", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_42")

    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", INT(65534))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_43", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_7", INT(40001))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")

    Label("Loc_43")

    JumpWhenFalse("Loc_44", INT(1))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_45", equal(LoadVar("VAR_4"), subtract(INT(12), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniBtlArmed', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_45")

    JumpWhenFalse("Loc_46", equal(LoadVar("VAR_4"), subtract(INT(13), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_4"), subtract(INT(14), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlWaitAction', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_47")

    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_4"), subtract(INT(15), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlWalk', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_48", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_6"), INT(1), 'MoveLoop', FLOAT(1.299999713897705)])

    Label("Loc_48")

    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_4"), subtract(INT(16), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_49")

    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_4"), subtract(INT(17), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlDead', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_50")

    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_4"), subtract(INT(18), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_51")

    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_4"), subtract(INT(19), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniBtlDamageWeak', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_52")

    JumpWhenFalse("Loc_53", equal(LoadVar("VAR_4"), subtract(INT(20), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlKnockDown', INT(-1), FLOAT(1.0), INT(0)])
    Command("Cmd_system_03", [LoadVar("VAR_6"), INT(2), 'knockDownEndWait', LoadVar("VAR_6")])

    Label("Loc_53")

    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_4"), subtract(INT(21), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_54")

    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_4"), subtract(INT(22), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniBtlDamageAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_55")

    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_4"), subtract(INT(23), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlArts', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_56")

    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_4"), subtract(INT(24), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlTurnR', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [LoadVar("VAR_6"), INT(-90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_57")

    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_4"), subtract(INT(25), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlTurnL', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_turn_to", [LoadVar("VAR_6"), INT(90), INT(140), or1(INT(2), INT(32)), INT(3)])

    Label("Loc_58")

    JumpWhenFalse("Loc_59", equal(LoadVar("VAR_4"), subtract(INT(26), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlRun', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_59", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_6"), INT(1), 'MoveLoop', FLOAT(12.0)])

    Label("Loc_59")

    JumpWhenFalse("Loc_60", equal(LoadVar("VAR_4"), subtract(INT(27), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlDash', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_60", equal(LoadVar("PARAM_0"), INT(0)))
    Command("Cmd_system_03", [LoadVar("VAR_6"), INT(1), 'MoveLoop', FLOAT(12.0)])

    Label("Loc_60")

    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_4"), subtract(INT(28), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlStopRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_61")

    JumpWhenFalse("Loc_62", equal(LoadVar("VAR_4"), subtract(INT(29), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlAttack', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_62")

    JumpWhenFalse("Loc_63", equal(LoadVar("VAR_4"), subtract(INT(30), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlBackStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_63")

    JumpWhenFalse("Loc_64", equal(LoadVar("VAR_4"), subtract(INT(31), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlFrontStep', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_64")

    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_4"), subtract(INT(32), INT(12))))
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEvBtlDisarm', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_65")

    AssignVar("VAR_7", add(LoadVar("VAR_6"), INT(1)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    JumpWhenFalse("Loc_66", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_6"), add(INT(40001), Load32(0)))))
    JUMP('Loc_44')

    Label("Loc_66")

    JUMP('Loc_43')

    Label("Loc_44")

    AssignVar("VAR_7", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa182
    set_current_function("knockDownEndWait")
    add_struct(
	id = 46,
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
#original file addr: 0xa1cb
    set_current_function("SkinCheckMenu")
    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Neck → arms → waist → legs', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Whole Body Confirmation', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'CW', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'left shoulder rotation', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Neck → arms → waist → legs', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Return', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1300), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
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
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(100)])
    CallFunction("menu_open", [INT(0), INT(1300), INT(100), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_67", or3(LoadResult(0), equal(LoadVar("VAR_1"), INT(100))))
    AssignVar("VAR_2", INT(0))
    STORE32(5)
    AssignVar("VAR_2", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_67")

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(65534))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_68", equal(LoadVar("PARAM_0"), INT(1)))
    AssignVar("VAR_4", INT(40001))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")

    Label("Loc_68")

    JumpWhenFalse("Loc_69", INT(1))
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_1"), INT(1)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck2'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_70")

    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_1"), INT(2)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck3'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_71")

    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_1"), INT(3)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck4'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_72")

    JumpWhenFalse("Loc_73", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniWeightCheck6'])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniWeightCheck6', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_73")

    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_74", or3(equal(LoadVar("PARAM_0"), INT(0)), greaterthan(LoadVar("VAR_3"), add(INT(40001), Load32(0)))))
    JUMP('Loc_69')

    Label("Loc_74")

    JUMP('Loc_68')

    Label("Loc_69")

    AssignVar("VAR_4", INT(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa551
    set_current_function("SpeechMouthTestMenu")
    add_struct(
	id = 43,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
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
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'standard expression', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'real sword (as opposed to unsharpened or wooden practice weapon) (practise)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'laughter', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'shout', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'surprise', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'smile', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'wry smile', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'anguish', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'sigh', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(100), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_0#M_0><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_2#M_2><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[5]#M_4><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_6#M_6><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_E#M_8><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E_4#M_A><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[G]#M_C><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[I]#M_E><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><K>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(65534), UNDEF(0x0), '<#E[9]#M_G><KR>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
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
    JumpWhenFalse("Loc_75", or3(LoadResult(0), equal(LoadVar("VAR_0"), INT(100))))
    AssignVar("VAR_1", INT(0))
    STORE32(5)
    AssignVar("VAR_1", INT(1))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_75")

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", 'Maternity doctors go to a foreign country. The woman who gives birth without medicine after childbirth is in Miyashiro.')
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", 'When the insects are crying in the darkness, and the grass is in a sudden color in the third month of the lunar calendar')
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", "If you don't see 99, put it in the shed. If you get along well and leave this country")
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", "Two parents are ill with medical work. Don't be afraid to speak of unexpected tragedies.")
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_76", LoadResult(0))
    AssignVar("VAR_5", 'a night and a night is a good time to see people')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", 'You should treat yourself like a human being.')
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", 'Fuji foot parrot cawing')
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", 'No insects in the greens, no insects in the greens, no insects in the greens')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_76")

    CallFunction("rand", [INT(0), INT(2)])
    JumpWhenFalse("Loc_77", LoadResult(0))
    AssignVar("VAR_5", 'Sailor Liebe, my ship Seven Bend Shipscrake.')
    SetVarToAnotherVarValue("VAR_1", input="VAR_5")
    AssignVar("VAR_5", "Scotch Exposed Man, Tetsuko can't see him anyway, but he's a gei mediator and broker.")
    SetVarToAnotherVarValue("VAR_2", input="VAR_5")
    AssignVar("VAR_5", "Old Ruby fiddling with a straw. Crazy and old man's paradise with his baggage on his back.")
    SetVarToAnotherVarValue("VAR_3", input="VAR_5")
    AssignVar("VAR_5", 'Bank cards and personal seals are sliding down the slope as you return home.')
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_77")

    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_0"), INT(1)))
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_0#M_0><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_78")

    JumpWhenFalse("Loc_79", equal(LoadVar("VAR_0"), INT(2)))
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_2#M_2><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_79")

    JumpWhenFalse("Loc_80", equal(LoadVar("VAR_0"), INT(3)))
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[5]#M_4><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_80")

    JumpWhenFalse("Loc_81", equal(LoadVar("VAR_0"), INT(4)))
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_6#M_6><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_81")

    JumpWhenFalse("Loc_82", equal(LoadVar("VAR_0"), INT(5)))
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_E#M_8><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_82")

    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_0"), INT(6)))
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E_4#M_A><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_83")

    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_0"), INT(7)))
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[G]#M_C><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_84")

    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_0"), INT(8)))
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[I]#M_E><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_85")

    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_0"), INT(9)))
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><K>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(65534), '<#E[9]#M_G><KR>', LoadVar("VAR_1"), INT(10), LoadVar("VAR_2"), INT(10), LoadVar("VAR_3"), INT(10), LoadVar("VAR_4")])
    CallFunction("wait_prompt", [])

    Label("Loc_86")

    CallFunction("reset_flag", [INT(3)])
    AssignVar("VAR_5", INT(0))
    SAVERESULT(0)
    POP(20)
    Return()

    compile()

script()