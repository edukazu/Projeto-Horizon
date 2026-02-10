from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a0404",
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
	name= "RideVehilce",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "game_ride_vehicle",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xfc
    set_current_function("game_ride_vehicle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions game_ride_vehicle

    Command("Cmd_achievements_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x117
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", 'イベントオブジェクト')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x128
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
#original file addr: 0x140
    set_current_function("RideVehilce")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(20001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions RideVehilce

    CallFunction("game_ride_vehicle", [INT(20001), or1(INT(1), INT(2))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()