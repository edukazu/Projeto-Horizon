from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1033",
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
	name= "TK_Chr5008_TestMotion",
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
	name= "chr_wait_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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

#-------------------------
#original file addr: 0xe98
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
#original file addr: 0xeae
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
#original file addr: 0xed8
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
#original file addr: 0xef3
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
#original file addr: 0xf0e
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
#original file addr: 0xf38
    set_current_function("chr_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(25), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip

    Command("Cmd_characters_19", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf53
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
#original file addr: 0xf78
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
#original file addr: 0xf93
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf9c
    set_current_function("Reinit")
    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(-3), UNDEF(0x0), INT(0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1033.TK_Chr5008_TestMotion', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'chr5008', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'chr0009', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), FLOAT(-1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'btl_wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'chr5008', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr0113', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), FLOAT(12.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), FLOAT(10.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr5302', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), FLOAT(11.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr5302_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), FLOAT(12.39999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr5110', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(14.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'chr5007', UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), FLOAT(13.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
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
    CallFunction("chr_set_pos", [INT(40000), INT(-3), INT(0), INT(8), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1033.TK_Chr5008_TestMotion'])
    CallFunction("chr_create", [INT(40010), 'chr5008', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40010), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40010), FLOAT(-0.5), FLOAT(1.3999996185302734), FLOAT(5.0), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40010), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40011), 'chr0000', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40011), or1(INT(4), INT(8))])
    CallFunction("chr_reset_flag", [INT(40011), INT(256)])
    CallFunction("chr_set_pos", [INT(40011), INT(0), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40011), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40012), 'chr0009', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40012), or1(INT(4), INT(8))])
    CallFunction("chr_reset_flag", [INT(40012), INT(256)])
    CallFunction("chr_set_pos", [INT(40012), FLOAT(-1.1999998092651367), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40012), 'btl_wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40013), 'chr5008', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40013), or1(INT(4), INT(8))])
    CallFunction("chr_reset_flag", [INT(40013), INT(256)])
    CallFunction("chr_set_pos", [INT(40013), FLOAT(-2.0), FLOAT(1.3999996185302734), FLOAT(5.0), INT(180)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniWait'])
    CallFunction("chr_create", [INT(40005), 'chr0113', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40005), FLOAT(12.0), INT(0), FLOAT(2.5), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40005), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40009), 'chr5001', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40009), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40009), INT(10), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40009), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40006), 'chr5112', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40006), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40006), FLOAT(10.799999237060547), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40006), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40002), 'chr5302', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40002), FLOAT(11.599998474121094), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40002), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40003), 'chr5302_c00', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40003), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40003), FLOAT(12.39999771118164), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40003), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40007), 'chr5110', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40007), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40007), FLOAT(14.0), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40007), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40008), 'chr5007', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40008), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40008), FLOAT(13.199996948242188), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40008), 'wait', INT(0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1795
    set_current_function("TK_Chr5008_TestMotion")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'turn_r', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'turn_l', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait_action2', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWalk', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniStopWalk', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniStopRun', UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'wait_action', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40013), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions TK_Chr5008_TestMotion

    CallFunction("chr_play_animeclip", [INT(40013), 'turn_r', INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40013), 'turn_l', INT(0), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait', INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(50)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait_action2', FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait', INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(50)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniWalk'])
    CallFunction("wait_f", [INT(100)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniStopWalk'])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait', INT(0), INT(0), INT(0)])
    CallFunction("wait_f", [INT(30)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniRun'])
    CallFunction("wait_f", [INT(80)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniStopRun'])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniWait'])
    CallFunction("wait_f", [INT(50)])
    CallFunction("chr_play_animeclip", [INT(40013), 'wait_action', FLOAT(0.19999998807907104), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip", [INT(40013), INT(0)])
    Command("SetAnimation", [INT(40013), INT(2), 'AniWait', FLOAT(0.19999998807907104), FLOAT(1.0), INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()