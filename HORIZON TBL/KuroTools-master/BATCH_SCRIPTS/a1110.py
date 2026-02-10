from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1110",
	varin= [['lastMenuSel', UNDEF(0x0)],['oldAsset', UNDEF(0x1)],['lastDadaChr', UNDEF(0x1)]],
	varout= [],
    )
    add_function(
	name= "DadaPlay0603",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0603_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0604",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0605",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0609",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0612",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0622",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0626",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0710",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0714",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0721",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0731",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0804",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0806",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlayMotion",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa), UNDEF(0xa)],
	output_args = [INT(0), INT(0), '', '', '', '', '', '', '', ''],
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
	name= "PlayAniEv03025",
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
	name= "camera_lookat",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "chr_set_animeclip_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "debug_wait",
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
	name= "wait_f",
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
#original file addr: 0x158d0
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
#original file addr: 0x158e6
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
#original file addr: 0x158fc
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
#original file addr: 0x15926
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
#original file addr: 0x15941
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
#original file addr: 0x1595c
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
#original file addr: 0x15986
    set_current_function("chr_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_speed

    Command("Cmd_characters_1B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159a6
    set_current_function("camera_lookat")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat

    Command("Cmd_camera_00", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159d5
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
#original file addr: 0x159e2
    set_current_function("debug_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

#Instructions debug_wait

    Command("Cmd_unknown_4_06", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x159ef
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
#original file addr: 0x15a14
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
#original file addr: 0x15a2a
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
#original file addr: 0x15a41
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
#original file addr: 0x15a62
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
#original file addr: 0x15a7d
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
#original file addr: 0x15aa7
    set_current_function("TALK_END")
    add_struct(
	id = 33,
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
#original file addr: 0x15af0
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
#original file addr: 0x15af9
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
#original file addr: 0x15b1e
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
#original file addr: 0x15b3e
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
#original file addr: 0x15b68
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
#original file addr: 0x15b7e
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
#original file addr: 0x15b90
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
#original file addr: 0x15ba2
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
#original file addr: 0x15bbd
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
#original file addr: 0x15bcf
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15bd8
    set_current_function("Reinit")
    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1110.TKFront', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'イベントモーション確認部屋です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), INT(0), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(2), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1110.TKFront'])
    CallFunction("chr_create", [INT(40002), 'chr0000', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40002), INT(10), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40002), 'wait', INT(0), INT(1), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15d15
    set_current_function("TKFront")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Test', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 03', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'For Dada Sink 06/04/2004', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 05', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 09', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 12', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 22', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for 06/26/06', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for July 10', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Summary of party character jumping motions', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Simultaneous playback of party character jumping motions', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Summary of Qasim Bombardment Motion', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for July 31', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hunters (swords) Put away weapons', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Weapons takedown list for 08.06.08', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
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

    Label("Loc_21")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Teste', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 03 de Junho', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 03 de Junho', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Para Sinc. de Dados 04/06/2004', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 05 de Junho', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 09 de Junho', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 12 de Junho', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 22 de Junho', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 26/06/06', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 10 de Julho', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Resumo dos movimentos de pulo dos personagens do grupo', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Reprodução simultânea dos movimentos de pulo dos personagens do grupo', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Resumo do Movimento de Bombardeio do Qasim', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 31 de Julho', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Caçadores (espadas) Guardar armas', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Lista de remoção de armas para 08.06.08', INT(15)])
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
    AssignVar("VAR_3", 'test')
    POP2(1)

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("DadaPlay0603", [])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("DadaPlay0603_2", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("DadaPlay0604", [])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("DadaPlay0605", [])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("DadaPlay0609", [])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("DadaPlay0612", [])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_0"), INT(7)))
    CallFunction("DadaPlay0622", [])

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("VAR_0"), INT(8)))
    CallFunction("DadaPlay0626", [])

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_0"), INT(9)))
    CallFunction("DadaPlay0710", [])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_0"), INT(10)))
    CallFunction("DadaPlay0714", [])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_0"), INT(11)))
    CallFunction("PlayAniEv03025", [])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("DadaPlay0721", [])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_0"), INT(13)))
    CallFunction("DadaPlay0731", [])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_0"), INT(14)))
    CallFunction("DadaPlay0804", [])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_0"), INT(15)))
    CallFunction("DadaPlay0806", [])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_2"), INT(0)))
    POP(4)
    JUMP('Loc_2')

    Label("Loc_20")

    POP(4)
    JUMP('Loc_21')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x16296
    set_current_function("motionTest")
    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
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
	id = 45,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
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
    JumpWhenFalse("Loc_22", nonequal(Load32(1), LoadVar("PARAM_2")))
    CallFunction("chr_release", [INT(40001)])
    CallFunction("chr_create", [INT(40001), LoadVar("PARAM_2"), '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40001), INT(256)])
    CallFunction("chr_set_pos", [INT(40001), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])

    Label("Loc_22")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    STORE32(1)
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
#-------------------------
#original file addr: 0x164ea
    set_current_function("DadaPlayMotion")
    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions DadaPlayMotion

    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    CallFunction("chr_set_flag", [INT(65533), or1(INT(2), INT(4))])
    AssignVar("VAR_12", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(1)])
    AssignVar("VAR_13", LoadResult(0))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    AssignVar("VAR_13", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(2)])
    AssignVar("VAR_14", LoadResult(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    AssignVar("VAR_14", UNDEF(0x0))
    CallFunction("chr_info", [INT(65534), INT(3)])
    AssignVar("VAR_15", LoadResult(0))
    SetVarToAnotherVarValue("VAR_14", input="VAR_15")
    AssignVar("VAR_15", UNDEF(0x0))
    AssignVar("VAR_16", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_15", input="VAR_16")
    JumpWhenFalse("Loc_23", nonequal(Load32(2), LoadVar("PARAM_11")))
    JumpWhenFalse("Loc_24", nonequal(Load32(2), ''))
    CallFunction("chr_release", [LoadVar("VAR_15")])

    Label("Loc_24")

    CallFunction("chr_create", [LoadVar("VAR_15"), LoadVar("PARAM_11"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_15"), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_15"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_15"), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])
    AssignVar("VAR_16", LoadVar("PARAM_11"))
    STORE32(2)

    Label("Loc_23")

    JumpWhenFalse("Loc_25", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(1)), LoadVar("PARAM_2"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(1)), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(2)), LoadVar("PARAM_1"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(2)), LoadVar("VAR_12"), LoadVar("VAR_13"), subtract(LoadVar("VAR_14"), FLOAT(0.7999999523162842)), INT(0)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(3)), LoadVar("PARAM_0"), '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(3)), LoadVar("VAR_12"), add(LoadVar("VAR_13"), FLOAT(0.7799999713897705)), subtract(LoadVar("VAR_14"), FLOAT(0.44999992847442627)), INT(0)])

    Label("Loc_27")

    AssignVar("VAR_16", LoadVar("PARAM_10"))
    AssignVar("VAR_17", ' ')
    AssignVar("VAR_18", LoadVar("PARAM_8"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_28", nonequal(LoadVar("PARAM_7"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_7")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_7"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", nonequal(LoadVar("PARAM_6"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_6")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), INT(1)])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", nonequal(LoadVar("PARAM_4"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_4")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_4"), INT(-1), INT(1), INT(1)])

    Label("Loc_30")

    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_10")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_10"), INT(-1), INT(1), or1(LoadVar("PARAM_9"), INT(1))])
    AssignVar("VAR_16", UNDEF(0x0))
    AssignVar("VAR_17", INT(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_create", [INT(0), INT(0), INT(0), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Próximo', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Novamente', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Voltar', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Fim', INT(3)])
    CallFunction("menu_open", [INT(0), INT(0), INT(800), INT(1), ''])
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_17", LoadResult(0))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_31", LoadResult(0))
    AssignVar("VAR_17", INT(3))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")

    Label("Loc_31")

    JumpWhenFalse("Loc_32", nonequal(LoadVar("PARAM_5"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_5")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_5")])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", nonequal(LoadVar("PARAM_3"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_3")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_3")])

    Label("Loc_33")

    CallFunction("chr_reset_flag", [INT(65533), or1(INT(2), INT(4))])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    JumpWhenFalse("Loc_34", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(1))])

    Label("Loc_34")

    JumpWhenFalse("Loc_35", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(2))])

    Label("Loc_35")

    JumpWhenFalse("Loc_36", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(3))])

    Label("Loc_36")

    AssignVar("VAR_17", LoadVar("VAR_16"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x16bfc
    set_current_function("DadaPlay0603")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : アーロン ： 腕を回して体の調子を確かめる AniMovIdleKatamawasiから移植', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv00040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般男性 ： 仰向けに倒れ死ぬ\u3000Mixamo「Death Falling Backwards」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv03560', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : アニエス ： ジョウロで水をやっている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : アニエス ： ジョウロを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : ヴァルター ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： アクビをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleAkubi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 汗をぬぐう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleAsenugui', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 臆病者', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBibiri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： 物色する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBussyoku', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： 物色する2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBussyoku2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： 手を叩いて客引き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleClap', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： 嬉しそうな人', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHappy', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： 嬉しそうな人2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHappy2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般男性 ： ひそひそ話', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHisohiso', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： イライラする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleIraira', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般男性 ： 気取り思案', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKIdori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般男性 ： 壁に寄り掛かる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : 一般男性 ： 壁に寄り掛かる2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : 一般男性 ： 壁に寄り掛かる3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : 一般男性 ： 壁に手をつく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenite', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 : 一般男性 ： 壁に手をつく2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenitel', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : 一般男性 ： 壁に手をつく3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenitel2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : 一般男性 ： 肩を回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKatamawasi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : 一般男性 ： 拳法の動き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKenpou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : 一般男性 ： 拳法の動き2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKenpou2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : 一般男性 ： 悔しがる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKuyasigaru', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : 一般男性 ： 不審者', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKyorokyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : 一般男性 ： 遠くを見る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleLook', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : 一般男性 ： 近くを見る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleLook2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : 一般男性 ： ネイルを気にする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNail', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : 一般男性 ： ノリノリ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNorinori_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : 一般男性 ： 大笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOowarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般男性 ： 腰が曲がった立ち2(chr0319 ギエン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0319', UNDEF(0x0), 'AniMobIdleOtosiyori2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : 一般男性 ： 腰が曲がった立ち3(chr0319_c00 ギエン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0319_c00', UNDEF(0x0), 'AniMobIdleOtosiyori3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : 一般男性 ： 応援している2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : 一般男性 ： 応援している3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : 一般男性 ： いじける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSad', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : 一般男性 ： 諭す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSatosu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : 一般男性 ： 背伸び立ち(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSenobi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : 一般男性 ： 歌う', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSing', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : 一般男性 ： ソワソワする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： ストレッチをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleStrech', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： おしゃべり2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： おしゃべり3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '53 : 一般男性 ： おしゃべり4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '54 : 一般男性 ： おしゃべり5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk5', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '55 : 一般男性 ： 手すりに手を置く3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTesuri3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '56 : 一般男性 ： 手すりに手を置く4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTesuri4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '57 : 一般男性 ： 手うちわで扇ぐ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTeutiwa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '58 : 一般男性 ： 両手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTewohuru', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '59 : 一般男性 ： チンピラ2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTinpira2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '60 : 一般男性 ： チンピラ3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTinpira3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '61 : 一般男性 ： 疲れている人', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTukareta', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '62 : 一般男性 ： うなづく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleUnazuku', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '63 : 一般男性 ： うなづく2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleUnazuku2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '64 : 一般男性 ： モブ待機', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '65 : 一般男性 ： モブ待機2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '66 : 一般男性 ： モブ待機3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '67 : 一般男性 ： モブ待機4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '68 : 一般男性 ： モブ待機5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait5', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '69 : 一般男性 ： モブ待機6', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait6', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '70 : 一般男性 ： モブ待機7', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait7', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '71 : 一般男性 ： 寄っていけ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleYotteike', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '72 : 一般男性 ： ゆらゆらする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleYurayura', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '73 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '74 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '75 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '76 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '77 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '78 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '79 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyoroyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '80 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '81 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '82 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '83 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '84 : 一般男性 ： 壁に背をつけ寝そべる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitNesoberu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '85 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '86 : 一般男性 ： 整備中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '87 : 一般男性 ： 整備中2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '88 : 一般男性 ： 整備中3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '89 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '90 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '91 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '92 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '93 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '94 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : アーロン ： 腕を回して体の調子を確かめる AniMovIdleKatamawasiから移植', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv00040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般男性 ： 仰向けに倒れ死ぬ\u3000Mixamo「Death Falling Backwards」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv03560', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : アニエス ： ジョウロで水をやっている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : アニエス ： ジョウロを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : ヴァルター ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0113', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： アクビをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleAkubi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 汗をぬぐう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleAsenugui', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 臆病者', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBibiri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： 物色する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBussyoku', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： 物色する2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleBussyoku2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： 手を叩いて客引き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleClap', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： 嬉しそうな人', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHappy', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： 嬉しそうな人2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHappy2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般男性 ： ひそひそ話', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleHisohiso', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： イライラする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleIraira', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般男性 ： 気取り思案', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKIdori', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般男性 ： 壁に寄り掛かる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : 一般男性 ： 壁に寄り掛かる2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : 一般男性 ： 壁に寄り掛かる3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenise3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : 一般男性 ： 壁に手をつく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenite', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 : 一般男性 ： 壁に手をつく2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenitel', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : 一般男性 ： 壁に手をつく3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKabenitel2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : 一般男性 ： 肩を回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKatamawasi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : 一般男性 ： 拳法の動き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKenpou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : 一般男性 ： 拳法の動き2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKenpou2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : 一般男性 ： 悔しがる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKuyasigaru', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : 一般男性 ： 不審者', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleKyorokyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : 一般男性 ： 遠くを見る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleLook', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : 一般男性 ： 近くを見る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleLook2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : 一般男性 ： ネイルを気にする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNail', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : 一般男性 ： ノリノリ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleNorinori_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : 一般男性 ： 大笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOowarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般男性 ： 腰が曲がった立ち2(chr0319 ギエン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0319', UNDEF(0x0), 'AniMobIdleOtosiyori2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : 一般男性 ： 腰が曲がった立ち3(chr0319_c00 ギエン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0319_c00', UNDEF(0x0), 'AniMobIdleOtosiyori3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : 一般男性 ： 応援している2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : 一般男性 ： 応援している3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleOuen3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : 一般男性 ： いじける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSad', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : 一般男性 ： 諭す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSatosu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : 一般男性 ： 背伸び立ち(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSenobi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : 一般男性 ： 歌う', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSing', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : 一般男性 ： ソワソワする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： ストレッチをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleStrech', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： おしゃべり2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： おしゃべり3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '53 : 一般男性 ： おしゃべり4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '54 : 一般男性 ： おしゃべり5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTalk5', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '55 : 一般男性 ： 手すりに手を置く3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTesuri3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '56 : 一般男性 ： 手すりに手を置く4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTesuri4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '57 : 一般男性 ： 手うちわで扇ぐ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTeutiwa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '58 : 一般男性 ： 両手を振る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTewohuru', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '59 : 一般男性 ： チンピラ2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTinpira2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '60 : 一般男性 ： チンピラ3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTinpira3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '61 : 一般男性 ： 疲れている人', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleTukareta', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '62 : 一般男性 ： うなづく', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleUnazuku', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '63 : 一般男性 ： うなづく2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleUnazuku2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '64 : 一般男性 ： モブ待機', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '65 : 一般男性 ： モブ待機2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '66 : 一般男性 ： モブ待機3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '67 : 一般男性 ： モブ待機4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait4', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '68 : 一般男性 ： モブ待機5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait5', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '69 : 一般男性 ： モブ待機6', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait6', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '70 : 一般男性 ： モブ待機7', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleWait7', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '71 : 一般男性 ： 寄っていけ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleYotteike', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '72 : 一般男性 ： ゆらゆらする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobIdleYurayura', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '73 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '74 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '75 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '76 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '77 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '78 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '79 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyoroyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '80 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '81 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '82 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '83 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '84 : 一般男性 ： 壁に背をつけ寝そべる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitNesoberu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '85 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '86 : 一般男性 ： 整備中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '87 : 一般男性 ： 整備中2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '88 : 一般男性 ： 整備中3', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSeibi3', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '89 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '90 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '91 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '92 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '93 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '94 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0603

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_137")

    JumpWhenFalse("Loc_37", lowerthan(LoadVar("VAR_0"), INT(95)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_38", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['0 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00015', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_38")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_39", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : アーロン ： 腕を回して体の調子を確かめる AniMovIdleKatamawasiから移植'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv00040', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_39")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_40", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : 一般男性 ： 仰向けに倒れ死ぬ\u3000Mixamo「Death Falling Backwards」'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv03560', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_40")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_41", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_41")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_42", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv43520', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_42")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_43", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : アニエス ： ジョウロで水をやっている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv43525', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_43")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_44", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : アニエス ： ジョウロを持っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv43530', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_44")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_45", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : ヴァン ： 車の運転席から降りる Mixamo「Exiting Car」'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_45")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_46", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : アサルトフレーム ： 悪あがきの砲撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82110', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_46")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_47", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : ヴァルター ： 戦闘待機から待機になる'])
    CallFunction("DadaPlayMotion", ['chr0113', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_47")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_48", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : ベルガルド ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_48")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_49", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : ベルガルド ： 導力バイクに跨って停止中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_49")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_50", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : 一般男性 ： アクビをする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleAkubi', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_50")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_51", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : 一般男性 ： 汗をぬぐう'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleAsenugui', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_51")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : 一般男性 ： 臆病者'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleBibiri', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_52")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_53", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : 一般男性 ： 物色する'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleBussyoku', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_53")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : 一般男性 ： 物色する2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleBussyoku2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_54")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : 一般男性 ： 手を叩いて客引き'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleClap', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_55")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['18 : 一般男性 ： 嬉しそうな人'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleHappy', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_56")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['19 : 一般男性 ： 嬉しそうな人2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleHappy2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_57")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['20 : 一般男性 ： ひそひそ話'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleHisohiso', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_58")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_59", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['21 : 一般男性 ： イライラする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleIraira', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_59")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_60", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['22 : 一般男性 ： 気取り思案'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKIdori', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_60")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['23 : 一般男性 ： 壁に寄り掛かる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenise', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_61")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_62", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['24 : 一般男性 ： 壁に寄り掛かる2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenise2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_62")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_63", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['25 : 一般男性 ： 壁に寄り掛かる3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenise3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_63")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_64", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['26 : 一般男性 ： 壁に手をつく'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenite', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_64")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['27 : 一般男性 ： 壁に手をつく2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenitel', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_65")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_66", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['28 : 一般男性 ： 壁に手をつく3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKabenitel2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_66")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['29 : 一般男性 ： 肩を回す'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKatamawasi', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_67")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_68", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['30 : 一般男性 ： 拳法の動き'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKenpou', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_68")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['31 : 一般男性 ： 拳法の動き2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKenpou2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_69")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['32 : 一般男性 ： 悔しがる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKuyasigaru', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_70")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['33 : 一般男性 ： 不審者'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleKyorokyoro', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_71")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['34 : 一般男性 ： 遠くを見る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleLook', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_72")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_73", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['35 : 一般男性 ： 近くを見る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleLook2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_73")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_74", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['36 : 一般男性 ： ネイルを気にする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleNail', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_74")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_75", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['37 : 一般男性 ： ノリノリ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleNorinori_2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_75")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_76", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['38 : 一般男性 ： 大笑い'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOowarai', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_76")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_77", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['39 : 一般男性 ： 腰が曲がった立ち2(chr0319 ギエン)'])
    CallFunction("DadaPlayMotion", ['chr0319', 'AniMobIdleOtosiyori2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_77")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['40 : 一般男性 ： 腰が曲がった立ち3(chr0319_c00 ギエン)'])
    CallFunction("DadaPlayMotion", ['chr0319_c00', 'AniMobIdleOtosiyori3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_78")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_79", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['41 : 一般男性 ： 応援している2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOuen2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_79")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_80", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['42 : 一般男性 ： 応援している3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleOuen3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_80")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_81", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['43 : 一般男性 ： いじける'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSad', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_81")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_82", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['44 : 一般男性 ： 諭す'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSatosu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_82")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['45 : 一般男性 ： 背伸び立ち(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSenobi', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_83")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['46 : 一般男性 ： 頭を抱える'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleShock', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_84")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['47 : 一般男性 ： 歌う'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSing', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_85")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['48 : 一般男性 ： ソワソワする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleSowasowa', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_86")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_87", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['49 : 一般男性 ： ストレッチをする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleStrech', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_87")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_88", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['50 : 一般男性 ： おしゃべり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_88")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_89", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['51 : 一般男性 ： おしゃべり2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTalk2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_89")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_90", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['52 : 一般男性 ： おしゃべり3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTalk3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_90")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_91", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['53 : 一般男性 ： おしゃべり4'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTalk4', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_91")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['54 : 一般男性 ： おしゃべり5'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTalk5', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_92")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_93", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['55 : 一般男性 ： 手すりに手を置く3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTesuri3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_93")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_94", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['56 : 一般男性 ： 手すりに手を置く4'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTesuri4', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_94")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['57 : 一般男性 ： 手うちわで扇ぐ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTeutiwa', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_95")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_96", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['58 : 一般男性 ： 両手を振る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTewohuru', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_96")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_97", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['59 : 一般男性 ： チンピラ2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTinpira2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_97")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_98", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['60 : 一般男性 ： チンピラ3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTinpira3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_98")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_99", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['61 : 一般男性 ： 疲れている人'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleTukareta', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_99")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_100", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['62 : 一般男性 ： うなづく'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleUnazuku', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_100")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_101", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['63 : 一般男性 ： うなづく2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleUnazuku2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_101")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['64 : 一般男性 ： モブ待機'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_102")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_103", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['65 : 一般男性 ： モブ待機2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_103")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_104", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['66 : 一般男性 ： モブ待機3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_104")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_105", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['67 : 一般男性 ： モブ待機4'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait4', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_105")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_106", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['68 : 一般男性 ： モブ待機5'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait5', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_106")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_107", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['69 : 一般男性 ： モブ待機6'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait6', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_107")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_108", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['70 : 一般男性 ： モブ待機7'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleWait7', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_108")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_109", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['71 : 一般男性 ： 寄っていけ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleYotteike', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_109")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_110", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['72 : 一般男性 ： ゆらゆらする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobIdleYurayura', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_110")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_111", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['73 : 一般男性 ： 貧乏ゆすり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBinbou', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_111")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_112", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['74 : 一般男性 ： ボス座り'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBoss', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_112")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_113", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['75 : 一般男性 ： カードを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCard', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_113")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_114", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['76 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCartalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_114")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_115", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['77 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCarwait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_115")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_116", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['78 : 一般男性 ： 草抜き'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKusanuki', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_116")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_117", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['79 : 一般男性 ： 座ってきょろきょろする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKyoroyoro', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_117")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_118", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['80 : 一般男性 ： 前のめりに座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMaenomeri', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_118")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_119", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['81 : 一般男性 ： 店番'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMiseban', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_119")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_120", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['82 : 一般男性 ： マグカップを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_120")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_121", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['83 : 一般男性 ： マグカップを持って座る2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_121")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_122", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['84 : 一般男性 ： 壁に背をつけ寝そべる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitNesoberu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_122")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_123", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['85 : 一般男性 ： ピアノを弾く'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitPiano', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_123")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_124", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['86 : 一般男性 ： 整備中'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSeibi', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_124")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_125", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['87 : 一般男性 ： 整備中2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSeibi2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_125")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_126", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['88 : 一般男性 ： 整備中3'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSeibi3', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_126")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_127", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['89 : 一般男性 ： 頭を抱える'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitShock', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_127")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_128", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['90 : 一般男性 ： そわそわ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSowasowa', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_128")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_129", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['91 : 一般男性 ： おしゃべり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_129")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_130", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['92 : 一般男性 ： おしゃべり２'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_130")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['93 : 一般男性 ： 机にうっつぷす'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitUttupusu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_131")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_132", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['94 : 一般男性 ： 男笑い'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitWarai', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_132")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_133", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_133")

    JumpWhenFalse("Loc_134", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_135')

    Label("Loc_134")

    JumpWhenFalse("Loc_136", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_137')
    JUMP('Loc_135')

    Label("Loc_136")

    JumpWhenFalse("Loc_138", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_139", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_139")

    JUMP('Loc_135')

    Label("Loc_138")

    JUMP('Loc_37')

    Label("Loc_135")

    JUMP('Loc_137')

    Label("Loc_37")

    JumpWhenFalse("Loc_140", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_140")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1a093
    set_current_function("DadaPlay0603_2")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE05kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : アニエス ： ジョウロで水をやっている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE07kmo05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : アニエス ： ジョウロを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyoroyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE05kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : アニエス ： ジョウロで水をやっている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE07kmo05', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : アニエス ： ジョウロを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv43530', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyoroyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0603_2

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_170")

    JumpWhenFalse("Loc_141", lowerthan(LoadVar("VAR_0"), INT(24)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_142", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['0 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_142")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_143", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv43520', INT(0), LoadVar("VAR_1"), '', 'AniAttachE05kmo00', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_143")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_144", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : アニエス ： ジョウロで水をやっている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv43525', INT(0), LoadVar("VAR_1"), '', 'AniAttachE07kmo05', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_144")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_145", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : アニエス ： ジョウロを持っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv43530', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_145")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_146", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : アサルトフレーム ： 悪あがきの砲撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82110', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_146")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_147", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : ベルガルド ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_147")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_148", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : 一般男性 ： 貧乏ゆすり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBinbou', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_148")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_149", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : 一般男性 ： ボス座り'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBoss', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_149")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_150", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : 一般男性 ： カードを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCard', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_150")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_151", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCartalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_151")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_152", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCarwait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_152")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_153", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : 一般男性 ： 草抜き'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKusanuki', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_153")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_154", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : 一般男性 ： 座ってきょろきょろする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKyoroyoro', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_154")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_155", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : 一般男性 ： 前のめりに座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMaenomeri', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_155")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_156", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : 一般男性 ： 店番'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMiseban', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_156")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_157", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : 一般男性 ： マグカップを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_157")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_158", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : 一般男性 ： マグカップを持って座る2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_158")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_159", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : 一般男性 ： ピアノを弾く'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitPiano', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_159")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_160", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['18 : 一般男性 ： 頭を抱える'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitShock', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_160")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_161", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['19 : 一般男性 ： そわそわ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSowasowa', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_161")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_162", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['20 : 一般男性 ： おしゃべり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_162")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_163", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['21 : 一般男性 ： おしゃべり２'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_163")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_164", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['22 : 一般男性 ： 机にうっつぷす'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitUttupusu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_164")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_165", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['23 : 一般男性 ： 男笑い'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitWarai', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_165")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_166", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_166")

    JumpWhenFalse("Loc_167", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_168')

    Label("Loc_167")

    JumpWhenFalse("Loc_169", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_170')
    JUMP('Loc_168')

    Label("Loc_169")

    JumpWhenFalse("Loc_171", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_172", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_172")

    JUMP('Loc_168')

    Label("Loc_171")

    JUMP('Loc_141')

    Label("Loc_168")

    JUMP('Loc_170')

    Label("Loc_141")

    JumpWhenFalse("Loc_173", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_173")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1aee4
    set_current_function("DadaPlay0604")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : アニエス ： 伸びをする（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv00000s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : ジェラール ： 両手を広げている 絵コンテカット25', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv00185', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般女性 ： 胸をおさえて少し苦しそうな待機(chr5301 アイーダ)\u3000 Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEv03500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : アーロン ： 苦しそうな立ち Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv03500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : 一般女性 ： 石柱に寄りかかっている(chr5301 アイーダ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEv03570', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般女性 ： 咆哮を上げる(chr5301 アイーダ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c00', UNDEF(0x0), 'AniEv04010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : メルキオル ： 自らの胸にナイフを突き立てる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : メルキオル ： 前項の状態から血を吐く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : メルキオル ： 前項の状態から狂ったような哄笑を上げ魔人化する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : メルキオル ： ダガーを取り出して次々と投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv35000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0098L', UNDEF(0x0), 'AniDetachEqu0098L', UNDEF(0x0), 'AniAttachEqu0098', UNDEF(0x0), 'AniDetachEqu0098', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： カメラを持った低い姿勢(chr0316 ディンゴ) 絵コンテカット2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv39060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE01kmo00', UNDEF(0x0), 'AniDetachE01kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 前項の状態からカメラを構える(chr0316 ディンゴ) 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv39065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE01kmo00', UNDEF(0x0), 'AniDetachE01kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ジェラール ： 魔剣を高々と掲げる 絵コンテカット1', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : ジェラール ： 魔剣を振りかぶる 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : ジェラール ： 前項の状態から振り下ろす 絵コンテカット17～20', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39075', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： アタッシュケース持ち歩き(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41500w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： アタッシュケースを水平に抱えて開く(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00LH', UNDEF(0x0), 'AniDetachE00kmo00LH', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE05kmo00', UNDEF(0x0), 'AniDetachE05kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般女性 ： シタールを持った待機(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : 一般男性 ： ワイヤー拘束されて蠢いている(chr0765 アイゼンシルト)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEv50010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : アーロン ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : アニエス ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : フェリ ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo01', UNDEF(0x0), 'AniDetachE02kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vcar020', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.4919999837875366), UNDEF(0x0), FLOAT(-0.07899999618530273), UNDEF(0x0), FLOAT(1.8429999351501465), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vcar020', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.4859999418258667), UNDEF(0x0), FLOAT(-0.07999998331069946), UNDEF(0x0), FLOAT(1.9099998474121094), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyorokyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat21', UNDEF(0x0), 'AniDetachE09eat21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat21', UNDEF(0x0), 'AniDetachE09eat21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : アニエス ： 伸びをする（座り）', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv00000s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv00015', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : ジェラール ： 両手を広げている 絵コンテカット25', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv00185', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : 一般女性 ： 胸をおさえて少し苦しそうな待機(chr5301 アイーダ)\u3000 Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEv03500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : アーロン ： 苦しそうな立ち Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv03500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : 一般女性 ： 石柱に寄りかかっている(chr5301 アイーダ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEv03570', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般女性 ： 咆哮を上げる(chr5301 アイーダ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c00', UNDEF(0x0), 'AniEv04010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : メルキオル ： 自らの胸にナイフを突き立てる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : メルキオル ： 前項の状態から血を吐く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : メルキオル ： 前項の状態から狂ったような哄笑を上げ魔人化する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv33065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : メルキオル ： ダガーを取り出して次々と投げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEv35000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), 'AniAttachEqu0098L', UNDEF(0x0), 'AniDetachEqu0098L', UNDEF(0x0), 'AniAttachEqu0098', UNDEF(0x0), 'AniDetachEqu0098', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： カメラを持った低い姿勢(chr0316 ディンゴ) 絵コンテカット2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv39060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE01kmo00', UNDEF(0x0), 'AniDetachE01kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : 一般男性 ： 前項の状態からカメラを構える(chr0316 ディンゴ) 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0316', UNDEF(0x0), 'AniEv39065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE01kmo00', UNDEF(0x0), 'AniDetachE01kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ジェラール ： 魔剣を高々と掲げる 絵コンテカット1', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : ジェラール ： 魔剣を振りかぶる 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : ジェラール ： 前項の状態から振り下ろす 絵コンテカット17～20', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv39075', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : 一般男性 ： アタッシュケース持ち歩き(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41500w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : 一般男性 ： アタッシュケースを水平に抱えて開く(chr0785 半グレ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv41505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE00kmo00LH', UNDEF(0x0), 'AniDetachE00kmo00LH', UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0318', UNDEF(0x0), 'AniEv43520', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE05kmo00', UNDEF(0x0), 'AniDetachE05kmo00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般女性 ： シタールを持った待機(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '25 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '26 : 一般男性 ： ワイヤー拘束されて蠢いている(chr0765 アイゼンシルト)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEv50010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '27 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '28 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '29 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '30 : アーロン ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '31 : アニエス ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '32 : フェリ ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '33 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '34 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '35 : 一般男性 ： 貧乏ゆすり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBinbou', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '36 : 一般男性 ： ボス座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitBoss', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '37 : 一般男性 ： カードを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCard', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE02kmo01', UNDEF(0x0), 'AniDetachE02kmo01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '38 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vcar020', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.4919999837875366), UNDEF(0x0), FLOAT(-0.07899999618530273), UNDEF(0x0), FLOAT(1.8429999351501465), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '39 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vcar020', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.4859999418258667), UNDEF(0x0), FLOAT(-0.07999998331069946), UNDEF(0x0), FLOAT(1.9099998474121094), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '40 : 一般男性 ： 草抜き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKusanuki', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '41 : 一般男性 ： 座ってきょろきょろする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitKyorokyoro', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '42 : 一般男性 ： 前のめりに座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMaenomeri', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '43 : 一般男性 ： 店番', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMiseban', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '44 : 一般男性 ： マグカップを持って座る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat21', UNDEF(0x0), 'AniDetachE09eat21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '45 : 一般男性 ： マグカップを持って座る2', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitMug2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat21', UNDEF(0x0), 'AniDetachE09eat21', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '46 : 一般男性 ： ピアノを弾く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitPiano', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '47 : 一般男性 ： 頭を抱える', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitShock', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '48 : 一般男性 ： そわそわ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitSowasowa', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '49 : 一般男性 ： おしゃべり', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '50 : 一般男性 ： おしゃべり２', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '51 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '52 : 一般男性 ： 男笑い', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitWarai', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0604

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_231")

    JumpWhenFalse("Loc_174", lowerthan(LoadVar("VAR_0"), INT(54)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_175", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['0 : アニエス ： 伸びをする（座り）'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv00000s', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_175")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_176", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : フェリ ： 胸に手を当てて民族風の一礼 Mixamo「Thankful」'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv00015', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_176")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_177", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : ジェラール ： 両手を広げている 絵コンテカット25'])
    CallFunction("DadaPlayMotion", ['chr0116', 'AniEv00185', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_177")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_178", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : 一般女性 ： 胸をおさえて少し苦しそうな待機(chr5301 アイーダ)\u3000 Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工'])
    CallFunction("DadaPlayMotion", ['chr5301', 'AniEv03500', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_178")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_179", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : アーロン ： 苦しそうな立ち Mixamo「Injured Idle」を胸を押さえ、頭の動きを抑えたたものに加工'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv03500', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_179")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_180", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : 一般女性 ： 石柱に寄りかかっている(chr5301 アイーダ)'])
    CallFunction("DadaPlayMotion", ['chr5301', 'AniEv03570', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_180")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_181", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : 一般女性 ： 咆哮を上げる(chr5301 アイーダ)'])
    CallFunction("DadaPlayMotion", ['chr5301_c00', 'AniEv04010', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_181")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_182", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_182")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_183", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv31045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_183")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_184", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : メルキオル ： 自らの胸にナイフを突き立てる'])
    CallFunction("DadaPlayMotion", ['chr0115', 'AniEv33055', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_184")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_185", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : メルキオル ： 前項の状態から血を吐く'])
    CallFunction("DadaPlayMotion", ['chr0115', 'AniEv33060', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_185")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_186", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : メルキオル ： 前項の状態から狂ったような哄笑を上げ魔人化する'])
    CallFunction("DadaPlayMotion", ['chr0115', 'AniEv33065', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_186")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_187", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : メルキオル ： ダガーを取り出して次々と投げる'])
    CallFunction("DadaPlayMotion", ['chr0115', 'AniEv35000', INT(0), LoadVar("VAR_1"), 'AniEvWait', 'AniAttachEqu0098L', 'AniDetachEqu0098L', 'AniAttachEqu0098', 'AniDetachEqu0098', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_187")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_188", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : 一般男性 ： カメラを持った低い姿勢(chr0316 ディンゴ) 絵コンテカット2'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv39060', INT(0), LoadVar("VAR_1"), '', 'AniAttachE01kmo00', 'AniDetachE01kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_188")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_189", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : 一般男性 ： 前項の状態からカメラを構える(chr0316 ディンゴ) 絵コンテカット4'])
    CallFunction("DadaPlayMotion", ['chr0316', 'AniEv39065', INT(0), LoadVar("VAR_1"), '', 'AniAttachE01kmo00', 'AniDetachE01kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_189")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_190", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : ジェラール ： 魔剣を高々と掲げる 絵コンテカット1'])
    CallFunction("DadaPlayMotion", ['chr0116', 'AniEv39055', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_190")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_191", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : ジェラール ： 魔剣を振りかぶる 絵コンテカット4'])
    CallFunction("DadaPlayMotion", ['chr0116', 'AniEv39070', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_191")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_192", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : ジェラール ： 前項の状態から振り下ろす 絵コンテカット17～20'])
    CallFunction("DadaPlayMotion", ['chr0116', 'AniEv39075', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_192")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_193", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['18 : 一般男性 ： アタッシュケース持ち歩き(chr0785 半グレ)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv41500w', INT(0), LoadVar("VAR_1"), '', 'AniAttachE00kmo00', 'AniDetachE00kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_193")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_194", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['19 : 一般男性 ： アタッシュケースを水平に抱えて開く(chr0785 半グレ)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv41505', INT(0), LoadVar("VAR_1"), '', 'AniAttachE00kmo00LH', 'AniDetachE00kmo00LH', 'AniAttachE00kmo00', 'AniDetachE00kmo00', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_194")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_195", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['21 : 一般男性 ： 大型スコップを手に必死に掘り返している(chr0318 マクシム) Mixamo 「digging hole」'])
    CallFunction("DadaPlayMotion", ['chr0318', 'AniEv43520', INT(0), LoadVar("VAR_1"), '', 'AniAttachE05kmo00', 'AniDetachE05kmo00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_195")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_196", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['22 : 一般女性 ： シタールを持った待機(chr5317 サァラ)'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv45000', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_196")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_197", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['23 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv45005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_197")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_198", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['24 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv48000', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300_c00', 'AniDetachEqu0300_c00', 'AniAttachE00kmo02', 'AniDetachE00kmo02', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_198")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_199", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['25 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv48000w', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300_c00', 'AniDetachEqu0300_c00', 'AniAttachE00kmo02', 'AniDetachE00kmo02', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_199")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_200", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['26 : 一般男性 ： ワイヤー拘束されて蠢いている(chr0765 アイゼンシルト)'])
    CallFunction("DadaPlayMotion", ['chr0765', 'AniEv50010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_200")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_201", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['27 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55000', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_201")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_202", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['28 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)'])
    CallFunction("DadaPlayMotion", ['chr0302', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_202")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_203", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['29 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_203")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_204", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['30 : アーロン ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_204")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_205", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['31 : アニエス ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_205")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_206", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['32 : フェリ ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_206")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_207", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['33 : アサルトフレーム ： 悪あがきの砲撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82110', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_207")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_208", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['34 : ベルガルド ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_208")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_209", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['35 : 一般男性 ： 貧乏ゆすり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBinbou', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_209")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_210", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['36 : 一般男性 ： ボス座り'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitBoss', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_210")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_211", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['37 : 一般男性 ： カードを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCard', INT(0), LoadVar("VAR_1"), '', 'AniAttachE02kmo01', 'AniDetachE02kmo01', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_211")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_212", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['38 : 一般男性 ： 車を止めて肘を出している'])
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(50)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("chr_create", [LoadVar("VAR_3"), 'vcar020', '', or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(0.4919999837875366), FLOAT(-0.07899999618530273), FLOAT(1.8429999351501465), INT(180)])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCartalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("chr_release", [LoadVar("VAR_3")])
    POP(4)

    Label("Loc_212")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_213", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['39 : 一般男性 ： 車を止めて肘を出している'])
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(51)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("chr_create", [LoadVar("VAR_3"), 'vcar020', '', or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), FLOAT(-0.4859999418258667), FLOAT(-0.07999998331069946), FLOAT(1.9099998474121094), INT(180)])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCarwait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_4", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_4")
    CallFunction("chr_release", [LoadVar("VAR_3")])
    POP(4)

    Label("Loc_213")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_214", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['40 : 一般男性 ： 草抜き'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKusanuki', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_214")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_215", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['41 : 一般男性 ： 座ってきょろきょろする'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitKyorokyoro', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_215")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_216", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['42 : 一般男性 ： 前のめりに座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMaenomeri', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_216")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_217", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['43 : 一般男性 ： 店番'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMiseban', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_217")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_218", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['44 : 一般男性 ： マグカップを持って座る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat21', 'AniDetachE09eat21', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_218")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_219", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['45 : 一般男性 ： マグカップを持って座る2'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitMug2', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat21', 'AniDetachE09eat21', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_219")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_220", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['46 : 一般男性 ： ピアノを弾く'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitPiano', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_220")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_221", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['47 : 一般男性 ： 頭を抱える'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitShock', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_221")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_222", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['48 : 一般男性 ： そわそわ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitSowasowa', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_222")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_223", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['49 : 一般男性 ： おしゃべり'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_223")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_224", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['50 : 一般男性 ： おしゃべり２'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitTalk2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_224")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_225", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['51 : 一般男性 ： 机にうっつぷす'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitUttupusu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_225")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_226", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['52 : 一般男性 ： 男笑い'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitWarai', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_226")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_227", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_227")

    JumpWhenFalse("Loc_228", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_229')

    Label("Loc_228")

    JumpWhenFalse("Loc_230", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_231')
    JUMP('Loc_229')

    Label("Loc_230")

    JumpWhenFalse("Loc_232", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_233", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_233")

    JUMP('Loc_229')

    Label("Loc_232")

    JUMP('Loc_174')

    Label("Loc_229")

    JUMP('Loc_231')

    Label("Loc_174")

    JumpWhenFalse("Loc_234", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_234")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1cd5b
    set_current_function("DadaPlay0605")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : アーロン ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : アニエス ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : フェリ ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : ジュディス ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : ジュディス ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : バイク ： 導力バイク停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['veh5001', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '0 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv48000w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c00', UNDEF(0x0), 'AniDetachEqu0300_c00', UNDEF(0x0), 'AniAttachE00kmo02', UNDEF(0x0), 'AniDetachE00kmo02', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv55025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : アーロン ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : アニエス ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : フェリ ： 運転中の車のシートに座って眠っている', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv55050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : アサルトフレーム ： 悪あがきの砲撃', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['rob0002', UNDEF(0x0), 'AniEv82110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : ベルガルド ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : ジュディス ： 導力バイクに跨って運転中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : ベルガルド ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : ジュディス ： 導力バイクに跨って停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : バイク ： 導力バイク停止中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['veh5001', UNDEF(0x0), 'AniEvRideBikeWait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCartalk', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : 一般男性 ： 車を止めて肘を出している', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitCarwait', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : 一般男性 ： 机にうっつぷす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniMobSitUttupusu', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0605

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_258")

    JumpWhenFalse("Loc_235", lowerthan(LoadVar("VAR_0"), INT(19)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_236", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['0 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv31045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_236")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_237", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv48000', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300_c00', 'AniDetachEqu0300_c00', 'AniAttachE00kmo02', 'AniDetachE00kmo02', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_237")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_238", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : アニエス ： 右手にケーキ箱が入った包み、左手にザイファを持っている歩行'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv48000w', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300_c00', 'AniDetachEqu0300_c00', 'AniAttachE00kmo02', 'AniDetachE00kmo02', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_238")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_239", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 :  ： 車の運転席に乗る Mixamo「Entering Car」vcar000'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55000', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_239")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_240", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : 一般男性 ： 停止中の車のシートに座っている(chr0302 シェリド)'])
    CallFunction("DadaPlayMotion", ['chr0302', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_240")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_241", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : ユメ ： 停止中の車のシートに座っている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv55025', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_241")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_242", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : アーロン ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_242")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_243", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : アニエス ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_243")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_244", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : フェリ ： 運転中の車のシートに座って眠っている'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv55050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_244")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_245", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : アサルトフレーム ： 悪あがきの砲撃'])
    CallFunction("DadaPlayMotion", ['rob0002', 'AniEv82110', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_245")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_246", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : ベルガルド ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_246")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_247", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : ジュディス ： 導力バイクに跨って運転中'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEvRideBikeRun', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_247")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_248", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : ベルガルド ： 導力バイクに跨って停止中'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEvRideBikeWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_248")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_249", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : ジュディス ： 導力バイクに跨って停止中'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEvRideBikeWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_249")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_250", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : バイク ： 導力バイク停止中'])
    CallFunction("DadaPlayMotion", ['veh5001', 'AniEvRideBikeWait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_250")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_251", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCartalk', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_251")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_252", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : 一般男性 ： 車を止めて肘を出している'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitCarwait', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_252")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_253", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : 一般男性 ： 机にうっつぷす'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniMobSitUttupusu', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_253")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_254", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_254")

    JumpWhenFalse("Loc_255", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_256')

    Label("Loc_255")

    JumpWhenFalse("Loc_257", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_258')
    JUMP('Loc_256')

    Label("Loc_257")

    JumpWhenFalse("Loc_259", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_260", nonequal(LoadVar("VAR_0"), INT(0)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_260")

    JUMP('Loc_256')

    Label("Loc_259")

    JUMP('Loc_235')

    Label("Loc_256")

    JUMP('Loc_258')

    Label("Loc_235")

    JumpWhenFalse("Loc_261", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_261")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1d870
    set_current_function("DadaPlay0609")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : ヴィオーラ ： ニードルガンが弾き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : ヴィオーラ ： ニードルガンが弾き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0609

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_272")

    JumpWhenFalse("Loc_262", lowerthan(LoadVar("VAR_0"), INT(7)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_263", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : ヴィオーラ ： ニードルガンが弾き飛ばされる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39030', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_263")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_264", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39035', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0100L', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_264")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_265", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39040', INT(0), LoadVar("VAR_1"), '', '', 'AniDetachEqu0100L', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_265")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_266", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39045', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_266")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_267", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_267")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_268", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_268")

    JumpWhenFalse("Loc_269", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_270')

    Label("Loc_269")

    JumpWhenFalse("Loc_271", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_272')
    JUMP('Loc_270')

    Label("Loc_271")

    JumpWhenFalse("Loc_273", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_274", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_274")

    JUMP('Loc_270')

    Label("Loc_273")

    JUMP('Loc_262')

    Label("Loc_270")

    JUMP('Loc_272')

    Label("Loc_262")

    JumpWhenFalse("Loc_275", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_275")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1dc83
    set_current_function("DadaPlay0612")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : ヴァン ： 崑崙流の型1(ヴァンクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般女性 ： 崑崙流の型1(ヴァンクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : ヴァン ： 崑崙流の型2(ヴァンクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般女性 ： 崑崙流の型2(ヴァンクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ヴァン ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般女性 ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : ヴァン ： 泰斗流の型(ジンのクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04065_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : 一般女性 ： 泰斗流の型(ジンのクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04065_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : 一般男性 ： ダンス：手拍子 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv05070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : 一般女性 ： ダンス：手拍子 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 銃撃ループ(chr0765 猟兵（銃）)クラフトモーション切り出し', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEv34500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : ヴィオーラ ： ニードルガンが弾き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : カトル ： 資料持ち待機', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv40025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04kmo07', UNDEF(0x0), 'AniDetachE04kmo07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : カトル ： 資料持ち歩き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv40025w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04kmo07', UNDEF(0x0), 'AniDetachE04kmo07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般女性 ： シタールを持った待機(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : シズナ ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv55090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : ヴァン ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '1 : ヴァン ： 崑崙流の型1(ヴァンクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '2 : 一般女性 ： 崑崙流の型1(ヴァンクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '3 : ヴァン ： 崑崙流の型2(ヴァンクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '4 : 一般女性 ： 崑崙流の型2(ヴァンクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '5 : ヴァン ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '6 : 一般女性 ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '7 : ヴァン ： 泰斗流の型(ジンのクラフト流用)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv04065_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '8 : 一般女性 ： 泰斗流の型(ジンのクラフト流用)(chr5751 シャオラン)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5751', UNDEF(0x0), 'AniEv04065_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '9 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '10 : 一般男性 ： ダンス：手拍子 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv05070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '11 : 一般女性 ： ダンス：手拍子 絵コンテカット4', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5503', UNDEF(0x0), 'AniEv05070', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '12 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '13 : 一般男性 ： 銃撃ループ(chr0765 猟兵（銃）)クラフトモーション切り出し', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEv34500', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '14 : ヴィオーラ ： ニードルガンが弾き飛ばされる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '15 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '16 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0100L', UNDEF(0x0), 'AniDetachEqu0100L', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '17 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '18 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5115', UNDEF(0x0), 'AniEv39050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '19 : カトル ： 資料持ち待機', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv40025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04kmo07', UNDEF(0x0), 'AniDetachE04kmo07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '20 : カトル ： 資料持ち歩き', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv40025w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE04kmo07', UNDEF(0x0), 'AniDetachE04kmo07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '21 : 一般女性 ： シタールを持った待機(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '22 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv45005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '23 : シズナ ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv55090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), '24 : ヴァン ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv55090', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0612

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_305")

    JumpWhenFalse("Loc_276", lowerthan(LoadVar("VAR_0"), INT(25)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_277", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['1 : ヴァン ： 崑崙流の型1(ヴァンクラフト流用)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv04050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_277")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_278", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['2 : 一般女性 ： 崑崙流の型1(ヴァンクラフト流用)(chr5751 シャオラン)'])
    CallFunction("DadaPlayMotion", ['chr5751', 'AniEv04050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_278")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_279", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['3 : ヴァン ： 崑崙流の型2(ヴァンクラフト流用)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv04055', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_279")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_280", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['4 : 一般女性 ： 崑崙流の型2(ヴァンクラフト流用)(chr5751 シャオラン)'])
    CallFunction("DadaPlayMotion", ['chr5751', 'AniEv04055', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_280")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_281", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['5 : ヴァン ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv04065', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_281")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_282", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['6 : 一般女性 ： 月華流の型2(ツァオ・黒月のｸﾗﾌﾄ流用)(chr5751 シャオラン)'])
    CallFunction("DadaPlayMotion", ['chr5751', 'AniEv04065', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_282")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_283", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['7 : ヴァン ： 泰斗流の型(ジンのクラフト流用)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv04065_2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_283")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_284", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['8 : 一般女性 ： 泰斗流の型(ジンのクラフト流用)(chr5751 シャオラン)'])
    CallFunction("DadaPlayMotion", ['chr5751', 'AniEv04065_2', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_284")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_285", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['9 : 一般女性 ： 一段下がるダンスループ\u3000Mixamo「Around The World Loop」をその場ステップに加工'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05020', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_285")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_286", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['10 : 一般男性 ： ダンス：手拍子 絵コンテカット4'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv05070', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_286")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_287", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['11 : 一般女性 ： ダンス：手拍子 絵コンテカット4'])
    CallFunction("DadaPlayMotion", ['chr5503', 'AniEv05070', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_287")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_288", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['12 : ヴァン ： 撃剣を下ろした待機 Mayaイベント 絵コンテカット１'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv31045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_288")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_289", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['13 : 一般男性 ： 銃撃ループ(chr0765 猟兵（銃）)クラフトモーション切り出し'])
    CallFunction("DadaPlayMotion", ['chr0765', 'AniEv34500', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_289")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_290", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['14 : ヴィオーラ ： ニードルガンが弾き飛ばされる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39030', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_290")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_291", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['15 : ヴィオーラ ： 前項の状態から隠し持っていたもう一丁のニードルガンを左手で取り出して突きつける'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39035', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0100L', 'AniDetachEqu0100L', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_291")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_292", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['16 : ヴィオーラ ： 前項の状態から深々と斬られ、地面に倒れ伏せる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39040', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0100L', 'AniDetachEqu0100L', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_292")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_293", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['17 : ヴィオーラ ： 前項の状態から倒れ状態で手を伸ばす'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_293")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_294", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['18 : ヴィオーラ ： 前項の状態から力が抜け、手が落ちる'])
    CallFunction("DadaPlayMotion", ['chr5115', 'AniEv39050', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_294")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_295", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['19 : カトル ： 資料持ち待機'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv40025', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04kmo07', 'AniDetachE04kmo07', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_295")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_296", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['20 : カトル ： 資料持ち歩き'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv40025w', INT(0), LoadVar("VAR_1"), '', 'AniAttachE04kmo07', 'AniDetachE04kmo07', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_296")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_297", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['21 : 一般女性 ： シタールを持った待機(chr5317 サァラ)'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv45000', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_297")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_298", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['22 : 一般女性 ： シタールの演奏(chr5317 サァラ) Mixamo「Guitar Playing」を座らせる加工'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv45005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_298")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_299", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['23 : シズナ ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9'])
    CallFunction("DadaPlayMotion", ['chr5117', 'AniEv55090', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_299")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_300", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", ['24 : ヴァン ： 車のシートに座り、ザイファをヴァンに見せている 絵コンテカット9'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv55090', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_300")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_301", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_301")

    JumpWhenFalse("Loc_302", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_303')

    Label("Loc_302")

    JumpWhenFalse("Loc_304", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_305')
    JUMP('Loc_303')

    Label("Loc_304")

    JumpWhenFalse("Loc_306", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_307", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_307")

    JUMP('Loc_303')

    Label("Loc_306")

    JUMP('Loc_276')

    Label("Loc_303")

    JUMP('Loc_305')

    Label("Loc_276")

    JumpWhenFalse("Loc_308", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_308")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1ead4
    set_current_function("DadaPlay0622")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 頭をガシガシと掻き毟る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 親指と人差し指を擦るサインをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 手で横の仲間を制する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 扉を叩く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちを押さえて苦しむ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00145', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちを押さえて苦しむ状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00145End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちに左手を当ててグレンデル化の集中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': カトル ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ジュディス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': オランピア ： へたり込んでいる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5116', UNDEF(0x0), 'AniEv02010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': オランピア ： へたり込んでいる状態から気を失って倒れる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5116', UNDEF(0x0), 'AniEv02011', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': カトル ： 両ひざをついて茫然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv02035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： シャヒーナの踊りキメポーズ(chr5318 シャヒーナ)\u3000絵コンテカット23～24', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： シャヒーナの踊りキメポーズ左右反転版(chr5318 シャヒーナ)\u3000絵コンテカット23～24', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05006', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ジャンプして垂直軸回転(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv05035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：左腕を振る (chr5318 シャヒーナ) 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：ステップを踏む (chr5318 シャヒーナ) 絵コンテカット3、カット23', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：腰を振る(chr5318 シャヒーナ) 絵コンテカット5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05049', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：右回転ループ (chr5318 シャヒーナ) 絵コンテカット6', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：手を振って踊る (chr5318 シャヒーナ) 絵コンテカット8', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05054', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット9～10', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット11', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05056', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット12', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を振り上げ回転 (chr5318 シャヒーナ) 絵コンテカット14～16', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：270度回転 (chr5318 シャヒーナ) 絵コンテカット17', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05061', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を振り上げて回転 (chr5318 シャヒーナ) 絵コンテカット18～19', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05062', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を広げて回転 (chr5318 シャヒーナ) 絵コンテカット21', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アーロン ： 武器を突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv31000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 武器を突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ジェラール ： 魔剣を掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 剣を掲げた待機 Mayaイベント 絵コンテカット12', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 前項の状態から剣を下す Mayaイベント 絵コンテカット13', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31030End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アリオッチ ： 巨大斧槍を無造作に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0117', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アリオッチ ： 前項から巨大手裏剣が斧槍に当たる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0117', UNDEF(0x0), 'AniEv31031', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': シズナ ： 武器持ち自然体', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': フェリ ： 上空に向かって掃射する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv34505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを開ける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを開ける(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41535s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを閉じる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを閉じる(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41540s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを掴む', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを右に回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50002', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを左に回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 屍鬼アイーダ ： 断末魔の咆哮', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['mon2002', UNDEF(0x0), 'AniEvApl00', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 頭をガシガシと掻き毟る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 親指と人差し指を擦るサインをする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 手で横の仲間を制する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： 扉を叩く', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00110', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちを押さえて苦しむ', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00145', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちを押さえて苦しむ状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00145End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： みぞおちに左手を当ててグレンデル化の集中', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv00150', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': カトル ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ジュディス ： サウナ座り', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007_c02', UNDEF(0x0), 'AniEv01510', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': オランピア ： へたり込んでいる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5116', UNDEF(0x0), 'AniEv02010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': オランピア ： へたり込んでいる状態から気を失って倒れる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5116', UNDEF(0x0), 'AniEv02011', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': カトル ： 両ひざをついて茫然とする', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv02035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： シャヒーナの踊りキメポーズ(chr5318 シャヒーナ)\u3000絵コンテカット23～24', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： シャヒーナの踊りキメポーズ左右反転版(chr5318 シャヒーナ)\u3000絵コンテカット23～24', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05006', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ジャンプして垂直軸回転(chr5317 サァラ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5317', UNDEF(0x0), 'AniEv05035', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：左腕を振る (chr5318 シャヒーナ) 絵コンテカット１', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05040', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：ステップを踏む (chr5318 シャヒーナ) 絵コンテカット3、カット23', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：腰を振る(chr5318 シャヒーナ) 絵コンテカット5', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05049', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：右回転ループ (chr5318 シャヒーナ) 絵コンテカット6', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：手を振って踊る (chr5318 シャヒーナ) 絵コンテカット8', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05054', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット9～10', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット11', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05056', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット12', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05057', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を振り上げ回転 (chr5318 シャヒーナ) 絵コンテカット14～16', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05060', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：270度回転 (chr5318 シャヒーナ) 絵コンテカット17', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05061', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を振り上げて回転 (chr5318 シャヒーナ) 絵コンテカット18～19', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05062', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': 一般女性 ： ダンス：両手を広げて回転 (chr5318 シャヒーナ) 絵コンテカット21', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5318', UNDEF(0x0), 'AniEv05065', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アーロン ： 武器を突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv31000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 武器を突きつける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ジェラール ： 魔剣を掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0116', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 剣を掲げた待機 Mayaイベント 絵コンテカット12', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': エレイン ： 前項の状態から剣を下す Mayaイベント 絵コンテカット13', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5110', UNDEF(0x0), 'AniEv31030End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アリオッチ ： 巨大斧槍を無造作に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0117', UNDEF(0x0), 'AniEv31030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アリオッチ ： 前項から巨大手裏剣が斧槍に当たる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0117', UNDEF(0x0), 'AniEv31031', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': シズナ ： 武器持ち自然体', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5117', UNDEF(0x0), 'AniEv31045', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': フェリ ： 上空に向かって掃射する', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv34505', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを開ける', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを開ける(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41535s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを閉じる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41540', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': アニエス ： ポシェットを閉じる(座り)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv41540s', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを掴む', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを右に回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50002', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ': ヴァン ： ノブを左に回す', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv50005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 屍鬼アイーダ ： 断末魔の咆哮', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['mon2002', UNDEF(0x0), 'AniEvApl00', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0622

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_358")

    JumpWhenFalse("Loc_309", lowerthan(LoadVar("VAR_0"), INT(125)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_310", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 頭をガシガシと掻き毟る'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00010', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_310")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_311", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： 親指と人差し指を擦るサインをする'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00020', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_311")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_312", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： 手で横の仲間を制する'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00035', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_312")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_313", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： 扉を叩く'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00110', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_313")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_314", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： みぞおちを押さえて苦しむ'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00145', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_314")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_315", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： みぞおちを押さえて苦しむ状態から戻る'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00145End', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_315")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_316", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： みぞおちに左手を当ててグレンデル化の集中'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv00150', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_316")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_317", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': カトル ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr0004_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_317")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_318", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ジュディス ： サウナ座り'])
    CallFunction("DadaPlayMotion", ['chr5007_c02', 'AniEv01510', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_318")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_319", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': オランピア ： へたり込んでいる'])
    CallFunction("DadaPlayMotion", ['chr5116', 'AniEv02010', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_319")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_320", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': オランピア ： へたり込んでいる状態から気を失って倒れる'])
    CallFunction("DadaPlayMotion", ['chr5116', 'AniEv02011', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_320")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_321", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': カトル ： 両ひざをついて茫然とする'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv02035', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_321")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_322", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： シャヒーナの踊りキメポーズ(chr5318 シャヒーナ)\u3000絵コンテカット23～24'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_322")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_323", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： シャヒーナの踊りキメポーズ左右反転版(chr5318 シャヒーナ)\u3000絵コンテカット23～24'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05006', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_323")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_324", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ジャンプして垂直軸回転(chr5317 サァラ)'])
    CallFunction("DadaPlayMotion", ['chr5317', 'AniEv05035', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_324")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_325", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：左腕を振る (chr5318 シャヒーナ) 絵コンテカット１'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05040', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_325")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_326", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：ステップを踏む (chr5318 シャヒーナ) 絵コンテカット3、カット23'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05045', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_326")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_327", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：腰を振る(chr5318 シャヒーナ) 絵コンテカット5'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05049', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_327")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_328", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：右回転ループ (chr5318 シャヒーナ) 絵コンテカット6'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05050', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_328")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_329", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：手を振って踊る (chr5318 シャヒーナ) 絵コンテカット8'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05054', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_329")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_330", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット9～10'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05055', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_330")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_331", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット11'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05056', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_331")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_332", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：跳ねるように踊る (chr5318 シャヒーナ) 絵コンテカット12'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05057', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_332")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_333", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：両手を振り上げ回転 (chr5318 シャヒーナ) 絵コンテカット14～16'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05060', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_333")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_334", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：270度回転 (chr5318 シャヒーナ) 絵コンテカット17'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05061', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_334")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_335", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：両手を振り上げて回転 (chr5318 シャヒーナ) 絵コンテカット18～19'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05062', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_335")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_336", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': 一般女性 ： ダンス：両手を広げて回転 (chr5318 シャヒーナ) 絵コンテカット21'])
    CallFunction("DadaPlayMotion", ['chr5318', 'AniEv05065', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_336")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_337", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アーロン ： 武器を突きつける'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv31000', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_337")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_338", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': エレイン ： 武器を突きつける'])
    CallFunction("DadaPlayMotion", ['chr5110', 'AniEv31000', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_338")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_339", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ジェラール ： 魔剣を掲げる'])
    CallFunction("DadaPlayMotion", ['chr0116', 'AniEv31030', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_339")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_340", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': エレイン ： 剣を掲げた待機 Mayaイベント 絵コンテカット12'])
    CallFunction("DadaPlayMotion", ['chr5110', 'AniEv31030', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_340")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_341", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': エレイン ： 前項の状態から剣を下す Mayaイベント 絵コンテカット13'])
    CallFunction("DadaPlayMotion", ['chr5110', 'AniEv31030End', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_341")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_342", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アリオッチ ： 巨大斧槍を無造作に掲げる'])
    CallFunction("DadaPlayMotion", ['chr0117', 'AniEv31030', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_342")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_343", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アリオッチ ： 前項から巨大手裏剣が斧槍に当たる'])
    CallFunction("DadaPlayMotion", ['chr0117', 'AniEv31031', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_343")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_344", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': シズナ ： 武器持ち自然体'])
    CallFunction("DadaPlayMotion", ['chr5117', 'AniEv31045', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_344")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_345", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': フェリ ： 上空に向かって掃射する'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv34505', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_345")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_346", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アニエス ： ポシェットを開ける'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv41535', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_346")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_347", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アニエス ： ポシェットを開ける(座り)'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv41535s', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_347")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_348", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アニエス ： ポシェットを閉じる'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv41540', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_348")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_349", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': アニエス ： ポシェットを閉じる(座り)'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv41540s', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_349")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_350", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： ノブを掴む'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv50000', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_350")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_351", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： ノブを右に回す'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv50002', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_351")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_352", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ': ヴァン ： ノブを左に回す'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv50005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_352")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_353", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 屍鬼アイーダ ： 断末魔の咆哮'])
    CallFunction("DadaPlayMotion", ['mon2002', 'AniEvApl00', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_353")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_354", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_354")

    JumpWhenFalse("Loc_355", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_356')

    Label("Loc_355")

    JumpWhenFalse("Loc_357", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_358')
    JUMP('Loc_356')

    Label("Loc_357")

    JumpWhenFalse("Loc_359", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_360", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_360")

    JUMP('Loc_356')

    Label("Loc_359")

    JUMP('Loc_309')

    Label("Loc_356")

    JUMP('Loc_358')

    Label("Loc_309")

    JumpWhenFalse("Loc_361", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_361")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x204da
    set_current_function("DadaPlay0626")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： セクシーなダンスループ(chr5715 ポールダンサー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5715', UNDEF(0x0), 'AniEv05011', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： セクシーなダンスループ(chr5715 ポールダンサー)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5715', UNDEF(0x0), 'AniEv05011', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0626

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_368")

    JumpWhenFalse("Loc_362", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_363", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： セクシーなダンスループ(chr5715 ポールダンサー)'])
    CallFunction("DadaPlayMotion", ['chr5715', 'AniEv05011', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_363")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_364", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_364")

    JumpWhenFalse("Loc_365", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_366')

    Label("Loc_365")

    JumpWhenFalse("Loc_367", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_368')
    JUMP('Loc_366')

    Label("Loc_367")

    JumpWhenFalse("Loc_369", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_370", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_370")

    JUMP('Loc_366')

    Label("Loc_369")

    JUMP('Loc_362')

    Label("Loc_366")

    JUMP('Loc_368')

    Label("Loc_362")

    JumpWhenFalse("Loc_371", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_371")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x206ca
    set_current_function("DadaPlay0710")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヒャクメドローメ ： ヒャクメドローメが咆哮を上げながら巨大化する(mon2001 ヒャクメドローメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['mon2001', UNDEF(0x0), 'AniEv84005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヒャクメドローメ ： ヒャクメドローメが咆哮を上げながら巨大化する(mon2001 ヒャクメドローメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['mon2001', UNDEF(0x0), 'AniEv84005', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0710

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_378")

    JumpWhenFalse("Loc_372", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_373", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヒャクメドローメ ： ヒャクメドローメが咆哮を上げながら巨大化する(mon2001 ヒャクメドローメ)'])
    CallFunction("DadaPlayMotion", ['mon2001', 'AniEv84005', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_373")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_374", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_374")

    JumpWhenFalse("Loc_375", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_376')

    Label("Loc_375")

    JumpWhenFalse("Loc_377", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_378')
    JUMP('Loc_376')

    Label("Loc_377")

    JumpWhenFalse("Loc_379", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_380", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_380")

    JUMP('Loc_376')

    Label("Loc_379")

    JUMP('Loc_372')

    Label("Loc_376")

    JUMP('Loc_378')

    Label("Loc_372")

    JumpWhenFalse("Loc_381", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_381")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x208ba
    set_current_function("DadaPlay0714")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： 反応兵器を持った状態で飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv47010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE06obj01', UNDEF(0x0), 'AniDetachE06obj01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カトル ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0004', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ジュディス ： 一斉に飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5007', UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ベルガルド ： 反応兵器を持った状態で飛び降りる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0006', UNDEF(0x0), 'AniEv47010', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE06obj01', UNDEF(0x0), 'AniDetachE06obj01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0714

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_395")

    JumpWhenFalse("Loc_382", lowerthan(LoadVar("VAR_0"), INT(9)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_383", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_383")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_384", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アーロン ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_384")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_385", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カトル ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr0004', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_385")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_386", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_386")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_387", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_387")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_388", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_388")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_389", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ジュディス ： 一斉に飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr5007', 'AniEv03025', INT(0), LoadVar("VAR_1"), 'AniEvWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_389")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_390", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ベルガルド ： 反応兵器を持った状態で飛び降りる'])
    CallFunction("DadaPlayMotion", ['chr0006', 'AniEv47010', INT(0), LoadVar("VAR_1"), '', 'AniAttachE06obj01', 'AniDetachE06obj01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_390")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_391", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_391")

    JumpWhenFalse("Loc_392", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_393')

    Label("Loc_392")

    JumpWhenFalse("Loc_394", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_395')
    JUMP('Loc_393')

    Label("Loc_394")

    JumpWhenFalse("Loc_396", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_397", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_397")

    JUMP('Loc_393')

    Label("Loc_396")

    JUMP('Loc_382')

    Label("Loc_393")

    JUMP('Loc_395')

    Label("Loc_382")

    JumpWhenFalse("Loc_398", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_398")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x20e93
    set_current_function("PlayAniEv03025")
    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv47005', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv47010', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv47005', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE06obj01', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv47010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv47005', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv47010', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv03025', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv47005', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE06obj01', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv47010', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv03025', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayAniEv03025

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(65534), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", add(INT(40000), INT(104)))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    AssignVar("VAR_6", add(INT(40000), INT(105)))
    SetVarToAnotherVarValue("VAR_5", input="VAR_6")
    AssignVar("VAR_6", UNDEF(0x0))
    AssignVar("VAR_7", add(INT(40000), INT(106)))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    AssignVar("VAR_7", UNDEF(0x0))
    AssignVar("VAR_8", add(INT(40000), INT(107)))
    SetVarToAnotherVarValue("VAR_7", input="VAR_8")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0004', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0006', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr5001', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'chr5003', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_6"), 'chr5005', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_7"), 'chr5007', '', or1(INT(4), INT(8))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(1.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_2"), FLOAT(2.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), INT(-1), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_4"), FLOAT(0.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_5"), FLOAT(1.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_6"), FLOAT(2.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_7"), FLOAT(3.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv47005'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv47010'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_5"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_6"), 'AniEv03025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_7"), 'AniEv03025'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv47005', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniWait', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniAttachE06obj01', INT(-1), INT(1)])
    CallFunction("wait_f", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_1"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_2"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_3"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_4"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_5"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_6"), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_7"), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv47010', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEv03025', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [LoadVar("VAR_4")])
    CallFunction("chr_release", [LoadVar("VAR_5")])
    CallFunction("chr_release", [LoadVar("VAR_6")])
    CallFunction("chr_release", [LoadVar("VAR_7")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    POP(32)
    Return()
#-------------------------
#original file addr: 0x217d5
    set_current_function("DadaPlay0721")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 武器を砲撃モードに変形させて構える(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 武器を構えている状態（前項のループ切り出し）(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34525Loop', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 前項の状態から砲撃(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34526', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 武器を砲撃モードに変形させて構える(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34525', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 武器を構えている状態（前項のループ切り出し）(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34525Loop', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： 前項の状態から砲撃(chr0303 カシム)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0303', UNDEF(0x0), 'AniEv34526', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0070_c00', UNDEF(0x0), 'AniDetachEqu0070_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0721

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_407")

    JumpWhenFalse("Loc_399", lowerthan(LoadVar("VAR_0"), INT(4)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_400", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 武器を砲撃モードに変形させて構える(chr0303 カシム)'])
    CallFunction("DadaPlayMotion", ['chr0303', 'AniEv34525', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0070_c00', 'AniDetachEqu0070_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_400")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_401", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 武器を構えている状態（前項のループ切り出し）(chr0303 カシム)'])
    CallFunction("DadaPlayMotion", ['chr0303', 'AniEv34525Loop', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0070_c00', 'AniDetachEqu0070_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_401")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_402", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： 前項の状態から砲撃(chr0303 カシム)'])
    CallFunction("DadaPlayMotion", ['chr0303', 'AniEv34526', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0070_c00', 'AniDetachEqu0070_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_402")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_403", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_403")

    JumpWhenFalse("Loc_404", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_405')

    Label("Loc_404")

    JumpWhenFalse("Loc_406", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_407')
    JUMP('Loc_405')

    Label("Loc_406")

    JumpWhenFalse("Loc_408", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_409", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_409")

    JUMP('Loc_405')

    Label("Loc_408")

    JUMP('Loc_399')

    Label("Loc_405")

    JUMP('Loc_407')

    Label("Loc_399")

    JumpWhenFalse("Loc_410", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_410")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x21ae3
    set_current_function("DadaPlay0731")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : チンピラ（拳銃） ： あり得ない体勢で跳ね上がって起きる(chr0726 マフィア)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv33000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlKnockDownLoop', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : チンピラ（拳銃） ： 前のめりの体勢から戦闘待機へ変わる(chr0726 マフィア)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv33001', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : チンピラ（拳銃） ： あり得ない体勢で跳ね上がって起きる(chr0726 マフィア)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv33000', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlKnockDownLoop', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : チンピラ（拳銃） ： 前のめりの体勢から戦闘待機へ変わる(chr0726 マフィア)', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0785', UNDEF(0x0), 'AniEv33001', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0211', UNDEF(0x0), 'AniDetachEqu0211', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0731

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_418")

    JumpWhenFalse("Loc_411", lowerthan(LoadVar("VAR_0"), INT(3)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_412", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : チンピラ（拳銃） ： あり得ない体勢で跳ね上がって起きる(chr0726 マフィア)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv33000', INT(0), LoadVar("VAR_1"), 'AniEvBtlKnockDownLoop', 'AniAttachEqu0211', 'AniDetachEqu0211', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_412")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_413", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : チンピラ（拳銃） ： 前のめりの体勢から戦闘待機へ変わる(chr0726 マフィア)'])
    CallFunction("DadaPlayMotion", ['chr0785', 'AniEv33001', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0211', 'AniDetachEqu0211', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_413")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_414", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_414")

    JumpWhenFalse("Loc_415", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_416')

    Label("Loc_415")

    JumpWhenFalse("Loc_417", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_418')
    JUMP('Loc_416')

    Label("Loc_417")

    JumpWhenFalse("Loc_419", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_420", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_420")

    JUMP('Loc_416')

    Label("Loc_419")

    JUMP('Loc_411')

    Label("Loc_416")

    JUMP('Loc_418')

    Label("Loc_411")

    JumpWhenFalse("Loc_421", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_421")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x21d62
    set_current_function("DadaPlay0804")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（剣） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765_c01', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（剣） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765_c01', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0804

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_428")

    JumpWhenFalse("Loc_422", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_423", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 猟兵（剣） ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0765_c01', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_423")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_424", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_424")

    JumpWhenFalse("Loc_425", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_426')

    Label("Loc_425")

    JumpWhenFalse("Loc_427", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_428')
    JUMP('Loc_426')

    Label("Loc_427")

    JumpWhenFalse("Loc_429", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_430", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_430")

    JUMP('Loc_426')

    Label("Loc_429")

    JUMP('Loc_422')

    Label("Loc_426")

    JUMP('Loc_428')

    Label("Loc_422")

    JumpWhenFalse("Loc_431", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_431")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x21f52
    set_current_function("DadaPlay0806")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アレクサンドル ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0114', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : メルキオル ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ツァオ・リー ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0301', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シェリド ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（銃） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（剣） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765_c01', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 斑鳩隊員(刀) ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0775', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 拳士 ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0795', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナージェ ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アレクサンドル ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0114', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : メルキオル ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0115', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ツァオ・リー ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0301', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : シェリド ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0302', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（銃） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 猟兵（剣） ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0765_c01', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 斑鳩隊員(刀) ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0775', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 拳士 ： 戦闘待機から待機になる', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr0795', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ナージェ ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5300', UNDEF(0x0), 'AniEvDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： 武器をしまう', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = ['chr5301', UNDEF(0x0), 'AniEvBtlDisarm', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniEvBtlWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0806

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", '')
    STORE32(2)
    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])

    Label("Loc_447")

    JumpWhenFalse("Loc_432", lowerthan(LoadVar("VAR_0"), INT(11)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_433", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アレクサンドル ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0114', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_433")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_434", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : メルキオル ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0115', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_434")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_435", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ツァオ・リー ： 戦闘待機から待機になる'])
    CallFunction("DadaPlayMotion", ['chr0301', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_435")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_436", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : シェリド ： 戦闘待機から待機になる'])
    CallFunction("DadaPlayMotion", ['chr0302', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_436")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_437", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 猟兵（銃） ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0765', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_437")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_438", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 猟兵（剣） ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0765_c01', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_438")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_439", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 斑鳩隊員(刀) ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr0775', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_439")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_440", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 拳士 ： 戦闘待機から待機になる'])
    CallFunction("DadaPlayMotion", ['chr0795', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_440")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_441", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ナージェ ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr5300', 'AniEvDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', 'AniAttachWeapon', 'AniDetachWeapon', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_441")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_442", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アイーダ ： 武器をしまう'])
    CallFunction("DadaPlayMotion", ['chr5301', 'AniEvBtlDisarm', INT(0), LoadVar("VAR_1"), 'AniEvBtlWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_442")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_443", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_443")

    JumpWhenFalse("Loc_444", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_445')

    Label("Loc_444")

    JumpWhenFalse("Loc_446", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_447')
    JUMP('Loc_445')

    Label("Loc_446")

    JumpWhenFalse("Loc_448", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_449", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_449")

    JUMP('Loc_445')

    Label("Loc_448")

    JUMP('Loc_432')

    Label("Loc_445")

    JUMP('Loc_447')

    Label("Loc_432")

    JumpWhenFalse("Loc_450", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_450")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()

    compile()

script()