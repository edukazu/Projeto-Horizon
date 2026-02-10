from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d0290",
	varin= [],
	varout= [],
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
	name= "FD_BTL_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_02_01_END",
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
	name= "btl_start",
	input_args  = [UNDEF(0x2), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "flag",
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

#-------------------------
#original file addr: 0x608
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
#original file addr: 0x61a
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
#original file addr: 0x630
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
#original file addr: 0x650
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
#original file addr: 0x66f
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
#original file addr: 0x696
    set_current_function("EVENT_END_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEndBattleStart', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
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
#original file addr: 0x6f7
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
#original file addr: 0x70f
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
#original file addr: 0x72a
    set_current_function("Init")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(600), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_0', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(601), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_1', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(602), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_2', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(603), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_3', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(604), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_4', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(605), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_5', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(606), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_6', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(607), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_7', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(608), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_8', UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0290_0', UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    CallFunction("flag", [INT(600)])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_0'])
    AssignVar("VAR_0", 'Floor３\u3000ボス選出：\u3000初回orランダムＡ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("flag", [INT(601)])
    JumpWhenFalse("Loc_2", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_1'])
    AssignVar("VAR_0", 'Floor３\u3000ボス選出：\u3000ランダムＢ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_2")

    CallFunction("flag", [INT(602)])
    JumpWhenFalse("Loc_3", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_2'])
    AssignVar("VAR_0", 'Floor３\u3000ボス選出：\u3000ランダムＣ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_3")

    CallFunction("flag", [INT(603)])
    JumpWhenFalse("Loc_4", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_3'])
    AssignVar("VAR_0", 'Floor４\u3000ボス選出：\u3000初回orランダムＡ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_4")

    CallFunction("flag", [INT(604)])
    JumpWhenFalse("Loc_5", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_4'])
    AssignVar("VAR_0", 'Floor４\u3000ボス選出：\u3000ランダムＢ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_5")

    CallFunction("flag", [INT(605)])
    JumpWhenFalse("Loc_6", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_5'])
    AssignVar("VAR_0", 'Floor４\u3000ボス選出：\u3000ランダムＣ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_6")

    CallFunction("flag", [INT(606)])
    JumpWhenFalse("Loc_7", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_6'])
    AssignVar("VAR_0", 'Floor１４\u3000ボス選出：\u3000初回orランダムＡ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_7")

    CallFunction("flag", [INT(607)])
    JumpWhenFalse("Loc_8", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_7'])
    AssignVar("VAR_0", 'Floor１４\u3000ボス選出：\u3000ランダムＢ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_8")

    CallFunction("flag", [INT(608)])
    JumpWhenFalse("Loc_9", equal(LoadResult(0), INT(1)))
    CallFunction("map_load_mons_table", ['t_mon_d0290_8'])
    AssignVar("VAR_0", 'Floor１４\u3000ボス選出：\u3000ランダムＣ\u3000')
    POP2(1)
    JUMP('Loc_1')

    Label("Loc_9")

    CallFunction("map_load_mons_table", ['t_mon_d0290_0'])
    AssignVar("VAR_0", 'XXXXXXX\u3000ボス選出：\u3000エラー')
    POP2(1)

    Label("Loc_1")

    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9dd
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
#original file addr: 0x9f5
    set_current_function("FD_BTL_02_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6004), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_00

    CallFunction("EVENT_BEGIN", [INT(6004)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa22
    set_current_function("FD_BTL_02_00_END")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['mons_area_boss', UNDEF(0x0), 'btl_FD_00_02_00', UNDEF(0x0)],
    )

#Instructions FD_BTL_02_00_END

    CallFunction("EVENT_END_BTL", ['mons_area_boss', 'btl_FD_00_02_00', INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa52
    set_current_function("FD_BTL_02_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6005), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_01

    CallFunction("EVENT_BEGIN", [INT(6005)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa7f
    set_current_function("FD_BTL_02_01_END")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(606), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(607), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(608), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(603), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(604), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(605), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFreeDungeonOpen', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_02_01_END

    CallFunction("flag", [INT(606)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(607)])
    AssignVar("VAR_0", or3(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(608)])
    JumpWhenFalse("Loc_10", or3(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '\u3000Floor１４のボスを倒した！')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '============================')
    POP2(1)
    JUMP('Loc_11')

    Label("Loc_10")

    CallFunction("flag", [INT(603)])
    AssignVar("VAR_0", LoadResult(0))
    CallFunction("flag", [INT(604)])
    AssignVar("VAR_0", or3(TopVar("VAR_0"), LoadResult(0)))
    CallFunction("flag", [INT(605)])
    JumpWhenFalse("Loc_12", or3(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '\u3000Floor４のボスを倒した！')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '============================')
    POP2(1)
    JUMP('Loc_11')

    Label("Loc_12")

    AssignVar("VAR_0", '============================')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '\u3000Floor３のボスを倒した！')
    POP2(1)
    AssignVar("VAR_0", '----------------------------')
    POP2(1)
    AssignVar("VAR_0", '============================')
    POP2(1)

    Label("Loc_11")

    CallFunctionFromAnotherScript("system", "SetFreeDungeonOpen", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()