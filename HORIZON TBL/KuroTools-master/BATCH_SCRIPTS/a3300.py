from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a3300",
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
	name= "TK_fie0",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie1_B",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie1_C",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie5",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_fie_START",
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
	name= "chr_status_add_arts",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_set",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "party_change",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_clear",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_set_leader",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
#original file addr: 0x2040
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
#original file addr: 0x206a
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
#original file addr: 0x2085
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
#original file addr: 0x20af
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
#original file addr: 0x20bc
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
#original file addr: 0x20d2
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
#original file addr: 0x20e8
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
#original file addr: 0x210d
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
#original file addr: 0x2128
    set_current_function("chr_status_set")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set

    Command("Cmd_battlestatus_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2148
    set_current_function("chr_status_add_arts")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_add_arts

    Command("Cmd_battlestatus_06", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2163
    set_current_function("party_clear")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_clear

    Command("Cmd_party_00", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2179
    set_current_function("party_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_join

    Command("Cmd_party_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2199
    set_current_function("party_set_leader")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_set_leader

    Command("Cmd_party_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21b4
    set_current_function("party_change")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_change

    Command("Cmd_party_04", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x21ca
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
#original file addr: 0x21f4
    set_current_function("TALK_END")
    add_struct(
	id = 21,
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
#original file addr: 0x223d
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
#original file addr: 0x2246
    set_current_function("Init")
    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(11), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a3300', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_join", [INT(1), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    CallFunction("chr_status_set", [INT(65000), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(65000), INT(4), INT(0)])
    CallFunction("chr_status_set", [INT(65001), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(65001), INT(4), INT(0)])
    CallFunction("chr_status_set", [INT(65000), INT(11), INT(30)])
    CallFunction("chr_status_set", [INT(65001), INT(11), INT(30)])
    CallFunction("chr_status_set", [INT(65002), INT(11), INT(30)])
    CallFunction("chr_status_add_arts", [INT(65001), INT(130)])
    CallFunction("chr_status_add_arts", [INT(65001), INT(150)])
    CallFunction("chr_status_add_arts", [INT(65000), INT(120)])
    CallFunction("map_load_mons_table", ['t_mon_a3300'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2423
    set_current_function("Reinit")
    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-65.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = ['t_npc_a3300', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a3300.TK_fie_START', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(-2.799999237060547), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(-41.5), UNDEF(0x0), FLOAT(155.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'a3300.TK_fie0', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), FLOAT(-2.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(155.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'a3300.TK_fie1', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), FLOAT(-2.799999237060547), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(28.0), UNDEF(0x0), FLOAT(155.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'a3300.TK_fie1_B', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), FLOAT(-2.799999237060547), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(56.0), UNDEF(0x0), FLOAT(155.0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'a3300.TK_fie1_C', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), FLOAT(-2.8979997634887695), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(71.46197509765625), UNDEF(0x0), FLOAT(154.54998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'a3300.TK_fie2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), FLOAT(-2.9759998321533203), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(116.47897338867188), UNDEF(0x0), FLOAT(151.5419921875), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'a3300.TK_fie3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(30.45800018310547), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(128.42999267578125), UNDEF(0x0), FLOAT(333.823974609375), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'a3300.TK_fie4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), FLOAT(30.506996154785156), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(83.6199951171875), UNDEF(0x0), FLOAT(334.73291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'a3300.TK_fie5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), FLOAT(27.404998779296875), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(36.72698974609375), UNDEF(0x0), FLOAT(1.6949996948242188), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'a3300.TK_fie_END', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '英伝９戦闘検証版αチュートリアルマップ')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.9499998092651367), FLOAT(4.0), FLOAT(-65.0), FLOAT(0.0)])
    CallFunction("map_load_npc_table", ['t_npc_a3300'])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(0.0), FLOAT(4.0), FLOAT(-60.0), FLOAT(180.0)])
    CallFunction("chr_set_flag", [INT(40000), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40000), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a3300.TK_fie_START'])
    CallFunction("chr_create", [INT(40001), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(-2.799999237060547), FLOAT(2.0), FLOAT(-41.5), FLOAT(155.0)])
    CallFunction("chr_set_flag", [INT(40001), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40001), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40001), 'a3300.TK_fie0'])
    CallFunction("chr_create", [INT(40002), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40002), FLOAT(-2.799999237060547), FLOAT(0.0), FLOAT(-6.0), FLOAT(155.0)])
    CallFunction("chr_set_flag", [INT(40002), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40002), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40002), 'a3300.TK_fie1'])
    CallFunction("chr_create", [INT(40003), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40003), FLOAT(-2.799999237060547), FLOAT(-2.0), FLOAT(28.0), FLOAT(155.0)])
    CallFunction("chr_set_flag", [INT(40003), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40003), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40003), 'a3300.TK_fie1_B'])
    CallFunction("chr_create", [INT(40004), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40004), FLOAT(-2.799999237060547), FLOAT(-2.0), FLOAT(56.0), FLOAT(155.0)])
    CallFunction("chr_set_flag", [INT(40004), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40004), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40004), 'a3300.TK_fie1_C'])
    CallFunction("chr_create", [INT(40005), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40005), FLOAT(-2.8979997634887695), FLOAT(-4.0), FLOAT(71.46197509765625), FLOAT(154.54998779296875)])
    CallFunction("chr_set_flag", [INT(40005), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40005), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40005), 'a3300.TK_fie2'])
    CallFunction("chr_create", [INT(40006), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40006), FLOAT(-2.9759998321533203), FLOAT(-6.0), FLOAT(116.47897338867188), FLOAT(151.5419921875)])
    CallFunction("chr_set_flag", [INT(40006), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40006), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40006), 'a3300.TK_fie3'])
    CallFunction("chr_create", [INT(40007), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40007), FLOAT(30.45800018310547), FLOAT(-8.0), FLOAT(128.42999267578125), FLOAT(333.823974609375)])
    CallFunction("chr_set_flag", [INT(40007), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40007), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40007), 'a3300.TK_fie4'])
    CallFunction("chr_create", [INT(40008), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40008), FLOAT(30.506996154785156), FLOAT(-10.0), FLOAT(83.6199951171875), FLOAT(334.73291015625)])
    CallFunction("chr_set_flag", [INT(40008), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40008), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40008), 'a3300.TK_fie5'])
    CallFunction("chr_create", [INT(40009), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40009), FLOAT(27.404998779296875), FLOAT(-12.0), FLOAT(36.72698974609375), FLOAT(1.6949996948242188)])
    CallFunction("chr_set_flag", [INT(40009), INT(256)])
    CallFunction("chr_play_animeclip", [INT(40009), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_talk_event", [INT(40009), 'a3300.TK_fie_END'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2bab
    set_current_function("TK_fie_START")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>Eiden 9 《Combat Tutorial》</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・Here you can check the <C3>basics of combat in</C> this', UNDEF(0x0), INT(10), UNDEF(0x0), 'work. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000The current implementation is <C2>October 2020 Ver.</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>How to do "Dash"】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・While moving, <C2>press (R1) once to</C> dash. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000Pressing (R1) once more during a dash will return', UNDEF(0x0), INT(10), UNDEF(0x0), 'you to running.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "I'll explain it like this: ", UNDEF(0x0), INT(10), UNDEF(0x0), 'If you see me, please talk to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>[《Sound》Tentatively implemented]</C>', UNDEF(0x0), INT(10), UNDEF(0x0), 'Yes <C2>BGM and SE</C> have been <C2>tentatively', UNDEF(0x0), INT(10), UNDEF(0x0), 'implemented</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C3>Please try playing while listening to the sound.</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie_START

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40000), '<#E[9]#M_2#B_0>', '<K><C1>Eiden 9 《Tutorial de Combate》</C>', INT(10), '・Aqui você confere o <C3>básico do combate neste</C>', INT(10), 'jogo. ', INT(10), '\\u3000A implementação atual é a <C2>Ver. de Outubro de 2020.</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40000), '<#E[9]#M_2#B_0>', '<K><C1>Como dar um "Dash"】</C>', INT(10), '・Ao mover, <C2>aperte (R1) uma vez pra</C> dar um dash. ', INT(10), '\\u3000Apertar (R1) de novo durante o dash fará você', INT(10), 'voltar a correr.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40000), '<#E[9]#M_2#B_0>', 'Vou explicar assim: ', INT(10), 'Se me ver, por favor fale comigo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40000), '<#E[9]#M_2#B_0>', '<K><C1>[《Som》Implementado provisoriamente]</C>', INT(10), 'Sim, <C2>BGM e Efeitos</C> foram <C2>implementados', INT(10), 'provisoriamente</C>. ', INT(10), '\\u3000 <C3>Por favor, tente jogar ouvindo o som.</C>'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2cf2
    set_current_function("TK_fie0")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About "Field Battles"</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・If you approach an enemy and <C2>press (○),</C> you can', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>make a normal attack</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000Please note that the enemy will also attack you.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About the "Action Gauge"</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・The status of the player and the enemy are displayed', UNDEF(0x0), INT(10), UNDEF(0x0), 'at the bottom of the screen. ', UNDEF(0x0), INT(10), UNDEF(0x0), "\u3000The <C3>white line on the player's side</C> is the <C2>action", UNDEF(0x0), INT(10), UNDEF(0x0), 'gauge</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>The Action Gauge decreases as you attack the enemy.', UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C2>When the gauge runs out, you can only make weak', UNDEF(0x0), INT(10), UNDEF(0x0), 'attacks</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000The action gauge <C3>recovers while you are not', UNDEF(0x0), INT(10), UNDEF(0x0), 'attacking</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About "Evasion"]</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・Enemy attacks can be <C2>evaded by pressing (X)</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000If the <C3>evasion is successful action gauge</C> will be <C3>fully', UNDEF(0x0), INT(10), UNDEF(0x0), 'refreshed</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K><C1>[Let's try to defeat Bilgasso]</C>", UNDEF(0x0), INT(10), UNDEF(0x0), '・Defeat one enemy ahead of you in a field battle. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C3>(○) Attack several times, and when the enemy', UNDEF(0x0), INT(10), UNDEF(0x0), 'glows, (×) Evade! is the point</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie0

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40001), '<#E[9]#M_2#B_0>', '<K><C1>Sobre "Batalhas de Campo"</C>', INT(10), '・Se chegar perto de um inimigo e <C2>apertar (○),</C> você pode', INT(10), '<C2>fazer um ataque normal</C>. ', INT(10), '\\u3000Fique esperto que o inimigo também vai te atacar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40001), '<#E[9]#M_2#B_0>', '<K><C1>Sobre a "Barra de Ação"</C>', INT(10), '・O status do jogador e do inimigo são mostrados', INT(10), 'na parte inferior da tela. ', INT(10), '\\u3000A <C3>linha branca no lado do jogador</C> é a <C2>barra de', INT(10), 'ação</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40001), '<#E[9]#M_2#B_0>', '<K>A Barra de Ação diminui ao atacar o inimigo.', INT(10), INT(10), '\\u3000 <C2>Quando a barra esvazia, você só faz ataques', INT(10), 'fracos</C>. ', INT(10), '\\u3000A barra de ação <C3>recupera enquanto você não estiver', INT(10), 'atacando</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40001), '<#E[9]#M_2#B_0>', '<K><C1>Sobre "Esquiva"]</C>', INT(10), '・Ataques inimigos podem ser <C2>esquivados apertando (X)</C>. ', INT(10), '\\u3000Se a <C3>esquiva der certo a barra de ação</C> será <C3>toda', INT(10), 'recuperada</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40001), '<#E[9]#M_2#B_0>', '<K><C1>[Vamos tentar derrotar Bilgasso]</C>', INT(10), '・Derrote um inimigo à frente em batalha de campo. ', INT(10), '\\u3000 <C3>(○) Ataque várias vezes, e quando o inimigo', INT(10), 'brilhar, (×) Esquive! Esse é o esquema</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2eba
    set_current_function("TK_fie1")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40002), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About 《Active Encount】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C2>When</C> you approach an enemy <C2>(□),</C> you can switch', UNDEF(0x0), INT(10), UNDEF(0x0), 'to <C2>turn battles</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000In turn battles, you can use craft and arts to fight.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40002), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>How to use 《Craft/Arts》】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・During a turn battle <C3>command list</C> will be displayed', UNDEF(0x0), INT(10), UNDEF(0x0), 'in the <C3>lower left corner</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000You can switch to " <C2>(R1) Craft</C> " / " <C2>(L1) Arts"</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40002), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>Movement is possible during command selection】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・While selecting a command, you can <C3>move and</C><C3>select', UNDEF(0x0), INT(10), UNDEF(0x0), 'a target</C> at the same time. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C2>(L stick) Move</C> / <C2>(R stick) Range selection</C>', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40002), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>[Defeat multiple bilgassos in a turn battle]</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '- Use craft and arts to defeat multiple enemies ahead', UNDEF(0x0), INT(10), UNDEF(0x0), 'of you. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C3>After pressing (□) (R1), you can move and put', UNDEF(0x0), INT(10), UNDEF(0x0), 'multiple enemies in range</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie1

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40002), '<#E[9]#M_2#B_0>', '<K><C1>Sobre 《Active Encount】</C>', INT(10), '・ <C2>Quando</C> se aproximar de um inimigo <C2>(□),</C> pode mudar', INT(10), 'para <C2>batalhas por turno</C>. ', INT(10), '\\u3000Nas batalhas por turno, você usa crafts e arts pra lutar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40002), '<#E[9]#M_2#B_0>', '<K><C1>Como usar 《Craft/Arts》】</C>', INT(10), '・Numa batalha por turno a <C3>lista de comandos</C> aparece', INT(10), 'no <C3>canto inferior esquerdo</C>. ', INT(10), '\\u3000Você pode alternar para " <C2>(R1) Craft</C> " / " <C2>(L1) Arts"</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40002), '<#E[9]#M_2#B_0>', '<K><C1>Movimento é possível durante seleção de comando】</C>', INT(10), '・Ao escolher um comando, você pode <C3>mover e</C><C3>selecionar', INT(10), 'um alvo</C> ao mesmo tempo. ', INT(10), '\\u3000 <C2>(Analógico L) Mover</C> / <C2>(Analógico R) Seleção de alcance</C>'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40002), '<#E[9]#M_2#B_0>', '<K><C1>[Derrote vários bilgassos numa batalha por turno]</C>', INT(10), '- Use craft e arts para derrotar vários inimigos à', INT(10), 'sua frente. ', INT(10), '\\u3000 <C3>Depois de apertar (□) (R1), dá pra mover e por', INT(10), 'vários inimigos no alcance</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3025
    set_current_function("TK_fie1_B")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40003), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>[《Dominant Encounter》 from 《Collapse》</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C3>If you enter a turn battle</C> when <C2>"STUN (tentative', UNDEF(0x0), INT(10), UNDEF(0x0), 'name)"</C> occurs ', UNDEF(0x0), INT(10), UNDEF(0x0), 'by a field attack <C3>, we will</C> start with a <C3>dominant</C>', UNDEF(0x0), INT(10), UNDEF(0x0), 'position.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40003), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'The bonus effect for superiority is currently', UNDEF(0x0), INT(10), UNDEF(0x0), 'provisional (2020/09/10) ', UNDEF(0x0), INT(10), UNDEF(0x0), 'You can fight a turn battle with the bonus effect', UNDEF(0x0), INT(10), UNDEF(0x0), 'obtained.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40003), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K><C1>Let's try to get a superiority encounter.</C>", UNDEF(0x0), INT(10), UNDEF(0x0), '・The "STUN" is more likely to occur if you <C2>attack to', UNDEF(0x0), INT(10), UNDEF(0x0), "the</C> enemy's <C2>back</C>. ", UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000The " <C3>STUN" effect lasts for 2 or 3 seconds, so press', UNDEF(0x0), INT(10), UNDEF(0x0), '(□) quickly</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie1_B

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40003), '<#E[9]#M_2#B_0>', '<K><C1>[《Encontro Dominante》 a partir de 《Colapso》</C>', INT(10), '・ <C3>Se entrar em batalha por turno</C> quando <C2>"STUN (nome', INT(10), 'provisório)"</C> ocorrer ', INT(10), 'por um ataque de campo <C3>, nós vamos</C> começar numa <C3>posição</C>', INT(10), 'dominante.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40003), '<#E[9]#M_2#B_0>', 'O efeito bônus de superioridade é atualmente', INT(10), 'provisório (10/09/2020) ', INT(10), 'Você pode lutar por turnos com o efeito bônus', INT(10), 'obtido.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40003), '<#E[9]#M_2#B_0>', '<K><C1>Vamos tentar obter um encontro de superioridade.</C>', INT(10), '・O "STUN" tem mais chance de rolar se você <C2>atacar as</C>', INT(10), '<C2>costas</C> do inimigo. ', INT(10), '\\u3000O efeito " <C3>STUN" dura uns 2 ou 3 segundos, então aperte', INT(10), '(□) rapidinho</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3151
    set_current_function("TK_fie1_C")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40004), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About "HP Heal (M)"]</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>*Currently under adjustment (2020/09/09)</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '- For now, it automatically recovers during', UNDEF(0x0), INT(10), UNDEF(0x0), 'non-combat and during the delivery of the sword.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40004), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>-The ', UNDEF(0x0), INT(10), UNDEF(0x0), 'specification of the recovery function by cooking', UNDEF(0x0), INT(10), UNDEF(0x0), 'items is currently under review (2020/10/05).', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie1_C

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40004), '<#E[9]#M_2#B_0>', '<K><C1>Sobre "HP Heal (M)"]</C>', INT(10), '<C2>*Atualmente em ajuste (09/09/2020)</C>', INT(10), '- Por enquanto, recupera automaticamente fora de', INT(10), 'combate e ao embainhar a espada.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40004), '<#E[9]#M_2#B_0>', '<K>-A ', INT(10), 'especificação da função de recuperação por itens de', INT(10), 'culinária está em revisão (05/10/2020).'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x320e
    set_current_function("TK_fie2")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40005), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>Supplementary information on "turn battles"</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・Which <C2>position to attack from</C> during a turn battle', UNDEF(0x0), INT(10), UNDEF(0x0), 'in this work is <C2>important</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40005), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About "Flanks and Backs"</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・Some <C2>enemies may be more effective when attacked', UNDEF(0x0), INT(10), UNDEF(0x0), 'from the sides or backs</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C3>Some crafts</C> have a <C3>special effect when they are', UNDEF(0x0), INT(10), UNDEF(0x0), 'flanked or rear-facing</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40005), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>The weak points and special effects will cause', UNDEF(0x0), INT(10), UNDEF(0x0), '<C2>"crumble" to occur more easily</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000The enemy who is hit by a "crumble" will be stunned', UNDEF(0x0), INT(10), UNDEF(0x0), 'and take more damage.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40005), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>Aim at the back and sides】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・During the turn battle, <C2>aim at the "sides and back"', UNDEF(0x0), INT(10), UNDEF(0x0), 'and stun the enemy.</C>', UNDEF(0x0), INT(10), UNDEF(0x0), 'Aim for heavy damage by hitting the stunned enemy', UNDEF(0x0), INT(10), UNDEF(0x0), 'with your craft!', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie2

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40005), '<#E[9]#M_2#B_0>', '<K><C1>Informação complementar sobre "batalhas por turno"</C>', INT(10), '・De qual <C2>posição atacar</C> durante uma batalha por turno', INT(10), 'neste jogo é algo <C2>importante</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40005), '<#E[9]#M_2#B_0>', '<K><C1>Sobre "Lados e Costas"</C>', INT(10), '・Alguns <C2>inimigos sofrem mais quando atacados', INT(10), 'pelos lados ou pelas costas</C>. ', INT(10), '\\u3000 <C3>Algumas crafts</C> têm <C3>efeito especial quando pegam de', INT(10), 'lado ou por trás</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40005), '<#E[9]#M_2#B_0>', '<K>Os pontos fracos e efeitos especiais farão o', INT(10), '<C2>"crumble" ocorrer mais fácil</C>. ', INT(10), '\\u3000O inimigo atingido por um "crumble" ficará atordoado', INT(10), 'e levará mais dano.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40005), '<#E[9]#M_2#B_0>', '<K><C1>Mire nas costas e lados】</C>', INT(10), '・Durante a batalha por turno, <C2>mire nos "lados e costas"', INT(10), 'e atordoe o inimigo.</C>', INT(10), 'Busque dano pesado batendo no inimigo atordoado', INT(10), 'com sua craft!'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x3379
    set_current_function("TK_fie3")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40006), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>', UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), "When <C1>the</C><C3>shard's areas</C> overlap shard's power is", UNDEF(0x0), INT(10), UNDEF(0x0), 'amplified.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40006), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>When you are in "SCLM" state, you will get a', UNDEF(0x0), INT(10), UNDEF(0x0), 'follow-up attack during a normal attack, and your', UNDEF(0x0), INT(10), UNDEF(0x0), 'crafting and arts will be more powerful. ', UNDEF(0x0), INT(10), UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000The <C2>damage will be increased by 1.5 times</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40006), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>Try to <C1>fight with awareness of attack positions】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・During turn battles, <C3>try to</C><C2>aim at the "sides and back"', UNDEF(0x0), INT(10), UNDEF(0x0), 'where collapses are likely to occur, or</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '<C3>scramble near your fellow players</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie3

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40006), '<#E[9]#M_2#B_0>', '<K>', INT(10), INT(10), 'Quando <C1>as</C><C3>áreas do shard</C> se sobrepõem o poder do shard é', INT(10), 'amplificado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40006), '<#E[9]#M_2#B_0>', '<K>Quando estiver no estado "SCLM", você fará um', INT(10), 'ataque extra durante o ataque normal, e suas', INT(10), 'crafts e arts serão mais poderosas. ', INT(10), INT(10), '\\u3000O <C2>dano será aumentado em 1,5 vezes</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40006), '<#E[9]#M_2#B_0>', '<K>Tente <C1>lutar ciente das posições de ataque】</C>', INT(10), '・Nas batalhas por turno, <C3>tente</C><C2>mirar nos "lados e costas"', INT(10), 'onde colapsos tendem a ocorrer, ou</C>', INT(10), '<C3>se junte perto dos seus aliados</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x348d
    set_current_function("TK_fie4")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40007), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About "Deadly Strike(s)" of the enemy】</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C2>Enemies</C> sometimes make <C2>powerful attacks</C> during', UNDEF(0x0), INT(10), UNDEF(0x0), 'field battles. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000 <C3>When a strong attack is made enemy will be forced', UNDEF(0x0), INT(10), UNDEF(0x0), 'to take the first turn in the battle</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40007), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C2>Deadly Strike(s)" is a</C> powerful attack that cannot <C2>be', UNDEF(0x0), INT(10), UNDEF(0x0), 'avoided</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000You <C3>can avoid the attack by first making it a turn', UNDEF(0x0), INT(10), UNDEF(0x0), 'battle by pressing (□), or by moving away from the', UNDEF(0x0), INT(10), UNDEF(0x0), 'attack range</C>. ', UNDEF(0x0), INT(10), UNDEF(0x0), '\u3000Deadly Strike(s) are more likely to be used by large', UNDEF(0x0), INT(10), UNDEF(0x0), 'enemies or when your HP is low.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40007), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K><C1>[Let's actually take a Hardly Strike(s)]</C>", UNDEF(0x0), INT(10), UNDEF(0x0), '- <C3>Try to fight a field battle against a</C> large enemy', UNDEF(0x0), INT(10), UNDEF(0x0), 'down the road ', UNDEF(0x0), INT(10), UNDEF(0x0), 'and see what happens when <C2>you deliberately take a', UNDEF(0x0), INT(10), UNDEF(0x0), 'Hardly Strike(s)</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie4

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40007), '<#E[9]#M_2#B_0>', '<K><C1>Sobre "Deadly Strike(s)" do inimigo】</C>', INT(10), '・ <C2>Inimigos</C> as vezes fazem <C2>ataques poderosos</C> durante', INT(10), 'batalhas de campo. ', INT(10), '\\u3000 <C3>Quando um ataque forte é feito o inimigo forçará', INT(10), 'o primeiro turno na batalha</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40007), '<#E[9]#M_2#B_0>', '<K><C2>Deadly Strike(s)" é um</C> ataque poderoso que não pode <C2>ser', INT(10), 'evitado</C>. ', INT(10), '\\u3000Você <C3>pode evitar o ataque tornando uma batalha por', INT(10), 'turno apertando (□), ou saindo do', INT(10), 'alcance do ataque</C>. ', INT(10), '\\u3000Deadly Strike(s) são mais usados por inimigos', INT(10), 'grandes ou quando seu HP tá baixo.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40007), '<#E[9]#M_2#B_0>', '<K><C1>[Vamos tomar um Hardly Strike(s) na real]</C>', INT(10), '- <C3>Tente uma batalha de campo contra um</C> inimigo grande', INT(10), 'na estrada ', INT(10), 'e veja o que acontece quando <C2>você toma de propósito um', INT(10), 'Hardly Strike(s)</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x35dd
    set_current_function("TK_fie5")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40008), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K>', UNDEF(0x0), INT(10), UNDEF(0x0), 'When you want to cancel the <C1>turn</C> battle, you can', UNDEF(0x0), INT(10), UNDEF(0x0), 'return to the field battle by <C2>knocking down the L', UNDEF(0x0), INT(10), UNDEF(0x0), 'stick for a while at</C><C3>the edge of the movement circle</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40008), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<K><C1>[Let's retreat]</C>", UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C2>Switch to turn battle with (□)</C> to the enemy ahead of', UNDEF(0x0), INT(10), UNDEF(0x0), 'you, and then ', UNDEF(0x0), INT(10), UNDEF(0x0), '<C3>knock down the stick all the way to the edge of the', UNDEF(0x0), INT(10), UNDEF(0x0), 'moving circle to cancel the battle</C>.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie5

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40008), '<#E[9]#M_2#B_0>', '<K>', INT(10), 'Quando quiser cancelar a batalha por <C1>turno</C>, você pode', INT(10), 'voltar pra batalha de campo ao <C2>segurar o analógico L', INT(10), 'por um tempo na</C><C3>borda do círculo de movimento</C>.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40008), '<#E[9]#M_2#B_0>', '<K><C1>[Vamos recuar]</C>', INT(10), '・ <C2>Mude para batalha por turno com (□)</C> no inimigo à', INT(10), 'frente, e então ', INT(10), '<C3>segure o analógico até a borda do círculo de', INT(10), 'movimento para cancelar a batalha</C>.'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x36b2
    set_current_function("TK_fie_END")
    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40009), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>Thank you for your time.</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '- Based on the above, please feel free to ', UNDEF(0x0), INT(10), UNDEF(0x0), 'hunt your enemies on the test map ahead of this one.', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40009), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), '<K><C1>About the test map]</C>', UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C3>Subway</C>... Test linear exploration map ', UNDEF(0x0), INT(10), UNDEF(0x0), '・ <C3>Street</C>... Test open exploration map', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_fie_END

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    Command("Cmd_text_00", [INT(40009), '<#E[9]#M_2#B_0>', '<K><C1>Obrigado pelo seu tempo.</C>', INT(10), '- Com base no que foi dito, sinta-se livre para', INT(10), 'caçar seus inimigos no mapa de teste à frente.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_00", [INT(40009), '<#E[9]#M_2#B_0>', '<K><C1>Sobre o mapa de teste]</C>', INT(10), '・ <C3>Metrô</C>... Mapa de teste de exploração linear ', INT(10), '・ <C3>Rua</C>... Mapa de teste de exploração aberta'])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()