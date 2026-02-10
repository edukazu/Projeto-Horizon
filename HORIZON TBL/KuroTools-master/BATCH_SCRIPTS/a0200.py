from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0200",
	varin= [['lastMenuSel', UNDEF(0x0)],['lastMotSel', UNDEF(0x0)],['lastBtlMotSel', UNDEF(0x0)],['monNum', UNDEF(0x0)],['monSkip', UNDEF(0x0)]],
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
	name= "MotionFront",
	input_args  = [],
	output_args = [],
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
	name= "PutMonsters",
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
	name= "TKFront",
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
	name= "chr_create",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', '', INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_replace_material",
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
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "putMonster",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x364c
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
#original file addr: 0x3676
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
#original file addr: 0x3691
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
#original file addr: 0x36ac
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
#original file addr: 0x36d6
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
#original file addr: 0x36ec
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
#original file addr: 0x36f9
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
#original file addr: 0x371e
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
#original file addr: 0x3743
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
#original file addr: 0x375e
    set_current_function("chr_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(142), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_replace_material

    Command("Cmd_characters_8E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3779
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
#original file addr: 0x37a3
    set_current_function("TALK_END")
    add_struct(
	id = 18,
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
#original file addr: 0x37ec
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
#original file addr: 0x37f5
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
#original file addr: 0x381a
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
#original file addr: 0x383a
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
#original file addr: 0x3864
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
#original file addr: 0x387a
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
#original file addr: 0x388c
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
#original file addr: 0x389e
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
#original file addr: 0x38b9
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
#original file addr: 0x38cb
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", INT(0))
    STORE32(3)
    AssignVar("VAR_0", INT(0))
    STORE32(4)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x38ea
    set_current_function("Reinit")
    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(-56), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a0200.TKFront', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'PutMonsters', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'モンスター部屋1です')
    POP2(1)
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(20), FLOAT(0.0), INT(-56), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a0200.TKFront'])
    Command("Cmd_system_03", [INT(65535), INT(241), 'PutMonsters'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3991
    set_current_function("PutMonsters")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0000', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0000_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0000_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0001', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0001_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0001_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0002', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0002_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0002_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0002_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0003', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0003_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0004', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0004_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0004_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0005', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0005_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0005_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0005_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0006', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0006_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0006_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0006_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0007', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0007_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0007_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0009', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0009_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0009_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0009_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0010', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0010_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0010_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0011', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0011_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0011_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0012', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0012_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0012_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0012_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0019', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0019_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0020', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0020_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0020_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c04', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c05', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c06', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c07', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c19', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c11', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c12', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c13', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c14', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c15', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c16', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0021_c18', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniResetStealth', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0022', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0022_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0022_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0023', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0023_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0023_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0025', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0025_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0025_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0026', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0026_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0026_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0026_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0026_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0027', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0027_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0027_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0028', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0028_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0028_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0029', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0029_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0030', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0030_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0030_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0031', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0031_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0031_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0032', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0032_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0034', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0034_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0036', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0036_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0037', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0037_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0038', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0040', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0040_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0041', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0041_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0042', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0042_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0045', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0046', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0046_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0046_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0050', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0051', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0051_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0051_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0052', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0053', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['rob0002_c01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0100', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0100_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0101', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0102', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0103', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0103_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0104', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0105', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0106', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0107', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0108', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0110', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0111', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0112', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0130', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0131', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0131_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0132', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0133', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0133_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0134', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0134_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0134_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0134_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0135', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0135_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0135_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0136', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0136_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0137', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0137_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0138', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0138_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0139', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0139_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0139_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0140', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0141', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0142', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0142_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0143', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0144', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0144_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0145', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon0146', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1103', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1104', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1105', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1106', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1107', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon2018', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1117', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1119', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = ['mon1118', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions PutMonsters

    CallFunction("putMonster", ['mon0000', INT(0)])
    CallFunction("putMonster", ['mon0000_c00', INT(0)])
    CallFunction("putMonster", ['mon0000_c01', INT(0)])
    CallFunction("putMonster", ['mon0001', INT(0)])
    CallFunction("putMonster", ['mon0001_c00', INT(0)])
    CallFunction("putMonster", ['mon0001_c01', INT(0)])
    CallFunction("putMonster", ['mon0002', INT(0)])
    CallFunction("putMonster", ['mon0002_c00', INT(0)])
    CallFunction("putMonster", ['mon0002_c01', INT(0)])
    CallFunction("putMonster", ['mon0002_c10', INT(0)])
    CallFunction("putMonster", ['mon0003', INT(0)])
    CallFunction("putMonster", ['mon0003_c00', INT(0)])
    CallFunction("putMonster", ['mon0004', INT(0)])
    CallFunction("putMonster", ['mon0004_c00', INT(0)])
    CallFunction("putMonster", ['mon0004_c01', INT(0)])
    CallFunction("putMonster", ['mon0005', INT(0)])
    CallFunction("putMonster", ['mon0005_c00', INT(0)])
    CallFunction("putMonster", ['mon0005_c01', INT(0)])
    CallFunction("putMonster", ['mon0005_c02', INT(0)])
    CallFunction("putMonster", ['mon0006', INT(0)])
    CallFunction("putMonster", ['mon0006_c00', INT(0)])
    CallFunction("putMonster", ['mon0006_c10', INT(0)])
    CallFunction("putMonster", ['mon0006_c11', INT(0)])
    CallFunction("putMonster", ['mon0007', INT(0)])
    CallFunction("putMonster", ['mon0007_c00', INT(0)])
    CallFunction("putMonster", ['mon0007_c01', INT(0)])
    CallFunction("putMonster", ['mon0009', INT(0)])
    CallFunction("putMonster", ['mon0009_c00', INT(0)])
    CallFunction("putMonster", ['mon0009_c01', INT(0)])
    CallFunction("putMonster", ['mon0009_c10', INT(0)])
    CallFunction("putMonster", ['mon0010', INT(0)])
    CallFunction("putMonster", ['mon0010_c00', INT(0)])
    CallFunction("putMonster", ['mon0010_c01', INT(0)])
    CallFunction("putMonster", ['mon0011', INT(0)])
    CallFunction("putMonster", ['mon0011_c00', INT(0)])
    CallFunction("putMonster", ['mon0011_c01', INT(0)])
    CallFunction("putMonster", ['mon0012', INT(0)])
    CallFunction("putMonster", ['mon0012_c00', INT(0)])
    CallFunction("putMonster", ['mon0012_c01', INT(0)])
    CallFunction("putMonster", ['mon0012_c10', INT(0)])
    CallFunction("putMonster", ['mon0019', INT(0)])
    CallFunction("putMonster", ['mon0019_c00', INT(0)])
    CallFunction("putMonster", ['mon0020', INT(0)])
    CallFunction("putMonster", ['mon0020_c00', INT(0)])
    CallFunction("putMonster", ['mon0020_c01', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("putMonster", ['mon0021', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c01', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c02', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c03', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c04', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c05', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c06', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c07', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c19', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c11', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c12', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c13', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c14', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c15', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c16', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c17', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0021_c18', INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniResetStealth', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("putMonster", ['mon0022', INT(0)])
    CallFunction("putMonster", ['mon0022_c10', INT(0)])
    CallFunction("putMonster", ['mon0022_c11', INT(0)])
    CallFunction("putMonster", ['mon0023', INT(0)])
    CallFunction("putMonster", ['mon0023_c00', INT(0)])
    CallFunction("putMonster", ['mon0023_c01', INT(0)])
    CallFunction("putMonster", ['mon0025', INT(0)])
    CallFunction("putMonster", ['mon0025_c00', INT(0)])
    CallFunction("putMonster", ['mon0025_c01', INT(0)])
    CallFunction("putMonster", ['mon0026', INT(0)])
    CallFunction("putMonster", ['mon0026_c00', INT(0)])
    CallFunction("putMonster", ['mon0026_c01', INT(0)])
    CallFunction("putMonster", ['mon0026_c02', INT(0)])
    CallFunction("putMonster", ['mon0026_c03', INT(0)])
    CallFunction("putMonster", ['mon0027', INT(0)])
    CallFunction("putMonster", ['mon0027_c00', INT(0)])
    CallFunction("putMonster", ['mon0027_c01', INT(0)])
    CallFunction("putMonster", ['mon0028', INT(0)])
    CallFunction("putMonster", ['mon0028_c00', INT(0)])
    CallFunction("putMonster", ['mon0028_c02', INT(0)])
    CallFunction("putMonster", ['mon0029', INT(0)])
    CallFunction("putMonster", ['mon0029_c00', INT(0)])
    CallFunction("putMonster", ['mon0030', INT(0)])
    CallFunction("putMonster", ['mon0030_c00', INT(0)])
    CallFunction("putMonster", ['mon0030_c01', INT(0)])
    CallFunction("putMonster", ['mon0031', INT(0)])
    CallFunction("putMonster", ['mon0031_c00', INT(0)])
    CallFunction("putMonster", ['mon0031_c01', INT(0)])
    CallFunction("putMonster", ['mon0032', INT(0)])
    CallFunction("putMonster", ['mon0032_c00', INT(0)])
    CallFunction("putMonster", ['mon0034', INT(0)])
    CallFunction("putMonster", ['mon0034_c00', INT(0)])
    CallFunction("putMonster", ['mon0036', INT(0)])
    CallFunction("putMonster", ['mon0036_c10', INT(0)])
    CallFunction("putMonster", ['mon0037', INT(0)])
    CallFunction("putMonster", ['mon0037_c00', INT(0)])
    CallFunction("putMonster", ['mon0038', INT(0)])
    CallFunction("putMonster", ['mon0040', INT(0)])
    CallFunction("putMonster", ['mon0040_c00', INT(0)])
    CallFunction("putMonster", ['mon0041', INT(0)])
    CallFunction("putMonster", ['mon0041_c00', INT(0)])
    CallFunction("putMonster", ['mon0042', INT(0)])
    CallFunction("putMonster", ['mon0042_c00', INT(0)])
    CallFunction("putMonster", ['mon0045', INT(0)])
    CallFunction("putMonster", ['mon0046', INT(0)])
    CallFunction("putMonster", ['mon0046_c00', INT(0)])
    CallFunction("putMonster", ['mon0046_c01', INT(0)])
    CallFunction("putMonster", ['mon0050', INT(0)])
    CallFunction("putMonster", ['mon0051', INT(0)])
    CallFunction("putMonster", ['mon0051_c00', INT(0)])
    CallFunction("putMonster", ['mon0051_c01', INT(0)])
    CallFunction("putMonster", ['mon0052', INT(0)])
    CallFunction("putMonster", ['mon0053', INT(0)])
    CallFunction("putMonster", ['rob0002_c01', INT(1)])
    CallFunction("putMonster", ['mon0100', INT(0)])
    CallFunction("putMonster", ['mon0100_c00', INT(0)])
    CallFunction("putMonster", ['mon0101', INT(0)])
    CallFunction("putMonster", ['mon0102', INT(0)])
    CallFunction("putMonster", ['mon0103', INT(0)])
    CallFunction("putMonster", ['mon0103_c00', INT(0)])
    CallFunction("putMonster", ['mon0104', INT(0)])
    CallFunction("putMonster", ['mon0105', INT(0)])
    CallFunction("putMonster", ['mon0106', INT(0)])
    CallFunction("putMonster", ['mon0107', INT(0)])
    CallFunction("putMonster", ['mon0108', INT(0)])
    CallFunction("putMonster", ['mon0110', INT(0)])
    CallFunction("putMonster", ['mon0111', INT(0)])
    CallFunction("putMonster", ['mon0112', INT(0)])
    CallFunction("putMonster", ['mon0130', INT(0)])
    CallFunction("putMonster", ['mon0131', INT(0)])
    CallFunction("putMonster", ['mon0131_c00', INT(0)])
    CallFunction("putMonster", ['mon0132', INT(0)])
    CallFunction("putMonster", ['mon0133', INT(0)])
    CallFunction("putMonster", ['mon0133_c10', INT(0)])
    CallFunction("putMonster", ['mon0134', INT(0)])
    CallFunction("putMonster", ['mon0134_c00', INT(0)])
    CallFunction("putMonster", ['mon0134_c01', INT(0)])
    CallFunction("putMonster", ['mon0134_c10', INT(0)])
    CallFunction("putMonster", ['mon0135', INT(0)])
    CallFunction("putMonster", ['mon0135_c00', INT(0)])
    CallFunction("putMonster", ['mon0135_c02', INT(0)])
    CallFunction("putMonster", ['mon0136', INT(0)])
    CallFunction("putMonster", ['mon0136_c00', INT(0)])
    CallFunction("putMonster", ['mon0137', INT(0)])
    CallFunction("putMonster", ['mon0137_c11', INT(0)])
    CallFunction("putMonster", ['mon0138', INT(0)])
    CallFunction("putMonster", ['mon0138_c00', INT(0)])
    CallFunction("putMonster", ['mon0139', INT(0)])
    CallFunction("putMonster", ['mon0139_c00', INT(0)])
    CallFunction("putMonster", ['mon0139_c01', INT(0)])
    CallFunction("putMonster", ['mon0140', INT(0)])
    CallFunction("putMonster", ['mon0141', INT(0)])
    CallFunction("putMonster", ['mon0142', INT(0)])
    CallFunction("putMonster", ['mon0142_c01', INT(0)])
    CallFunction("putMonster", ['mon0143', INT(0)])
    CallFunction("putMonster", ['mon0144', INT(0)])
    CallFunction("putMonster", ['mon0144_c00', INT(0)])
    CallFunction("putMonster", ['mon0145', INT(0)])
    CallFunction("putMonster", ['mon0146', INT(0)])
    CallFunction("putMonster", ['mon1103', INT(2)])
    CallFunction("putMonster", ['mon1104', INT(2)])
    CallFunction("putMonster", ['mon1105', INT(2)])
    CallFunction("putMonster", ['mon1106', INT(2)])
    CallFunction("putMonster", ['mon1107', INT(2)])
    CallFunction("putMonster", ['mon2018', INT(25)])
    CallFunction("putMonster", ['mon1117', INT(4)])
    CallFunction("putMonster", ['mon1119', INT(4)])
    CallFunction("putMonster", ['mon1118', INT(3)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x4ec0
    set_current_function("putMonster")
    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0200.MotionFront', UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'a0200.MotionFront', UNDEF(0x0)],
    )

#Instructions putMonster

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40007), Load32(3)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_2"), '', LoadVar("PARAM_1"), INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(256)])
    CallFunction("chr_set_flag", [LoadVar("VAR_2"), or1(INT(512), INT(1024))])
    AssignVar("VAR_3", add(Load32(4), LoadVar("PARAM_0")))
    STORE32(4)
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(16))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("chr_set_pos", [LoadVar("VAR_2"), subtract(INT(20), multiply(modulo(add(Load32(3), Load32(4)), LoadVar("VAR_3")), INT(5))), INT(0), add(INT(-50), multiply(divide(add(Load32(3), Load32(4)), LoadVar("VAR_3")), INT(10))), INT(180)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniBtlWait', FLOAT(0.0)])
    CallFunction("chr_set_talk_event", [LoadVar("VAR_2"), 'a0200.MotionFront'])
    AssignVar("VAR_4", add(Load32(3), INT(1)))
    STORE32(3)
    AssignVar("VAR_4", LoadVar("VAR_2"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x502c
    set_current_function("TKFront")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'motion test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attach local axis for testing', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Freeze', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'stealth camouflage', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), 'AniAttachAxisMons', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TKFront

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_12")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'teste de movimento', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Anexar eixo local para teste', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Congelar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'camuflagem furtiva', INT(3)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(0)])
    CallFunction("menu_open", [INT(0), INT(800), INT(400), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    JUMP('Loc_2')

    Label("Loc_3")

    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", LoadVar("VAR_1"))
    STORE32(0)
    JumpWhenFalse("Loc_4", equal(LoadVar("VAR_0"), INT(0)))
    CallFunction("MotionTestMenu", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_4")

    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(1)))

    Label("Loc_6")

    JumpWhenFalse("Loc_5", lowerthan(LoadVar("VAR_3"), Load32(3)))
    Command("SetAnimation", [add(INT(40007), LoadVar("VAR_3")), INT(2), 'AniAttachAxisMons', INT(-1), FLOAT(1.0), INT(0)])
    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_6')

    Label("Loc_5")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(2)))

    Label("Loc_8")

    JumpWhenFalse("Loc_7", lowerthan(LoadVar("VAR_3"), Load32(3)))
    CallFunction("chr_replace_material", [add(INT(40007), LoadVar("VAR_3")), INT(1)])
    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_8')

    Label("Loc_7")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(3)))

    Label("Loc_10")

    JumpWhenFalse("Loc_9", lowerthan(LoadVar("VAR_3"), Load32(3)))
    CallFunction("chr_set_stealth", [add(INT(40007), LoadVar("VAR_3")), FLOAT(0.5), FLOAT(0.0), INT(0)])
    AssignVar("VAR_4", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    JUMP('Loc_10')

    Label("Loc_9")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_2"), INT(0)))
    POP(8)
    JUMP('Loc_2')

    Label("Loc_11")

    POP(8)
    JUMP('Loc_12')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x5389
    set_current_function("MotionFront")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions MotionFront

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("MotionTestMenu", [INT(1)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x53d1
    set_current_function("MotionTestMenu")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby Action', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Getting up after being blown away', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Near-death damage', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End of dying', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting damage', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 1', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 2', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 3', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 4', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 5', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 6', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 7', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 8', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 9', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakStart', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAriaDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack5', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack7', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack8', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack9', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Standby Action', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Walk', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Run', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn right', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn left', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Damage', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Being blown away', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Getting up after being blown away', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dying', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Near-death damage', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End of dying', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Casting damage', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Arts', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 1', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 2', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 3', UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 4', UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 5', UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 6', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 7', UNDEF(0x0), INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 8', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Attack 9', UNDEF(0x0), INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cancel', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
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
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlRun', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(140), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniBtlKnockDown', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlKnockDownEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakStart', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlWeakEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAria', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAriaDamage', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlArts', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack1', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack2', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack3', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack4', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack5', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack6', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack7', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack8', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlAttack9', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions MotionTestMenu

    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Standby', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Ação de Standby', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Andar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Rodar', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Virar à direita', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Virar à esquerda', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Dano', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Sendo arremessado', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Levantando depois de ser arremessado', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Morrendo', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Dano de quase morte', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Fim da morte', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Conjurando', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Dano conjurando', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Arts', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Ataque 1', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Ataque 2', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Ataque 3', INT(17)])
    CallFunction("menu_additem", [INT(0), 'Ataque 4', INT(18)])
    CallFunction("menu_additem", [INT(0), 'Ataque 5', INT(19)])
    CallFunction("menu_additem", [INT(0), 'Ataque 6', INT(20)])
    CallFunction("menu_additem", [INT(0), 'Ataque 7', INT(21)])
    CallFunction("menu_additem", [INT(0), 'Ataque 8', INT(22)])
    CallFunction("menu_additem", [INT(0), 'Ataque 9', INT(23)])
    CallFunction("menu_additem", [INT(0), 'Cancelar', INT(100)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(1)])
    CallFunction("menu_open", [INT(0), INT(800), INT(10), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    CallFunction("menu_get_cursor_pos", [INT(0)])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_13", LoadResult(0))
    AssignVar("VAR_3", INT(1))
    SAVERESULT(0)
    Return()

    Label("Loc_13")

    AssignVar("VAR_3", LoadVar("VAR_2"))
    STORE32(1)
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")

    Label("Loc_40")

    JumpWhenFalse("Loc_14", lowerthan(LoadVar("VAR_3"), Load32(3)))
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", add(INT(40007), LoadVar("VAR_3")))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    JumpWhenFalse("Loc_15", nonequal(LoadVar("PARAM_0"), INT(0)))
    AssignVar("VAR_6", INT(65534))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", Load32(3))
    SetVarToAnotherVarValue("VAR_3", input="VAR_6")

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_1"), INT(0)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_1"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWaitAction', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_1"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWalk', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_1"), INT(3)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlRun', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_1"), INT(4)))
    CallFunction("chr_turn_to", [LoadVar("VAR_5"), INT(90), INT(140), INT(32), INT(3)])

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("VAR_1"), INT(5)))
    CallFunction("chr_turn_to", [LoadVar("VAR_5"), INT(-90), INT(140), INT(32), INT(3)])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("VAR_1"), INT(6)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_1"), INT(7)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniBtlKnockDown', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_1"), INT(8)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlKnockDownEnd', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_1"), INT(9)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWeakStart', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_1"), INT(10)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWeakDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_1"), INT(11)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlWeakEnd', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_1"), INT(12)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAria', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_1"), INT(13)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAriaDamage', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_1"), INT(14)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlArts', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_1"), INT(15)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack1', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_31")

    JumpWhenFalse("Loc_32", equal(LoadVar("VAR_1"), INT(16)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack2', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("VAR_1"), INT(17)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack3', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("VAR_1"), INT(18)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack4', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_34")

    JumpWhenFalse("Loc_35", equal(LoadVar("VAR_1"), INT(19)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack5', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_35")

    JumpWhenFalse("Loc_36", equal(LoadVar("VAR_1"), INT(20)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack6', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_36")

    JumpWhenFalse("Loc_37", equal(LoadVar("VAR_1"), INT(21)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack7', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_37")

    JumpWhenFalse("Loc_38", equal(LoadVar("VAR_1"), INT(22)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack8', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_38")

    JumpWhenFalse("Loc_39", equal(LoadVar("VAR_1"), INT(23)))
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEvBtlAttack9', INT(-1), FLOAT(1.0), INT(0)])

    Label("Loc_39")

    AssignVar("VAR_6", add(LoadVar("VAR_3"), INT(1)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_6")
    POP(4)
    JUMP('Loc_40')

    Label("Loc_14")

    AssignVar("VAR_5", INT(0))
    SAVERESULT(0)
    Return()

    compile()

script()