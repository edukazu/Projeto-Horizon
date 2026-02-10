from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a2000",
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

#-------------------------
#original file addr: 0xbe4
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
#original file addr: 0xc0e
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
#original file addr: 0xc29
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
#original file addr: 0xc53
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
#original file addr: 0xc78
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc81
    set_current_function("Reinit")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9997', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-17.91699981689453), UNDEF(0x0), FLOAT(-3.351999282836914), UNDEF(0x0), FLOAT(23.717994689941406), UNDEF(0x0), FLOAT(-38.4639892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'chr9997', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), FLOAT(-19.271995544433594), UNDEF(0x0), FLOAT(-3.8489999771118164), UNDEF(0x0), FLOAT(25.16199493408203), UNDEF(0x0), FLOAT(-2.871999740600586), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr9997', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), FLOAT(-34.45298767089844), UNDEF(0x0), FLOAT(-3.096999168395996), UNDEF(0x0), FLOAT(14.600997924804688), UNDEF(0x0), FLOAT(77.84298706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'chr9997', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), FLOAT(-33.493988037109375), UNDEF(0x0), FLOAT(-3.1429996490478516), UNDEF(0x0), FLOAT(14.882999420166016), UNDEF(0x0), FLOAT(-88.72799682617188), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40003), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'chr9996', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), FLOAT(-3.939999580383301), UNDEF(0x0), FLOAT(-1.304999828338623), UNDEF(0x0), FLOAT(52.201995849609375), UNDEF(0x0), FLOAT(-124.80899047851562), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40004), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'chr9996', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), FLOAT(5.190999984741211), UNDEF(0x0), FLOAT(-0.8599998950958252), UNDEF(0x0), FLOAT(20.41899871826172), UNDEF(0x0), FLOAT(-165.60400390625), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40005), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'chr9996', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), FLOAT(-34.69999694824219), UNDEF(0x0), FLOAT(1.1299996376037598), UNDEF(0x0), FLOAT(-24.099998474121094), UNDEF(0x0), FLOAT(55.66999816894531), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40006), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'chr9996', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), FLOAT(62.59999084472656), UNDEF(0x0), FLOAT(2.049999237060547), UNDEF(0x0), FLOAT(-25.15599822998047), UNDEF(0x0), FLOAT(-111.34799194335938), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40007), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'chr9995', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), FLOAT(29.25499725341797), UNDEF(0x0), FLOAT(2.799999237060547), UNDEF(0x0), FLOAT(-13.674999237060547), UNDEF(0x0), FLOAT(-30.479995727539062), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40008), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'chr9995', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), FLOAT(-26.440994262695312), UNDEF(0x0), FLOAT(-2.503999710083008), UNDEF(0x0), FLOAT(15.167999267578125), UNDEF(0x0), FLOAT(110.98699951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40009), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'chr9995', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), FLOAT(-24.566993713378906), UNDEF(0x0), FLOAT(-3.09999942779541), UNDEF(0x0), FLOAT(17.509994506835938), UNDEF(0x0), FLOAT(-56.32798767089844), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40010), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'chr9995', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), FLOAT(2.9019994735717773), UNDEF(0x0), FLOAT(2.7079992294311523), UNDEF(0x0), FLOAT(-29.420997619628906), UNDEF(0x0), FLOAT(-99.64599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40011), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'chr9994', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), FLOAT(-37.55400085449219), UNDEF(0x0), FLOAT(-2.7629995346069336), UNDEF(0x0), FLOAT(9.31399917602539), UNDEF(0x0), FLOAT(64.45797729492188), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40012), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'chr9994', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), FLOAT(14.352996826171875), UNDEF(0x0), FLOAT(2.4010000228881836), UNDEF(0x0), FLOAT(-50.21299743652344), UNDEF(0x0), FLOAT(-51.201995849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40013), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'chr9994', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), FLOAT(25.860000610351562), UNDEF(0x0), FLOAT(-0.46399998664855957), UNDEF(0x0), FLOAT(2.4029998779296875), UNDEF(0x0), FLOAT(43.67698669433594), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40014), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), 'chr9994', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), FLOAT(-18.445999145507812), UNDEF(0x0), FLOAT(-3.844999313354492), UNDEF(0x0), FLOAT(26.82599639892578), UNDEF(0x0), FLOAT(-167.3609619140625), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(40015), UNDEF(0x0), 'default', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '村的な何か')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_create", [INT(40000), 'chr9997', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40000), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-17.91699981689453), FLOAT(-3.351999282836914), FLOAT(23.717994689941406), FLOAT(-38.4639892578125)])
    CallFunction("chr_play_animeclip", [INT(40000), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40001), 'chr9997', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40001), FLOAT(-19.271995544433594), FLOAT(-3.8489999771118164), FLOAT(25.16199493408203), FLOAT(-2.871999740600586)])
    CallFunction("chr_play_animeclip", [INT(40001), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40002), 'chr9997', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40002), FLOAT(-34.45298767089844), FLOAT(-3.096999168395996), FLOAT(14.600997924804688), FLOAT(77.84298706054688)])
    CallFunction("chr_play_animeclip", [INT(40002), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40003), 'chr9997', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40003), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40003), FLOAT(-33.493988037109375), FLOAT(-3.1429996490478516), FLOAT(14.882999420166016), FLOAT(-88.72799682617188)])
    CallFunction("chr_play_animeclip", [INT(40003), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40004), 'chr9996', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40004), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40004), FLOAT(-3.939999580383301), FLOAT(-1.304999828338623), FLOAT(52.201995849609375), FLOAT(-124.80899047851562)])
    CallFunction("chr_play_animeclip", [INT(40004), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40005), 'chr9996', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40005), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40005), FLOAT(5.190999984741211), FLOAT(-0.8599998950958252), FLOAT(20.41899871826172), FLOAT(-165.60400390625)])
    CallFunction("chr_play_animeclip", [INT(40005), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40006), 'chr9996', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40006), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40006), FLOAT(-34.69999694824219), FLOAT(1.1299996376037598), FLOAT(-24.099998474121094), FLOAT(55.66999816894531)])
    CallFunction("chr_play_animeclip", [INT(40006), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40007), 'chr9996', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40007), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40007), FLOAT(62.59999084472656), FLOAT(2.049999237060547), FLOAT(-25.15599822998047), FLOAT(-111.34799194335938)])
    CallFunction("chr_play_animeclip", [INT(40007), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40008), 'chr9995', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40008), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40008), FLOAT(29.25499725341797), FLOAT(2.799999237060547), FLOAT(-13.674999237060547), FLOAT(-30.479995727539062)])
    CallFunction("chr_play_animeclip", [INT(40008), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40009), 'chr9995', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40009), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40009), FLOAT(-26.440994262695312), FLOAT(-2.503999710083008), FLOAT(15.167999267578125), FLOAT(110.98699951171875)])
    CallFunction("chr_play_animeclip", [INT(40009), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40010), 'chr9995', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40010), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40010), FLOAT(-24.566993713378906), FLOAT(-3.09999942779541), FLOAT(17.509994506835938), FLOAT(-56.32798767089844)])
    CallFunction("chr_play_animeclip", [INT(40010), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40011), 'chr9995', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40011), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40011), FLOAT(2.9019994735717773), FLOAT(2.7079992294311523), FLOAT(-29.420997619628906), FLOAT(-99.64599609375)])
    CallFunction("chr_play_animeclip", [INT(40011), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40012), 'chr9994', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40012), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40012), FLOAT(-37.55400085449219), FLOAT(-2.7629995346069336), FLOAT(9.31399917602539), FLOAT(64.45797729492188)])
    CallFunction("chr_play_animeclip", [INT(40012), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40013), 'chr9994', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40013), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40013), FLOAT(14.352996826171875), FLOAT(2.4010000228881836), FLOAT(-50.21299743652344), FLOAT(-51.201995849609375)])
    CallFunction("chr_play_animeclip", [INT(40013), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40014), 'chr9994', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40014), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40014), FLOAT(25.860000610351562), FLOAT(-0.46399998664855957), FLOAT(2.4029998779296875), FLOAT(43.67698669433594)])
    CallFunction("chr_play_animeclip", [INT(40014), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40015), 'chr9994', '', INT(0)])
    CallFunction("chr_set_flag", [INT(40015), or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [INT(40015), FLOAT(-18.445999145507812), FLOAT(-3.844999313354492), FLOAT(26.82599639892578), FLOAT(-167.3609619140625)])
    CallFunction("chr_play_animeclip", [INT(40015), 'default', FLOAT(0.0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()