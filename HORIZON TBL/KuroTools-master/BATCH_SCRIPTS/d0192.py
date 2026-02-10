from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "d0192",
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
	name= "FD_BTL_CH_02_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_02_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_02_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_02_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_04_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_04_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_04_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_04_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_06_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_06_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_06_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FD_BTL_CH_06_01_END",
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

    add_function(
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x720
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
#original file addr: 0x732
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
#original file addr: 0x748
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
#original file addr: 0x768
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
#original file addr: 0x787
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
#original file addr: 0x7ae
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
	id = 19,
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
#original file addr: 0x80f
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
#original file addr: 0x827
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
#original file addr: 0x842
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
#original file addr: 0x85d
    set_current_function("Init")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = ['t_mon_d0192', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_d0192'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x87b
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_0", LoadResult(0))

    Label("Loc_0")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8af
    set_current_function("FD_BTL_CH_02_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6074), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_02_00

    CallFunction("EVENT_BEGIN", [INT(6074)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8dc
    set_current_function("FD_BTL_CH_02_00_END")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_FD_CH_02', UNDEF(0x0), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions FD_BTL_CH_02_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_FD_CH_02', '', INT(1024), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x90c
    set_current_function("FD_BTL_CH_02_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6075), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_02_01

    CallFunction("EVENT_BEGIN", [INT(6075)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x939
    set_current_function("FD_BTL_CH_02_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnYRChallengeBattleEnd', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFDungeonLeader', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_02_01_END

    CallFunctionFromAnotherScript("system", "OnYRChallengeBattleEnd", [INT(2)])
    CallFunctionFromAnotherScript("system", "SetFDungeonLeader", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x975
    set_current_function("FD_BTL_CH_04_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6078), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_04_00

    CallFunction("EVENT_BEGIN", [INT(6078)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9a2
    set_current_function("FD_BTL_CH_04_00_END")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_FD_CH_04', UNDEF(0x0), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions FD_BTL_CH_04_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_FD_CH_04', '', INT(1024), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9d2
    set_current_function("FD_BTL_CH_04_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6079), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_04_01

    CallFunction("EVENT_BEGIN", [INT(6079)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9ff
    set_current_function("FD_BTL_CH_04_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnYRChallengeBattleEnd', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFDungeonLeader', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_04_01_END

    CallFunctionFromAnotherScript("system", "OnYRChallengeBattleEnd", [INT(4)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunctionFromAnotherScript("system", "SetFDungeonLeader", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa56
    set_current_function("FD_BTL_CH_06_00")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6082), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_06_00

    CallFunction("EVENT_BEGIN", [INT(6082)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xa83
    set_current_function("FD_BTL_CH_06_00_END")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_FD_CH_06', UNDEF(0x0), '', UNDEF(0x0), INT(1024), UNDEF(0x0)],
    )

#Instructions FD_BTL_CH_06_00_END

    CallFunction("EVENT_END_BTL", ['BT_AREA_FD_CH_06', '', INT(1024), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xab3
    set_current_function("FD_BTL_CH_06_01")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(6083), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_06_01

    CallFunction("EVENT_BEGIN", [INT(6083)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xae0
    set_current_function("FD_BTL_CH_06_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnYRChallengeBattleEnd', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.SetFDungeonLeader', UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FD_BTL_CH_06_01_END

    CallFunctionFromAnotherScript("system", "OnYRChallengeBattleEnd", [INT(6)])
    CallFunction("sound_stop_bgm", [INT(3), INT(0)])
    CallFunctionFromAnotherScript("system", "SetFDungeonLeader", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()