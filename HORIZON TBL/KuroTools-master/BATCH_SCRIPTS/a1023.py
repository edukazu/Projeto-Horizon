from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1023",
	varin= [['oldAsset', UNDEF(0x1)]],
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
	name= "TK_Front",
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
	name= "chr_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_release",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_set_talk_event",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "motionTest",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x0,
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
#original file addr: 0x2d48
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
#original file addr: 0x2d5e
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
#original file addr: 0x2d88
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
#original file addr: 0x2da3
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
#original file addr: 0x2dbe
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
#original file addr: 0x2de8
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
#original file addr: 0x2df5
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
#original file addr: 0x2e1a
    set_current_function("chr_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_release

    Command("Cmd_characters_1D", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2e30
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
#original file addr: 0x2e47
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
#original file addr: 0x2e68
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
#original file addr: 0x2e83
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
#original file addr: 0x2ead
    set_current_function("TALK_END")
    add_struct(
	id = 14,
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
#original file addr: 0x2ef6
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
#original file addr: 0x2eff
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2f08
    set_current_function("Reinit")
    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1023.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'chr5005_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), 'chr5005', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40201), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40202), UNDEF(0x0), 'chr5005_c50', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40202), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40202), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40202), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), 'chr0004_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), 'chr0004_c16', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'chr0004_c17', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'chr0004_c18', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), 'chr5110_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), 'chr5007_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0115_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr0115_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), INT(-4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDissapearMantAllLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'chr5301_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr5301_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40005), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'chr0130_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr0130_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'chr0130', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'chr0311_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'chr0311_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), INT(-7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'chr0132_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(-8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'chr5124_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'chr5124_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniDissapearMantFrontLoop', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'chr5124', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), 'chr0131_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), 'chr0117_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), INT(-11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'chr5116_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), 'chr0122_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'chr0122_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), 'chr5123', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), INT(-14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'chr5122', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5122_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'chr5401_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), INT(-16), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'chr5401_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), INT(-17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'chr5401_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), INT(-17), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'chr5321_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), INT(-18), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'chr0325_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), INT(-19), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'chr0114_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), INT(-20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), 'chr5115_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), INT(-21), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), 'chr5001_c49', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), FLOAT(-22.5), UNDEF(0x0), FLOAT(0.34999990463256836), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0132_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr5301_c99', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'equ0455', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), FLOAT(4.299999237060547), UNDEF(0x0), FLOAT(1.619999885559082), UNDEF(0x0), FLOAT(0.929999828338623), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'equ0455_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), FLOAT(5.299999237060547), UNDEF(0x0), FLOAT(1.549999713897705), UNDEF(0x0), FLOAT(0.929999828338623), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'equ0455_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'equ0455_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'equ0455_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), FLOAT(4.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'equ0455_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), FLOAT(4.75), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), 'chr5317_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), 'chr5317', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), 'chr5431', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), INT(7), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), 'chr5117_c12', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), 'chr5117', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), 'chr0775_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), 'chr0775', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), 'chr0782', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), 'chr0447', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), 'chr5429', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), INT(13), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), 'chr5430', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), 'mon2002_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), 'btl_wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), 'mon3013', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), INT(25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), 'wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '星出部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), INT(-5), INT(0), INT(-5), INT(0)])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(10), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1023.TK_Front'])
    CallFunction("chr_create", [INT(40030), 'chr5005_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40030), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40030), INT(-2), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40030), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40201), 'chr5005', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40201), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40201), INT(-2), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40201), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40202), 'chr5005_c50', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40202), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40202), INT(-2), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40202), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40031), 'chr0004_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40031), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40031), INT(-1), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40031), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40032), 'chr0004_c16', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40032), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40032), INT(-1), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40032), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40033), 'chr0004_c17', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40033), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40033), INT(0), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40033), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40034), 'chr0004_c18', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40034), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40034), INT(0), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40034), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40035), 'chr5110_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40035), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40035), INT(1), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40035), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40036), 'chr5007_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40036), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40036), INT(2), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40036), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40002), 'chr0115_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40002), INT(-4), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40002), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40003), 'chr0115_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40003), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40003), INT(-4), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40003), 'wait', FLOAT(0.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(40003), INT(2), 'AniDissapearMantAllLoop', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40004), 'chr5301_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40004), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40004), INT(-5), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40004), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40005), 'chr5301_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40005), INT(-5), INT(0), INT(3), INT(180)])
    Command("SetAnimation", [INT(40005), INT(2), 'AniAttachWeapon', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(40005), INT(2), 'AniEvBtlWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_create", [INT(40006), 'chr0130_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40006), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40006), INT(-6), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40006), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40007), 'chr0130_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40007), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40007), INT(-6), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40007), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40008), 'chr0130', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40008), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40008), INT(-6), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40008), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40009), 'chr0311_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40009), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40009), INT(-7), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40009), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40010), 'chr0311_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40010), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40010), INT(-7), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40010), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40011), 'chr0132_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40011), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40011), INT(-8), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40011), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40012), 'chr5124_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40012), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40012), INT(-9), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40012), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40013), 'chr5124_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40013), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40013), INT(-9), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait', FLOAT(0.0), INT(1), INT(0)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniDissapearMantFrontLoop', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40014), 'chr5124', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40014), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40014), INT(-9), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40014), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40015), 'chr0131_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40015), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40015), INT(-10), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40015), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40016), 'chr0117_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40016), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40016), INT(-11), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40016), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40017), 'chr5116_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40017), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40017), INT(-12), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40017), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40018), 'chr0122_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40018), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40018), INT(-13), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40018), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40019), 'chr0122_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40019), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40019), INT(-13), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40019), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40020), 'chr5123', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40020), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40020), INT(-14), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40020), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40021), 'chr5122', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40021), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40021), INT(-15), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40021), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40103), 'chr5122_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40103), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40103), INT(-15), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40103), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40022), 'chr5401_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40022), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40022), INT(-16), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40022), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40023), 'chr5401_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40023), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40023), INT(-17), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40023), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40024), 'chr5401_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40024), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40024), INT(-17), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40024), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40025), 'chr5321_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40025), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40025), INT(-18), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40025), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40026), 'chr0325_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40026), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40026), INT(-19), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40026), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40027), 'chr0114_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40027), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40027), INT(-20), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40027), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40028), 'chr5115_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40028), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40028), INT(-21), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40028), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40029), 'chr5001_c49', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40029), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40029), FLOAT(-22.5), FLOAT(0.34999990463256836), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40029), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40301), 'chr0132_c99', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40301), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40301), INT(4), INT(0), INT(1), INT(180)])
    CallFunction("chr_create", [INT(40302), 'chr5301_c99', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40302), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40302), INT(5), INT(0), INT(1), INT(180)])
    CallFunction("chr_create", [INT(40303), 'equ0455', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40303), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40303), FLOAT(4.299999237060547), FLOAT(1.619999885559082), FLOAT(0.929999828338623), INT(180)])
    CallFunction("chr_create", [INT(40304), 'equ0455_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40304), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40304), FLOAT(5.299999237060547), FLOAT(1.549999713897705), FLOAT(0.929999828338623), INT(180)])
    CallFunction("chr_create", [INT(40305), 'equ0455_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40305), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40305), INT(4), FLOAT(1.5), INT(3), INT(180)])
    CallFunction("chr_create", [INT(40306), 'equ0455_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40306), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40306), FLOAT(4.25), FLOAT(1.5), INT(3), INT(180)])
    CallFunction("chr_create", [INT(40307), 'equ0455_c03', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40307), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40307), FLOAT(4.5), FLOAT(1.5), INT(3), INT(180)])
    CallFunction("chr_create", [INT(40308), 'equ0455_c04', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40308), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40308), FLOAT(4.75), FLOAT(1.5), INT(3), INT(180)])
    CallFunction("chr_create", [INT(40037), 'chr5317_c05', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40037), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40037), INT(6), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40037), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40108), 'chr5317', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40108), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40108), INT(6), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40108), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40038), 'chr5431', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40038), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40038), INT(7), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40038), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40039), 'chr5117_c12', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40039), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40039), INT(8), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40039), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40109), 'chr5117', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40109), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40109), INT(8), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40109), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40040), 'chr0775_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40040), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40040), INT(9), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40040), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40110), 'chr0775', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40110), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40110), INT(9), INT(0), INT(3), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40110), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40041), 'chr0782', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40041), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40041), INT(10), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40041), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40042), 'chr0447', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40042), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40042), INT(12), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40042), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40043), 'chr5429', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40043), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40043), INT(13), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40043), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40044), 'chr5430', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40044), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40044), INT(14), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40044), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40045), 'mon2002_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40045), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40045), INT(19), INT(0), INT(1), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40045), 'btl_wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40112), 'mon3013', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40112), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40112), INT(25), INT(0), INT(2), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40112), 'wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x5450
    set_current_function("TK_Front")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = ['chr9993', UNDEF(0x0), 'AniWalk', UNDEF(0x0)],
    )

#Instructions TK_Front

    CallFunction("motionTest", ['chr9993', 'AniWalk', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x547a
    set_current_function("motionTest")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E_0#B_0#M_0>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40001), UNDEF(0x0), '<#E_0#B_0#M_0>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions motionTest

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_3", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(1)])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(2)])
    AssignVar("VAR_5", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("chr_info", [INT(40000), INT(3)])
    AssignVar("VAR_6", LoadResult(0))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    CallFunction("chr_set_pos", [INT(65533), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    JumpWhenFalse("Loc_2", nonequal(Load32(0), LoadVar("PARAM_2")))
    CallFunction("chr_release", [INT(40001)])
    CallFunction("chr_create", [INT(40001), LoadVar("PARAM_2"), '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40001), INT(256)])
    CallFunction("chr_set_pos", [INT(40001), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])

    Label("Loc_2")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    STORE32(0)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40001), LoadVar("PARAM_1")])
    Command("SetAnimation", [INT(40001), INT(2), LoadVar("PARAM_1"), INT(-1), INT(1), LoadVar("PARAM_0")])
    Command("Cmd_text_00", [INT(40001), '<#E_0#B_0#M_0>', LoadVar("PARAM_1")])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()