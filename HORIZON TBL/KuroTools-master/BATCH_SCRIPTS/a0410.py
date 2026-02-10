from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0410",
	varin= [],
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
	name= "Reinit",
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
	name= "TK_Dummykun",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMoveCar",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMoveCarInterrupt",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "chr_load_animeclip_by_anifunc",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to_path",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(-1.0), INT(1), INT(0), FLOAT(3.0), FLOAT(0.0)],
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
	name= "chr_set_move_interrupt_callback",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_move_sensor",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_stand_type",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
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
	name= "reset_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x2878
    set_current_function("set_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_flag_range

    Command("Cmd_system_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2893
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
#original file addr: 0x28ae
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
#original file addr: 0x28d8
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
#original file addr: 0x28f3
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
#original file addr: 0x2909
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
#original file addr: 0x2929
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
#original file addr: 0x2953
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
#original file addr: 0x2978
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
#original file addr: 0x2999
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
#original file addr: 0x29b4
    set_current_function("chr_move_to_path")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(136), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_path

    Command("Cmd_characters_88", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x29ed
    set_current_function("chr_set_move_sensor")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(143), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_sensor

    Command("Cmd_characters_8F", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a2b
    set_current_function("chr_set_stand_type")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(144), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stand_type

    Command("Cmd_characters_90", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a50
    set_current_function("chr_set_move_interrupt_callback")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(189), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_interrupt_callback

    Command("Cmd_characters_BD", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2a70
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
#original file addr: 0x2a9a
    set_current_function("TALK_END")
    add_struct(
	id = 19,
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
#original file addr: 0x2ae3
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
#original file addr: 0x2aec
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
#original file addr: 0x2b11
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
#original file addr: 0x2b31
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
#original file addr: 0x2b5b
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
#original file addr: 0x2b71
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
#original file addr: 0x2b83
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
#original file addr: 0x2b95
    set_current_function("Init")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(19797), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(19797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(19797), UNDEF(0x0), 'a0410.TK_Dummykun', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("chr_create", [INT(19797), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(19797), FLOAT(0.0), FLOAT(0.0), FLOAT(6.0), FLOAT(180.0)])
    CallFunction("chr_set_talk_event", [INT(19797), 'a0410.TK_Dummykun'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2c0d
    set_current_function("Reinit")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr5401', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(28.453994750976562), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'AniEvRideBikeStop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeStop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0006', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), FLOAT(22.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(5300), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5300), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5300), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(5300), UNDEF(0x0), FLOAT(34.14399719238281), UNDEF(0x0), FLOAT(0.24500000476837158), UNDEF(0x0), FLOAT(-37.417999267578125), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(34.14399719238281), UNDEF(0x0), FLOAT(0.24500000476837158), UNDEF(0x0), FLOAT(-38.31999206542969), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20029), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20029), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20029), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20030), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20030), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20030), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20033), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20033), UNDEF(0x0), FLOAT(-35.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20033), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20034), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20034), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20034), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20035), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20035), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20035), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20041), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20041), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20041), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20042), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20042), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20042), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20045), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20045), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20045), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20046), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20046), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20046), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20048), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20048), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20048), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20049), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20049), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20049), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20050), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20050), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20050), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20052), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20052), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20052), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20053), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20053), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20053), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20054), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20054), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20054), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20056), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20056), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-45.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20056), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20058), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20058), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20058), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20062), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20062), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-75.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20062), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20063), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20063), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-75.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20063), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20064), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20064), UNDEF(0x0), FLOAT(-30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-75.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20064), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20066), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20066), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-90.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20066), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(20067), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(20067), UNDEF(0x0), FLOAT(-25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-90.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(20067), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunction("chr_create", [INT(40001), 'chr5401', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), INT(4)])
    CallFunction("chr_set_flag", [INT(40002), INT(8)])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(28.453994750976562), FLOAT(0.0), subtract(INT(15), INT(5)), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40001), 'AniEvRideBikeStop'])
    Command("SetAnimation", [INT(40001), INT(2), 'AniEvRideBikeStop', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40002), 'chr0006', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), INT(4)])
    CallFunction("chr_set_flag", [INT(40002), INT(8)])
    CallFunction("chr_set_pos", [INT(40002), FLOAT(22.0), FLOAT(0.0), INT(15), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40002), 'AniEvRideBikeWait'])
    Command("SetAnimation", [INT(40002), INT(2), 'AniEvRideBikeWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(5300), '', '', INT(0)])
    CallFunction("chr_set_flag", [INT(5300), INT(4)])
    CallFunction("chr_set_flag", [INT(5300), INT(8)])
    CallFunction("chr_set_pos", [INT(5300), FLOAT(34.14399719238281), FLOAT(0.24500000476837158), FLOAT(-37.417999267578125), FLOAT(90.0)])
    CallFunction("chr_create", [INT(115), '', '', INT(0)])
    CallFunction("chr_set_flag", [INT(115), INT(4)])
    CallFunction("chr_set_flag", [INT(115), INT(8)])
    CallFunction("chr_set_pos", [INT(115), FLOAT(34.14399719238281), FLOAT(0.24500000476837158), FLOAT(-38.31999206542969), FLOAT(90.0)])
    CallFunction("chr_create", [INT(20029), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20029), FLOAT(-20.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20029), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20030), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20030), FLOAT(-25.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20030), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20033), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20033), FLOAT(-35.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20033), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20034), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20034), FLOAT(-40.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20034), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20035), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20035), FLOAT(-45.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20035), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20041), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20041), FLOAT(-20.0), FLOAT(0.0), FLOAT(-10.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20041), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20042), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20042), FLOAT(-25.0), FLOAT(0.0), FLOAT(-10.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20042), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20045), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20045), FLOAT(-20.0), FLOAT(0.0), FLOAT(-20.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20045), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20046), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20046), FLOAT(-25.0), FLOAT(0.0), FLOAT(-20.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20046), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20048), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20048), FLOAT(-20.0), FLOAT(0.0), FLOAT(-30.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20048), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20049), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20049), FLOAT(-25.0), FLOAT(0.0), FLOAT(-30.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20049), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20050), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20050), FLOAT(-30.0), FLOAT(0.0), FLOAT(-30.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20050), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20052), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20052), FLOAT(-20.0), FLOAT(0.0), FLOAT(-45.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20052), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20053), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20053), FLOAT(-25.0), FLOAT(0.0), FLOAT(-45.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20053), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20054), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20054), FLOAT(-30.0), FLOAT(0.0), FLOAT(-45.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20054), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20056), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20056), FLOAT(-40.0), FLOAT(0.0), FLOAT(-45.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20056), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20058), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20058), FLOAT(-20.0), FLOAT(0.0), FLOAT(-60.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20058), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20062), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20062), FLOAT(-20.0), FLOAT(0.0), FLOAT(-75.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20062), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20063), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20063), FLOAT(-25.0), FLOAT(0.0), FLOAT(-75.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20063), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20064), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20064), FLOAT(-30.0), FLOAT(0.0), FLOAT(-75.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20064), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20066), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20066), FLOAT(-20.0), FLOAT(0.0), FLOAT(-90.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20066), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_create", [INT(20067), '', '', INT(0)])
    CallFunction("chr_set_pos", [INT(20067), FLOAT(-25.0), FLOAT(0.0), FLOAT(-90.0), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(20067), 'wait', FLOAT(0.5), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x39dc
    set_current_function("TK_Dummykun")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Shift to afternoon', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Shift to night', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar020: Sedan 1 (Leno)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar020b: Sedan 1 (leno) ragged yellow', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar021: Sedan 2 (Red Star)', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar022: Sedan 3 (ETWS)', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar030: sports car 1 (ETWS)', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar031: sports car (2) (Ingert)', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar040: light 1 (leno)', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar041: Light (2) (Red Star)', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar050: limousine 1 (ETWS)', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar051: Limousine (2) (Ingert)', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar052: Silverblade limousine (ETWS)', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar060: light truck (leno)', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar061: small truck (Ingert)', UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar062: medium duty truck (Red Star)', UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar064: kitchen car (leno)', UNDEF(0x0), INT(29), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar070: Jeep (Reno)', UNDEF(0x0), INT(31), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar080: conductive long-distance bus (Ingelt, long)', UNDEF(0x0), INT(34), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar081: bus in the city of guidance (Ingelt, short)', UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar082: city bus in Kangtou colors', UNDEF(0x0), INT(36), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar090: republic tanks', UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vcar100: Z1 car (Ingert)', UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32000), UNDEF(0x0), INT(32033), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32035), UNDEF(0x0), INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32081), UNDEF(0x0), INT(32082), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32120), UNDEF(0x0), INT(32134), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32140), UNDEF(0x0), INT(32160), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32165), UNDEF(0x0), INT(32180), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32185), UNDEF(0x0), INT(32198), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32200), UNDEF(0x0), INT(32215), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32220), UNDEF(0x0), INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32245), UNDEF(0x0), INT(32245), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32250), UNDEF(0x0), INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32275), UNDEF(0x0), INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32315), UNDEF(0x0), INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32335), UNDEF(0x0), INT(32354), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32360), UNDEF(0x0), INT(32378), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32385), UNDEF(0x0), INT(32404), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32410), UNDEF(0x0), INT(32485), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(32000), UNDEF(0x0), INT(32036), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a0410', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(10800), UNDEF(0x0), INT(10983), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(10000), UNDEF(0x0), INT(10067), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(10300), UNDEF(0x0), INT(10373), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(10800), UNDEF(0x0), INT(10937), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a0410', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32000), UNDEF(0x0), INT(32033), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32035), UNDEF(0x0), INT(32115), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32081), UNDEF(0x0), INT(32082), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32120), UNDEF(0x0), INT(32134), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32140), UNDEF(0x0), INT(32160), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32165), UNDEF(0x0), INT(32180), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32185), UNDEF(0x0), INT(32198), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32200), UNDEF(0x0), INT(32215), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32220), UNDEF(0x0), INT(32240), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32245), UNDEF(0x0), INT(32245), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32250), UNDEF(0x0), INT(32270), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32275), UNDEF(0x0), INT(32310), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32315), UNDEF(0x0), INT(32331), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32335), UNDEF(0x0), INT(32354), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32360), UNDEF(0x0), INT(32378), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32385), UNDEF(0x0), INT(32404), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(32410), UNDEF(0x0), INT(32485), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(32000), UNDEF(0x0), INT(32096), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a0410', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20029), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20030), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20031), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20033), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20034), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20035), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20036), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20037), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20038), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20039), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20040), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20041), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20042), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20043), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20044), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20045), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20046), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20047), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20048), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20049), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20050), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20051), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20052), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20053), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20054), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20055), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20056), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20057), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20058), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20059), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20060), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20062), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20063), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20064), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20065), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20066), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(20067), UNDEF(0x0), INT(0), UNDEF(0x0), 'TestMoveCar', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Dummykun

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Mudar para tarde', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Mudar para noite', INT(2)])
    CallFunction("menu_additem", [INT(0), 'vcar020: Sedã 1 (Leno)', INT(3)])
    CallFunction("menu_additem", [INT(0), 'vcar020b: Sedã 1 (leno) amarelo desgastado', INT(4)])
    CallFunction("menu_additem", [INT(0), 'vcar021: Sedã 2 (Red Star)', INT(6)])
    CallFunction("menu_additem", [INT(0), 'vcar022: Sedã 3 (ETWS)', INT(8)])
    CallFunction("menu_additem", [INT(0), 'vcar030: carro esporte 1 (ETWS)', INT(14)])
    CallFunction("menu_additem", [INT(0), 'vcar031: carro esporte (2) (Ingert)', INT(15)])
    CallFunction("menu_additem", [INT(0), 'vcar040: leve 1 (leno)', INT(18)])
    CallFunction("menu_additem", [INT(0), 'vcar041: Leve (2) (Red Star)', INT(19)])
    CallFunction("menu_additem", [INT(0), 'vcar050: limusine 1 (ETWS)', INT(21)])
    CallFunction("menu_additem", [INT(0), 'vcar051: Limusine (2) (Ingert)', INT(22)])
    CallFunction("menu_additem", [INT(0), 'vcar052: Limusine Silverblade (ETWS)', INT(23)])
    CallFunction("menu_additem", [INT(0), 'vcar060: caminhão leve (leno)', INT(25)])
    CallFunction("menu_additem", [INT(0), 'vcar061: caminhão pequeno (Ingert)', INT(26)])
    CallFunction("menu_additem", [INT(0), 'vcar062: caminhão médio (Red Star)', INT(27)])
    CallFunction("menu_additem", [INT(0), 'vcar064: carro de cozinha (leno)', INT(29)])
    CallFunction("menu_additem", [INT(0), 'vcar070: Jeep (Reno)', INT(31)])
    CallFunction("menu_additem", [INT(0), 'vcar080: ônibus condutivo de longa distância (Ingelt, longo)', INT(34)])
    CallFunction("menu_additem", [INT(0), 'vcar081: ônibus na cidade de orientação (Ingelt, curto)', INT(35)])
    CallFunction("menu_additem", [INT(0), 'vcar082: ônibus da cidade nas cores de Kangtou', INT(36)])
    CallFunction("menu_additem", [INT(0), 'vcar090: tanques da república', INT(38)])
    CallFunction("menu_additem", [INT(0), 'vcar100: carro Z1 (Ingert)', INT(39)])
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
    JumpWhenTrue("Loc_9", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_10", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_11", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_12", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_13", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_14", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_15", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_16", equal(LoadResult(0), INT(13)))
    JumpWhenTrue("Loc_17", equal(LoadResult(0), INT(14)))
    JumpWhenTrue("Loc_18", equal(LoadResult(0), INT(15)))
    JumpWhenTrue("Loc_19", equal(LoadResult(0), INT(16)))
    JumpWhenTrue("Loc_20", equal(LoadResult(0), INT(17)))
    JumpWhenTrue("Loc_21", equal(LoadResult(0), INT(18)))
    JumpWhenTrue("Loc_22", equal(LoadResult(0), INT(19)))
    JumpWhenTrue("Loc_23", equal(LoadResult(0), INT(20)))
    JumpWhenTrue("Loc_24", equal(LoadResult(0), INT(21)))
    JumpWhenTrue("Loc_25", equal(LoadResult(0), INT(22)))
    JumpWhenTrue("Loc_26", equal(LoadResult(0), INT(23)))
    JumpWhenTrue("Loc_27", equal(LoadResult(0), INT(24)))
    JumpWhenTrue("Loc_28", equal(LoadResult(0), INT(25)))
    JumpWhenTrue("Loc_29", equal(LoadResult(0), INT(26)))
    JumpWhenTrue("Loc_30", equal(LoadResult(0), INT(27)))
    JumpWhenTrue("Loc_31", equal(LoadResult(0), INT(28)))
    JumpWhenTrue("Loc_32", equal(LoadResult(0), INT(29)))
    JumpWhenTrue("Loc_33", equal(LoadResult(0), INT(30)))
    JumpWhenTrue("Loc_34", equal(LoadResult(0), INT(31)))
    JumpWhenTrue("Loc_35", equal(LoadResult(0), INT(32)))
    JumpWhenTrue("Loc_36", equal(LoadResult(0), INT(33)))
    JumpWhenTrue("Loc_37", equal(LoadResult(0), INT(34)))
    JumpWhenTrue("Loc_38", equal(LoadResult(0), INT(35)))
    JumpWhenTrue("Loc_39", equal(LoadResult(0), INT(36)))
    JumpWhenTrue("Loc_40", equal(LoadResult(0), INT(37)))
    JumpWhenTrue("Loc_41", equal(LoadResult(0), INT(38)))
    JumpWhenTrue("Loc_42", equal(LoadResult(0), INT(39)))
    JUMP('Loc_2')

    Label("Loc_3")

    CallFunction("reset_flag_range", [INT(32000), INT(32033)])
    CallFunction("reset_flag_range", [INT(32035), INT(32115)])
    CallFunction("reset_flag_range", [INT(32081), INT(32082)])
    CallFunction("reset_flag_range", [INT(32120), INT(32134)])
    CallFunction("reset_flag_range", [INT(32140), INT(32160)])
    CallFunction("reset_flag_range", [INT(32165), INT(32180)])
    CallFunction("reset_flag_range", [INT(32185), INT(32198)])
    CallFunction("reset_flag_range", [INT(32200), INT(32215)])
    CallFunction("reset_flag_range", [INT(32220), INT(32240)])
    CallFunction("reset_flag_range", [INT(32245), INT(32245)])
    CallFunction("reset_flag_range", [INT(32250), INT(32270)])
    CallFunction("reset_flag_range", [INT(32275), INT(32310)])
    CallFunction("reset_flag_range", [INT(32315), INT(32331)])
    CallFunction("reset_flag_range", [INT(32335), INT(32354)])
    CallFunction("reset_flag_range", [INT(32360), INT(32378)])
    CallFunction("reset_flag_range", [INT(32385), INT(32404)])
    CallFunction("reset_flag_range", [INT(32410), INT(32485)])
    CallFunction("set_flag_range", [INT(32000), INT(32036)])
    CallFunction("TALK_END", [])
    Command("Cmd_map_00", ['a0410'])
    JUMP('Loc_2')

    Label("Loc_4")

    CallFunction("reset_flag_range", [INT(10800), INT(10983)])
    CallFunction("set_flag_range", [INT(10000), INT(10067)])
    CallFunction("set_flag_range", [INT(10300), INT(10373)])
    CallFunction("set_flag_range", [INT(10800), INT(10937)])
    CallFunction("TALK_END", [])
    Command("Cmd_map_00", ['a0410'])
    JUMP('Loc_2')

    Label("Loc_5")

    CallFunction("reset_flag_range", [INT(32000), INT(32033)])
    CallFunction("reset_flag_range", [INT(32035), INT(32115)])
    CallFunction("reset_flag_range", [INT(32081), INT(32082)])
    CallFunction("reset_flag_range", [INT(32120), INT(32134)])
    CallFunction("reset_flag_range", [INT(32140), INT(32160)])
    CallFunction("reset_flag_range", [INT(32165), INT(32180)])
    CallFunction("reset_flag_range", [INT(32185), INT(32198)])
    CallFunction("reset_flag_range", [INT(32200), INT(32215)])
    CallFunction("reset_flag_range", [INT(32220), INT(32240)])
    CallFunction("reset_flag_range", [INT(32245), INT(32245)])
    CallFunction("reset_flag_range", [INT(32250), INT(32270)])
    CallFunction("reset_flag_range", [INT(32275), INT(32310)])
    CallFunction("reset_flag_range", [INT(32315), INT(32331)])
    CallFunction("reset_flag_range", [INT(32335), INT(32354)])
    CallFunction("reset_flag_range", [INT(32360), INT(32378)])
    CallFunction("reset_flag_range", [INT(32385), INT(32404)])
    CallFunction("reset_flag_range", [INT(32410), INT(32485)])
    CallFunction("set_flag_range", [INT(32000), INT(32096)])
    CallFunction("TALK_END", [])
    Command("Cmd_map_00", ['a0410'])
    JUMP('Loc_2')

    Label("Loc_6")

    Command("Cmd_system_03", [INT(20029), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_7")

    Command("Cmd_system_03", [INT(20030), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_8")

    Command("Cmd_system_03", [INT(20031), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_9")

    Command("Cmd_system_03", [INT(20033), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_10")

    Command("Cmd_system_03", [INT(20034), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_11")

    Command("Cmd_system_03", [INT(20035), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_12")

    Command("Cmd_system_03", [INT(20036), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_13")

    Command("Cmd_system_03", [INT(20037), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_14")

    Command("Cmd_system_03", [INT(20038), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_15")

    Command("Cmd_system_03", [INT(20039), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_16")

    Command("Cmd_system_03", [INT(20040), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_17")

    Command("Cmd_system_03", [INT(20041), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_18")

    Command("Cmd_system_03", [INT(20042), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_19")

    Command("Cmd_system_03", [INT(20043), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_20")

    Command("Cmd_system_03", [INT(20044), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_21")

    Command("Cmd_system_03", [INT(20045), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_22")

    Command("Cmd_system_03", [INT(20046), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_23")

    Command("Cmd_system_03", [INT(20047), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_24")

    Command("Cmd_system_03", [INT(20048), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_25")

    Command("Cmd_system_03", [INT(20049), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_26")

    Command("Cmd_system_03", [INT(20050), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_27")

    Command("Cmd_system_03", [INT(20051), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_28")

    Command("Cmd_system_03", [INT(20052), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_29")

    Command("Cmd_system_03", [INT(20053), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_30")

    Command("Cmd_system_03", [INT(20054), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_31")

    Command("Cmd_system_03", [INT(20055), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_32")

    Command("Cmd_system_03", [INT(20056), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_33")

    Command("Cmd_system_03", [INT(20057), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_34")

    Command("Cmd_system_03", [INT(20058), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_35")

    Command("Cmd_system_03", [INT(20059), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_36")

    Command("Cmd_system_03", [INT(20060), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_37")

    Command("Cmd_system_03", [INT(20062), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_38")

    Command("Cmd_system_03", [INT(20063), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_39")

    Command("Cmd_system_03", [INT(20064), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_40")

    Command("Cmd_system_03", [INT(20065), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_41")

    Command("Cmd_system_03", [INT(20066), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_42")

    Command("Cmd_system_03", [INT(20067), INT(0), 'TestMoveCar'])
    JUMP('Loc_2')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x48b5
    set_current_function("TestMoveCar")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'Path', UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), 'map.TestMoveCarInterrupt', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions TestMoveCar

    CallFunction("chr_set_flag", [INT(65534), INT(8)])
    CallFunction("chr_set_stand_type", [INT(65534), INT(1), FLOAT(1.6999998092651367), INT(3)])

    Label("Loc_44")

    JumpWhenFalse("Loc_43", INT(1))
    CallFunction("chr_move_to_path", [INT(65534), 'Path', INT(20), FLOAT(0.0), INT(1), INT(32), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("chr_set_move_sensor", [INT(65534), FLOAT(0.0), FLOAT(1.0), FLOAT(6.0), FLOAT(3.0), FLOAT(8.0), FLOAT(0.5), FLOAT(0.5), FLOAT(2.0)])
    CallFunction("chr_set_move_interrupt_callback", [INT(65534), 'map.TestMoveCarInterrupt', ''])
    CallFunction("chr_set_move_easing", [INT(65534), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_wait_move", [INT(65534)])
    JUMP('Loc_44')

    Label("Loc_43")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x49eb
    set_current_function("TestMoveCarInterrupt")
#Instructions TestMoveCarInterrupt

    AssignVar("VAR_0", '危ないよ！')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()