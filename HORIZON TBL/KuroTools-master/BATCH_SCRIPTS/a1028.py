from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1028",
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
#original file addr: 0x56b8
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
#original file addr: 0x56ce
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
#original file addr: 0x56f8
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
#original file addr: 0x5713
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
#original file addr: 0x572e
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
#original file addr: 0x573b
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
#original file addr: 0x5760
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
#original file addr: 0x5776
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
#original file addr: 0x578d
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
#original file addr: 0x57ae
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
#original file addr: 0x57c9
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
#original file addr: 0x57f3
    set_current_function("TALK_END")
    add_struct(
	id = 13,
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
#original file addr: 0x583c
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
#original file addr: 0x5845
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x584e
    set_current_function("Reinit")
    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a****.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40001), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0662', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'chr5685', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40014), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), 'chr5876', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40016), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40016), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), 'chr0758', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40017), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40017), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0), 'chr0758_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), 'chr0492', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'chr0802', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'chr0755_c10', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'etc0016', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'chr0438', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40024), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), 'chr0421_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40025), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40025), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), 'chr0432', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40026), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40026), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), 'chr0433', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40027), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40027), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), 'chr5418', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40028), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40028), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), 'chr5310', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40029), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40029), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), 'chr5419', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40030), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40030), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), 'chr0434', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40031), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40031), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), 'chr0435', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40032), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40032), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), 'chr5420', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40033), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40033), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), 'chr0436', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40034), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40034), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), 'chr5421', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40035), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40035), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), 'chr5410_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40036), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(17), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40036), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), 'chr0437', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40037), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40037), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), 'chr5422', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40038), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40038), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), 'chr5423', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40039), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40039), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), 'chr5681', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40040), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40040), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), 'chr5424', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40041), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40041), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), 'chr5425', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40042), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40042), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), 'chr0522', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40043), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40043), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), 'chr5426', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40044), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40044), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), 'chr0455', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40045), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40045), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), 'chr0455_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40046), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40046), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), 'chr5804', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40047), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40047), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40048), UNDEF(0x0), 'chr5804_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40048), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40048), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40048), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40049), UNDEF(0x0), 'etc0055', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40049), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40049), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40049), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40050), UNDEF(0x0), 'etc0056', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40050), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40050), UNDEF(0x0), FLOAT(-9.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40050), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40051), UNDEF(0x0), 'chr5796', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40051), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40051), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40051), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40052), UNDEF(0x0), 'chr0866', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40052), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40052), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40052), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40053), UNDEF(0x0), 'chr5807', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40053), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40053), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40053), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40054), UNDEF(0x0), 'chr5808', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40054), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40054), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40054), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40055), UNDEF(0x0), 'chr0440', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40055), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40055), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(19), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40055), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40056), UNDEF(0x0), 'chr0441', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40056), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40056), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40056), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40057), UNDEF(0x0), 'chr0442', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40057), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40057), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40058), UNDEF(0x0), 'chr0443', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40058), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40058), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40058), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40059), UNDEF(0x0), 'chr5428', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40059), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40059), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40059), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40060), UNDEF(0x0), 'chr5409_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40060), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40060), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40060), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), 'chr5838', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40108), UNDEF(0x0), FLOAT(-6.75), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40108), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40061), UNDEF(0x0), 'chr0123_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40061), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40061), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40061), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40062), UNDEF(0x0), 'chr0124_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40062), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40062), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40062), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40063), UNDEF(0x0), 'chr5121_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40063), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40063), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40063), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40064), UNDEF(0x0), 'chr0126_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40064), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40064), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40064), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40065), UNDEF(0x0), 'chr0125_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40065), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40065), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40065), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40065), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0317Megane', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), 'chr5122_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40066), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40066), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40067), UNDEF(0x0), 'chr0113_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40067), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40067), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40067), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40068), UNDEF(0x0), 'chr0303_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40068), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40068), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40068), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40069), UNDEF(0x0), 'chr0123_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40069), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40069), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40069), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40070), UNDEF(0x0), 'chr0124_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40070), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40070), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40070), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40071), UNDEF(0x0), 'chr5121_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40071), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40071), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40071), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40072), UNDEF(0x0), 'chr5325_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40072), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40072), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40072), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40073), UNDEF(0x0), 'chr5302_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40073), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40073), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40073), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40074), UNDEF(0x0), 'chr5114_c11', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40074), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40074), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40074), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40075), UNDEF(0x0), 'chr5120_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40075), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40075), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40075), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), 'chr5120', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40109), UNDEF(0x0), FLOAT(-11.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40109), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40076), UNDEF(0x0), 'chr0126_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40076), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40076), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40076), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40077), UNDEF(0x0), 'chr0125_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40077), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40077), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40077), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachEqu0317Megane', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40078), UNDEF(0x0), 'chr5122_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40078), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40078), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40079), UNDEF(0x0), 'chr0123_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40079), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40079), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(25), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40079), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40080), UNDEF(0x0), 'chr5121_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40080), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40080), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40080), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40081), UNDEF(0x0), 'chr5433', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40081), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40081), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40081), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40082), UNDEF(0x0), 'chr5433_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40082), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40082), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(29), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40082), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40083), UNDEF(0x0), 'chr0782_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40083), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40083), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40083), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40084), UNDEF(0x0), 'chr0503_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40084), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40084), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40084), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40085), UNDEF(0x0), 'chr0668_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40085), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40085), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40085), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40086), UNDEF(0x0), 'chr0795_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40086), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40086), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40086), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40087), UNDEF(0x0), 'chr0795_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40087), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40087), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40087), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40088), UNDEF(0x0), 'chr0728', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40088), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40088), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40088), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40089), UNDEF(0x0), 'chr0728_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40089), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40089), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40089), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40090), UNDEF(0x0), 'chr5685_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40090), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40090), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40090), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40091), UNDEF(0x0), 'chr5685_c03', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40091), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40091), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40091), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40092), UNDEF(0x0), 'chr5685_c04', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40092), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40092), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(28), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40092), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40093), UNDEF(0x0), 'chr5685_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40093), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40093), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40093), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40094), UNDEF(0x0), 'chr5685_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40094), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40094), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40094), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40095), UNDEF(0x0), 'chr0428_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40095), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40095), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40095), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40096), UNDEF(0x0), 'chr0428_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40096), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40096), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40096), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv47045', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40096), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0475', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40097), UNDEF(0x0), 'chr0400_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40097), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40097), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40097), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40098), UNDEF(0x0), 'chr5417', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40098), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40098), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40098), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40128), UNDEF(0x0), 'chr5417_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40128), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40128), UNDEF(0x0), FLOAT(-8.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40128), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40099), UNDEF(0x0), 'chr5005_c15', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40099), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40099), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(32), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40099), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), 'chr5323_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40100), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), 'chr0732', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40101), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), 'chr0732_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40102), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr0732_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40103), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr0445', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40104), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40105), UNDEF(0x0), 'chr5650_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40105), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40105), UNDEF(0x0), FLOAT(-16.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(31), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40105), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5720_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), 'chr0668_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40110), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40110), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40111), UNDEF(0x0), 'chr0448', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40111), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40111), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40111), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), 'chr5432', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40112), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40112), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40113), UNDEF(0x0), 'chr5312', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40113), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40113), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40113), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40114), UNDEF(0x0), 'chr0731_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40114), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40114), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40115), UNDEF(0x0), 'chr0662_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40115), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40115), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40116), UNDEF(0x0), 'chr5315_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40116), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40116), UNDEF(0x0), INT(-9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40116), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40117), UNDEF(0x0), 'e31evt04', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40117), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40117), UNDEF(0x0), INT(-13), UNDEF(0x0), INT(0), UNDEF(0x0), INT(38), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40118), UNDEF(0x0), 'chr0449', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40118), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40118), UNDEF(0x0), FLOAT(-10.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40118), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40119), UNDEF(0x0), 'chr0450', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40119), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40119), UNDEF(0x0), INT(-12), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40119), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40120), UNDEF(0x0), 'chr0451', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40120), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40120), UNDEF(0x0), FLOAT(-13.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40120), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40121), UNDEF(0x0), 'chr5113_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40121), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(34), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40122), UNDEF(0x0), 'chr5327_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40122), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40122), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40122), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40123), UNDEF(0x0), 'chr5112_c07', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40123), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40123), UNDEF(0x0), FLOAT(-1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40123), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), 'chr0456', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40124), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40124), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40125), UNDEF(0x0), 'chr0670b', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40125), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40125), UNDEF(0x0), FLOAT(-4.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40125), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40126), UNDEF(0x0), 'chr0452', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40126), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40126), UNDEF(0x0), INT(-6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40126), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40127), UNDEF(0x0), 'chr0112', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40127), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40127), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(35), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40127), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40129), UNDEF(0x0), 'chr5662', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40129), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(37), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40129), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40130), UNDEF(0x0), 'chr5662_c01', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40130), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40130), UNDEF(0x0), FLOAT(-7.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(38), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40130), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '～部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(-2), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a****.TK_Front'])
    CallFunction("chr_create", [INT(40001), 'chr0000', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40001), INT(0), INT(0), INT(0), INT(180)])
    Command("SetAnimation", [INT(40001), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40002), 'chr0662', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40002), FLOAT(-7.5), INT(0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40002), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40014), 'chr5685', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40014), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40014), INT(0), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40014), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40016), 'chr5876', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40016), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40016), FLOAT(-1.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40016), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40017), 'chr0758', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40017), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40017), INT(-3), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40017), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40107), 'chr0758_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40107), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40107), INT(-3), INT(0), INT(13), INT(180)])
    Command("SetAnimation", [INT(40107), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40018), 'chr0492', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40018), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40018), FLOAT(-4.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40018), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40019), 'chr0802', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40019), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40019), INT(-6), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40019), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40021), 'chr0755_c10', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40021), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40021), FLOAT(-7.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40021), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40022), 'etc0016', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40022), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40022), INT(-9), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40022), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40024), 'chr0438', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40024), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40024), FLOAT(-10.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40024), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40025), 'chr0421_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40025), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40025), INT(-12), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40025), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40026), 'chr0432', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40026), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40026), FLOAT(-13.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40026), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40027), 'chr0433', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40027), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40027), INT(-15), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40027), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40028), 'chr5418', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40028), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40028), FLOAT(-16.5), INT(0), INT(12), INT(180)])
    Command("SetAnimation", [INT(40028), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40029), 'chr5310', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40029), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40029), FLOAT(-16.5), INT(0), INT(13), INT(180)])
    Command("SetAnimation", [INT(40029), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40030), 'chr5419', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40030), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40030), INT(0), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40030), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40031), 'chr0434', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40031), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40031), FLOAT(-1.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40031), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40032), 'chr0435', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40032), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40032), INT(-3), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40032), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40033), 'chr5420', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40033), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40033), FLOAT(-4.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40033), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40034), 'chr0436', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40034), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40034), INT(-6), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40034), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40035), 'chr5421', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40035), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40035), FLOAT(-7.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40035), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40036), 'chr5410_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40036), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40036), FLOAT(-7.5), INT(0), INT(17), INT(180)])
    Command("SetAnimation", [INT(40036), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40037), 'chr0437', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40037), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40037), INT(-9), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40037), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40038), 'chr5422', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40038), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40038), FLOAT(-10.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40038), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40039), 'chr5423', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40039), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40039), INT(-12), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40039), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40040), 'chr5681', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40040), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40040), FLOAT(-13.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40040), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40041), 'chr5424', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40041), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40041), INT(-15), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40041), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40042), 'chr5425', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40042), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40042), FLOAT(-16.5), INT(0), INT(16), INT(180)])
    Command("SetAnimation", [INT(40042), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40043), 'chr0522', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40043), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40043), INT(0), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40043), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40044), 'chr5426', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40044), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40044), FLOAT(-1.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40044), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40045), 'chr0455', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40045), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40045), INT(-3), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40045), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40046), 'chr0455_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40046), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40046), FLOAT(-4.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40046), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40047), 'chr5804', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40047), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40047), INT(-6), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40047), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40048), 'chr5804_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40048), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40048), FLOAT(-7.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40048), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40049), 'etc0055', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40049), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40049), INT(-9), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40049), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40050), 'etc0056', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40050), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40050), FLOAT(-9.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40050), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40051), 'chr5796', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40051), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40051), FLOAT(-10.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40051), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40052), 'chr0866', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40052), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40052), INT(-12), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40052), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40053), 'chr5807', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40053), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40053), FLOAT(-13.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40053), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40054), 'chr5808', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40054), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40054), INT(-15), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40054), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40055), 'chr0440', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40055), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40055), FLOAT(-16.5), INT(0), INT(19), INT(180)])
    Command("SetAnimation", [INT(40055), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40056), 'chr0441', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40056), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40056), INT(0), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40056), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40057), 'chr0442', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40057), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40057), FLOAT(-1.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40057), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40058), 'chr0443', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40058), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40058), INT(-3), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40058), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40059), 'chr5428', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40059), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40059), FLOAT(-4.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40059), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40060), 'chr5409_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40060), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40060), INT(-6), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40060), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40108), 'chr5838', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40108), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40108), FLOAT(-6.75), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40108), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40061), 'chr0123_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40061), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40061), FLOAT(-7.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40061), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40062), 'chr0124_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40062), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40062), INT(-9), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40062), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40063), 'chr5121_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40063), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40063), FLOAT(-10.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40063), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40064), 'chr0126_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40064), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40064), INT(-12), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40064), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40065), 'chr0125_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40065), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40065), FLOAT(-13.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40065), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40065), INT(3), 'AniDetachEqu0317Megane', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40066), 'chr5122_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40066), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40066), INT(-15), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40066), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40067), 'chr0113_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40067), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40067), FLOAT(-16.5), INT(0), INT(22), INT(180)])
    Command("SetAnimation", [INT(40067), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40068), 'chr0303_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40068), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40068), INT(0), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40068), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40069), 'chr0123_c07', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40069), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40069), FLOAT(-1.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40069), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40070), 'chr0124_c07', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40070), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40070), INT(-3), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40070), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40071), 'chr5121_c07', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40071), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40071), FLOAT(-4.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40071), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40072), 'chr5325_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40072), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40072), INT(-6), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40072), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40073), 'chr5302_c04', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40073), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40073), FLOAT(-7.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40073), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40074), 'chr5114_c11', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40074), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40074), INT(-9), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40074), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40075), 'chr5120_c03', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40075), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40075), FLOAT(-10.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40075), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40109), 'chr5120', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40109), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40109), FLOAT(-11.25), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40109), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40076), 'chr0126_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40076), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40076), INT(-12), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40076), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40077), 'chr0125_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40077), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40077), FLOAT(-13.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40077), INT(2), 'AniWait', FLOAT(0.0)])
    Command("SetAnimation", [INT(40077), INT(3), 'AniDetachEqu0317Megane', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40078), 'chr5122_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40078), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40078), INT(-15), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40078), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40079), 'chr0123_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40079), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40079), FLOAT(-16.5), INT(0), INT(25), INT(180)])
    Command("SetAnimation", [INT(40079), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40080), 'chr5121_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40080), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40080), INT(0), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40080), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40081), 'chr5433', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40081), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40081), FLOAT(-1.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40081), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40082), 'chr5433_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40082), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40082), FLOAT(-1.5), INT(0), INT(29), INT(180)])
    Command("SetAnimation", [INT(40082), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40083), 'chr0782_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40083), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40083), INT(-3), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40083), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40084), 'chr0503_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40084), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40084), FLOAT(-4.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40084), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40085), 'chr0668_c03', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40085), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40085), INT(-6), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40085), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40086), 'chr0795_c03', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40086), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40086), FLOAT(-7.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40086), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40087), 'chr0795_c04', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40087), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40087), INT(-9), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40087), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40088), 'chr0728', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40088), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40088), FLOAT(-10.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40088), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40089), 'chr0728_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40089), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40089), INT(-12), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40089), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40090), 'chr5685_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40090), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40090), FLOAT(-13.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40090), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40091), 'chr5685_c03', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40091), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40091), INT(-15), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40091), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40092), 'chr5685_c04', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40092), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40092), FLOAT(-16.5), INT(0), INT(28), INT(180)])
    Command("SetAnimation", [INT(40092), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40093), 'chr5685_c05', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40093), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40093), INT(0), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40093), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40094), 'chr5685_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40094), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40094), FLOAT(-1.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40094), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40095), 'chr0428_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40095), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40095), INT(-3), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40095), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40096), 'chr0428_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40096), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40096), FLOAT(-4.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40096), INT(2), 'AniEv47045', FLOAT(0.0)])
    Command("SetAnimation", [INT(40096), INT(3), 'AniAttachEqu0475', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40097), 'chr0400_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40097), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40097), INT(-6), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40097), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40098), 'chr5417', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40098), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40098), FLOAT(-7.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40098), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40128), 'chr5417_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40128), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40128), FLOAT(-8.25), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40128), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40099), 'chr5005_c15', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40099), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40099), FLOAT(-7.5), INT(0), INT(32), INT(180)])
    Command("SetAnimation", [INT(40099), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40100), 'chr5323_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40100), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40100), INT(-9), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40100), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40101), 'chr0732', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40101), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40101), FLOAT(-10.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40101), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40102), 'chr0732_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40102), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40102), INT(-12), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40102), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40103), 'chr0732_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40103), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(-13.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40103), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40104), 'chr0445', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40104), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40104), INT(-15), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40104), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40105), 'chr5650_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40105), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40105), FLOAT(-16.5), INT(0), INT(31), INT(180)])
    Command("SetAnimation", [INT(40105), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40106), 'chr5720_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40106), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40106), INT(0), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40106), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40110), 'chr0668_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40110), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40110), FLOAT(-1.5), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40110), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40111), 'chr0448', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40111), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40111), INT(-3), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40111), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40112), 'chr5432', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40112), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40112), FLOAT(-4.5), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40112), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40113), 'chr5312', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40113), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40113), FLOAT(-4.5), INT(0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40113), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40114), 'chr0731_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40114), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40114), INT(-6), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40114), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40115), 'chr0662_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40115), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40115), FLOAT(-7.5), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40115), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40116), 'chr5315_c07', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40116), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40116), INT(-9), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40116), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40117), 'e31evt04', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40117), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40117), INT(-13), INT(0), INT(38), INT(180)])
    CallFunction("chr_create", [INT(40118), 'chr0449', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40118), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40118), FLOAT(-10.5), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40118), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40119), 'chr0450', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40119), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40119), INT(-12), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40119), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40120), 'chr0451', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40120), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40120), FLOAT(-13.5), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40120), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40121), 'chr5113_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40121), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40121), INT(-15), INT(0), INT(34), INT(180)])
    Command("SetAnimation", [INT(40121), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40122), 'chr5327_c02', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40122), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40122), INT(0), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40122), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40123), 'chr5112_c07', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40123), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40123), FLOAT(-1.5), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40123), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40124), 'chr0456', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40124), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40124), INT(-3), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40124), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40125), 'chr0670b', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40125), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40125), FLOAT(-4.5), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40125), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40126), 'chr0452', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40126), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40126), INT(-6), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40126), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40127), 'chr0112', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40127), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40127), INT(-3), INT(0), INT(35), INT(180)])
    Command("SetAnimation", [INT(40127), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40129), 'chr5662', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40129), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40129), FLOAT(-7.5), INT(0), INT(37), INT(180)])
    Command("SetAnimation", [INT(40129), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40130), 'chr5662_c01', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40130), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40130), FLOAT(-7.5), INT(0), INT(38), INT(180)])
    Command("SetAnimation", [INT(40130), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9c34
    set_current_function("TK_Front")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr9993', UNDEF(0x0), 'AniWalk', UNDEF(0x0)],
    )

#Instructions TK_Front

    CallFunction("motionTest", ['chr9993', 'AniWalk', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9c5e
    set_current_function("motionTest")
    add_struct(
	id = 10,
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
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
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
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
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