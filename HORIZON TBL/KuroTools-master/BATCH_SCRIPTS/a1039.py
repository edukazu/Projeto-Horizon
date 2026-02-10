from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1039",
	varin= [['lastMenuSel', UNDEF(0x0)],['oldAsset', UNDEF(0x1)],['lastDadaChr', UNDEF(0x1)]],
	varout= [],
    )
    add_function(
	name= "DadaPlay0426",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0508",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0603",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0610",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "DadaPlay0819",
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
	name= "PlayTestEv00000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayTestEv00001",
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
	name= "chr_set_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "effect_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_play",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-2), INT(0), FLOAT(0.0), INT(-1)],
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
	name= "poseTest",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(1), INT(-1), INT(0), '', INT(2)],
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
#original file addr: 0x79e4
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
#original file addr: 0x79fa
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
#original file addr: 0x7a24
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
#original file addr: 0x7a3f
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
#original file addr: 0x7a5a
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
#original file addr: 0x7a84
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
#original file addr: 0x7aa4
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
#original file addr: 0x7ad3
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
#original file addr: 0x7ae0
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
#original file addr: 0x7aed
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
#original file addr: 0x7b03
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
#original file addr: 0x7b28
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
#original file addr: 0x7b3e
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
#original file addr: 0x7b55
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
#original file addr: 0x7b76
    set_current_function("chr_set_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(39), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_animeclip_frame

    Command("Cmd_characters_27", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7b96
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
#original file addr: 0x7bb1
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
#original file addr: 0x7bc7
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
#original file addr: 0x7be7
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
#original file addr: 0x7c11
    set_current_function("TALK_END")
    add_struct(
	id = 29,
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
#original file addr: 0x7c5a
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
#original file addr: 0x7c63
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
#original file addr: 0x7c88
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
#original file addr: 0x7ca8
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
#original file addr: 0x7cd2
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
#original file addr: 0x7ce8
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
#original file addr: 0x7cfa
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
#original file addr: 0x7d0c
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
#original file addr: 0x7d27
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
#original file addr: 0x7d39
    set_current_function("effect_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_load

    Command("Cmd_unknown_5_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d5e
    set_current_function("effect_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_play

    Command("Cmd_unknown_5_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7d8d
    set_current_function("effect_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_chr

    Command("Cmd_unknown_5_07", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7de4
    set_current_function("Init")
    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1039', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(22), INT(-1), INT(0)])
    CallFunction("map_load_mons_table", ['t_mon_a1039'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x7e38
    set_current_function("Reinit")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1039.TKFront', UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), 'chr8401', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40019), UNDEF(0x0), INT(8), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40019), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), 'chr8402', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40020), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40020), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), 'chr8400', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40018), UNDEF(0x0), INT(12), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40018), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), 'chr8403', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40021), UNDEF(0x0), INT(14), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40021), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), 'chr8406', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40022), UNDEF(0x0), INT(16), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40022), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), 'chr8404', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40023), UNDEF(0x0), INT(18), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40023), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), 'chr8405', UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40024), UNDEF(0x0), INT(20), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40024), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '小林部屋です')
    POP2(1)
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(2), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1039.TKFront'])
    CallFunction("chr_create", [INT(40002), 'chr0000', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40002), INT(10), INT(0), INT(5), INT(180)])
    CallFunction("chr_play_animeclip", [INT(40002), 'wait', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(40019), 'chr8401', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40019), INT(8), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40019), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40020), 'chr8402', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40020), INT(10), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40020), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40018), 'chr8400', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40018), INT(12), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40018), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40021), 'chr8403', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40021), INT(14), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40021), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40022), 'chr8406', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40022), INT(16), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40022), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40023), 'chr8404', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40023), INT(18), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40023), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunction("chr_create", [INT(40024), 'chr8405', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40024), INT(20), FLOAT(0.0), INT(10), INT(180)])
    Command("SetAnimation", [INT(40024), INT(2), 'AniWait', FLOAT(0.0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8266
    set_current_function("TKFront")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Turn towards one another and bow.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for April 26', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for May 08', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada sink for June 03', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for June 10', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Dada Sink for August 19, 2008', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "stroke a person's head", UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(800), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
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
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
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

    Label("Loc_11")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(15), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Virem-se um para o outro e façam uma reverência.', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Sinc. de Dados para 26 de Abril', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 08 de Maio', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 03 de Junho', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 10 de Junho', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Dada Sink para 19 de Agosto de 2008', INT(5)])
    CallFunction("menu_additem", [INT(0), 'afagar a cabeça de uma pessoa', INT(6)])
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
    CallFunction("PlayTestEv00000", [])

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("DadaPlay0426", [])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("DadaPlay0508", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("DadaPlay0603", [])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("DadaPlay0610", [])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("DadaPlay0819", [])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("PlayTestEv00001", [])

    Label("Loc_10")

    POP(4)
    JUMP('Loc_11')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x858d
    set_current_function("poseTest")
    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number01', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number02', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number03', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number04', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number05', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number06', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number07', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number08', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number09', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number11', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number12', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number13', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number14', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number15', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), 'system/number16', UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5030), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(2.299999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0), FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeaponDisarm', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

#Instructions poseTest

    AssignVar("VAR_11", UNDEF(0x0))
    AssignVar("VAR_12", INT(0))
    SetVarToAnotherVarValue("VAR_11", input="VAR_12")

    Label("Loc_35")

    JumpWhenFalse("Loc_12", lowerthan(LoadVar("VAR_11"), LoadVar("PARAM_7")))
    AssignVar("VAR_12", UNDEF(0x0))
    AssignVar("VAR_13", add(LoadVar("PARAM_10"), LoadVar("VAR_11")))
    SetVarToAnotherVarValue("VAR_12", input="VAR_13")
    JumpWhenFalse("Loc_13", equal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [LoadVar("VAR_12"), LoadVar("PARAM_9"), '', INT(0)])
    JUMP('Loc_14')

    Label("Loc_13")

    CallFunction("chr_create", [LoadVar("VAR_12"), '', LoadVar("PARAM_1"), INT(0)])

    Label("Loc_14")

    CallFunction("chr_reset_flag", [LoadVar("VAR_12"), INT(256)])
    AssignVar("VAR_13", UNDEF(0x0))
    AssignVar("VAR_14", INT(0))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")
    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_11"), subtract(LoadVar("PARAM_3"), INT(1))))
    AssignVar("VAR_14", INT(1))
    SetVarToAnotherVarValue("VAR_13", input="VAR_14")

    Label("Loc_15")

    CallFunction("chr_set_pos", [LoadVar("VAR_12"), add(add(INT(-10), multiply(LoadVar("VAR_11"), LoadVar("PARAM_0"))), LoadVar("PARAM_6")), INT(0), add(add(INT(-4), LoadVar("VAR_13")), LoadVar("PARAM_5")), INT(0)])
    CallFunction("chr_play_animeclip", [LoadVar("VAR_12"), LoadVar("PARAM_8"), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("VAR_12"), add(LoadVar("VAR_11"), LoadVar("PARAM_2")), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_12"), INT(0), INT(0)])
    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_11"), INT(0)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number01', INT(0)])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_11"), INT(1)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number02', INT(0)])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_11"), INT(2)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number03', INT(0)])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_11"), INT(3)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number04', INT(0)])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_11"), INT(4)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number05', INT(0)])

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("VAR_11"), INT(5)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number06', INT(0)])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("VAR_11"), INT(6)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number07', INT(0)])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_11"), INT(7)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number08', INT(0)])

    Label("Loc_23")

    JumpWhenFalse("Loc_24", equal(LoadVar("VAR_11"), INT(8)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number09', INT(0)])

    Label("Loc_24")

    JumpWhenFalse("Loc_25", equal(LoadVar("VAR_11"), INT(9)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number10', INT(0)])

    Label("Loc_25")

    JumpWhenFalse("Loc_26", equal(LoadVar("VAR_11"), INT(10)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number11', INT(0)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", equal(LoadVar("VAR_11"), INT(11)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number12', INT(0)])

    Label("Loc_27")

    JumpWhenFalse("Loc_28", equal(LoadVar("VAR_11"), INT(12)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number13', INT(0)])

    Label("Loc_28")

    JumpWhenFalse("Loc_29", equal(LoadVar("VAR_11"), INT(13)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number14', INT(0)])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", equal(LoadVar("VAR_11"), INT(14)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number15', INT(0)])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", equal(LoadVar("VAR_11"), INT(15)))
    CallFunction("effect_load", [LoadVar("VAR_12"), INT(5030), 'system/number16', INT(0)])

    Label("Loc_31")

    JumpWhenFalse("Loc_32", lowerthan(LoadVar("VAR_11"), INT(16)))
    CallFunction("effect_play", [LoadVar("VAR_12"), INT(5030), INT(16), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [LoadVar("VAR_12"), INT(16), LoadVar("VAR_12"), INT(0), FLOAT(2.299999237060547), INT(0), INT(0), INT(0), INT(0), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), FLOAT(0.1499999761581421), '', INT(3)])

    Label("Loc_32")

    JumpWhenFalse("Loc_33", equal(LoadVar("PARAM_4"), INT(1)))
    Command("SetAnimation", [LoadVar("VAR_12"), INT(2), 'AniAttachWeapon', FLOAT(0.0)])
    JUMP('Loc_34')

    Label("Loc_33")

    JumpWhenFalse("Loc_34", equal(LoadVar("PARAM_4"), INT(2)))
    Command("SetAnimation", [LoadVar("VAR_12"), INT(2), 'AniAttachWeaponDisarm', FLOAT(0.0)])

    Label("Loc_34")

    AssignVar("VAR_14", add(LoadVar("VAR_11"), INT(1)))
    SetVarToAnotherVarValue("VAR_11", input="VAR_14")
    POP(8)
    JUMP('Loc_35')

    Label("Loc_12")

    AssignVar("VAR_12", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x8bc3
    set_current_function("motionTest")
    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [INT(40001), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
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
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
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
    JumpWhenFalse("Loc_36", nonequal(Load32(1), LoadVar("PARAM_2")))
    CallFunction("chr_release", [INT(40001)])
    CallFunction("chr_create", [INT(40001), LoadVar("PARAM_2"), '', INT(0)])
    CallFunction("chr_set_flag", [INT(40001), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40001), INT(256)])
    CallFunction("chr_set_pos", [INT(40001), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])

    Label("Loc_36")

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
#original file addr: 0x8e17
    set_current_function("DadaPlayMotion")
    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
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
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Next', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Again', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Back', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'End', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 18,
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
    JumpWhenFalse("Loc_37", nonequal(Load32(2), LoadVar("PARAM_11")))
    JumpWhenFalse("Loc_38", nonequal(Load32(2), ''))
    CallFunction("chr_release", [LoadVar("VAR_15")])

    Label("Loc_38")

    CallFunction("chr_create", [LoadVar("VAR_15"), LoadVar("PARAM_11"), '', INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_15"), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [LoadVar("VAR_15"), INT(256)])
    CallFunction("chr_set_pos", [LoadVar("VAR_15"), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])
    AssignVar("VAR_16", LoadVar("PARAM_11"))
    STORE32(2)

    Label("Loc_37")

    JumpWhenFalse("Loc_39", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(1)), LoadVar("PARAM_2"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(1)), LoadVar("VAR_12"), LoadVar("VAR_13"), LoadVar("VAR_14"), INT(180)])

    Label("Loc_39")

    JumpWhenFalse("Loc_40", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(2)), LoadVar("PARAM_1"), '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(2)), LoadVar("VAR_12"), LoadVar("VAR_13"), subtract(LoadVar("VAR_14"), FLOAT(0.7999999523162842)), INT(0)])

    Label("Loc_40")

    JumpWhenFalse("Loc_41", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_create", [add(LoadVar("VAR_15"), INT(3)), LoadVar("PARAM_0"), '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [add(LoadVar("VAR_15"), INT(3)), LoadVar("VAR_12"), add(LoadVar("VAR_13"), FLOAT(0.7799999713897705)), subtract(LoadVar("VAR_14"), FLOAT(0.44999992847442627)), INT(0)])

    Label("Loc_41")

    AssignVar("VAR_16", LoadVar("PARAM_10"))
    AssignVar("VAR_17", ' ')
    AssignVar("VAR_18", LoadVar("PARAM_8"))
    POP2(3)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    JumpWhenFalse("Loc_42", nonequal(LoadVar("PARAM_7"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_7")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_7"), INT(-1), INT(1), INT(1)])
    CallFunction("wait", [FLOAT(0.5)])

    Label("Loc_42")

    JumpWhenFalse("Loc_43", nonequal(LoadVar("PARAM_6"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_6")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_6"), INT(-1), INT(1), INT(1)])

    Label("Loc_43")

    JumpWhenFalse("Loc_44", nonequal(LoadVar("PARAM_4"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_4")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_4"), INT(-1), INT(1), INT(1)])

    Label("Loc_44")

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
    JumpWhenFalse("Loc_45", LoadResult(0))
    AssignVar("VAR_17", INT(3))
    SetVarToAnotherVarValue("VAR_16", input="VAR_17")

    Label("Loc_45")

    JumpWhenFalse("Loc_46", nonequal(LoadVar("PARAM_5"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_5")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_5")])

    Label("Loc_46")

    JumpWhenFalse("Loc_47", nonequal(LoadVar("PARAM_3"), ''))
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_15"), LoadVar("PARAM_3")])
    Command("SetAnimation", [LoadVar("VAR_15"), INT(2), LoadVar("PARAM_3")])

    Label("Loc_47")

    CallFunction("chr_reset_flag", [INT(65533), or1(INT(2), INT(4))])
    CallFunction("chr_reset_flag", [INT(65534), INT(2)])
    JumpWhenFalse("Loc_48", nonequal(LoadVar("PARAM_2"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(1))])

    Label("Loc_48")

    JumpWhenFalse("Loc_49", nonequal(LoadVar("PARAM_1"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(2))])

    Label("Loc_49")

    JumpWhenFalse("Loc_50", nonequal(LoadVar("PARAM_0"), ''))
    CallFunction("chr_release", [add(LoadVar("VAR_15"), INT(3))])

    Label("Loc_50")

    AssignVar("VAR_17", LoadVar("VAR_16"))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x9529
    set_current_function("PlayTestEv00000")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvOzigi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvOzigi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvOzigi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvOzigi', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv00000

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5001', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), FLOAT(0.5), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), FLOAT(-0.5), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEvOzigi'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEvOzigi'])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvOzigi', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvOzigi', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x9731
    set_current_function("DadaPlay0426")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： AniEv39120 ： ライフルを持ちながら左手で顔あたりを隠して震える', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c11', UNDEF(0x0), 'AniEv39120', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： AniEv39121 ： ライフルを持ちつつ左手でフードを後ろにする', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c11', UNDEF(0x0), 'AniEv39121', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43545 ： ワゴンを運ぶ(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv43545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE34evt03Game', UNDEF(0x0), 'AniDetachE34evt03Game', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv44050 ： ボウルの生地をかき混ぜる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv44050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48eat02E48eat01', UNDEF(0x0), 'AniDetachE48eat02E48eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv44535 ： タロットをめくる(chr0313 ベルモッティ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0313', UNDEF(0x0), 'AniEv44535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), 'AniAttachE48evt06', UNDEF(0x0), 'AniDetachE48evt06', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), 'g04kag03', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv50030 ： デッキチェアに寝そべっている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv50030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 't20isu02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv50031 ： デッキチェアに寝そべった状態からツッコミ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv50031', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 't20isu02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv50130 ： ヨルダが寝ているベッドの横でベッドに突っ伏して寝ている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv50130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'c00kag16', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv50135 ： 手すりにそっと手を添えている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv50135', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv50140 ： カペル＝オリジンと有線接続した状態で操作している', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv50140', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0477Hips', UNDEF(0x0), 'AniDetachEqu0477Hips', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv50180 ： 右前方の立体ウィンドウを右手でタッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv50180', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55205 ： ティルフィングSのコックピットに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv55205 ： ティルフィングXのコックピットに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv55205 ： エクスキャリバーのコックピットに座っている(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv55220 ： ゲネシスを持って運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv55220', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301', UNDEF(0x0), 'AniDetachEqu0301', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： AniEv39120 ： ライフルを持ちながら左手で顔あたりを隠して震える', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c11', UNDEF(0x0), 'AniEv39120', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniBtlWait', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : イクス ： AniEv39121 ： ライフルを持ちつつ左手でフードを後ろにする', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0122_c11', UNDEF(0x0), 'AniEv39121', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42740 ： 皿とフォークを持っている(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv42740', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : フェリ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5003', UNDEF(0x0), 'AniEv42745', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE09eat11E30eat01', UNDEF(0x0), 'AniDetachE09eat11E30eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43545 ： ワゴンを運ぶ(chr5323 ロザリー開発主任)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5323', UNDEF(0x0), 'AniEv43545', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE34evt03Game', UNDEF(0x0), 'AniDetachE34evt03Game', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アルティナ ： AniEv44050 ： ボウルの生地をかき混ぜる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5121', UNDEF(0x0), 'AniEv44050', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48eat02E48eat01', UNDEF(0x0), 'AniDetachE48eat02E48eat01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv44535 ： タロットをめくる(chr0313 ベルモッティ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0313', UNDEF(0x0), 'AniEv44535', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), 'AniAttachE48evt06', UNDEF(0x0), 'AniDetachE48evt06', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), 'g04kag03', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv50030 ： デッキチェアに寝そべっている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv50030', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 't20isu02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ケビン ： AniEv50031 ： デッキチェアに寝そべった状態からツッコミ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0126', UNDEF(0x0), 'AniEv50031', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 't20isu02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv50130 ： ヨルダが寝ているベッドの横でベッドに突っ伏して寝ている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv50130', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'c00kag16', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv50135 ： 手すりにそっと手を添えている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5001', UNDEF(0x0), 'AniEv50135', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ラピス ： AniEv50140 ： カペル＝オリジンと有線接続した状態で操作している', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5122', UNDEF(0x0), 'AniEv50140', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0477Hips', UNDEF(0x0), 'AniDetachEqu0477Hips', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : カンパネルラ ： AniEv50180 ： 右前方の立体ウィンドウを右手でタッチする', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0307', UNDEF(0x0), 'AniEv50180', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'g00isu01', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55205 ： ティルフィングSのコックピットに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : クロウ ： AniEv55205 ： ティルフィングXのコックピットに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0124', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv55205 ： エクスキャリバーのコックピットに座っている(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv55205', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), 'e4400', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アニエス ： AniEv55220 ： ゲネシスを持って運転中の車のシートに座っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5001_c15', UNDEF(0x0), 'AniEv55220', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0301', UNDEF(0x0), 'AniDetachEqu0301', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0426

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

    Label("Loc_77")

    JumpWhenFalse("Loc_51", lowerthan(LoadVar("VAR_0"), INT(22)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_52", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： AniEv39120 ： ライフルを持ちながら左手で顔あたりを隠して震える'])
    CallFunction("DadaPlayMotion", ['chr0122_c11', 'AniEv39120', INT(0), LoadVar("VAR_1"), 'AniBtlWait', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_52")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_53", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : イクス ： AniEv39121 ： ライフルを持ちつつ左手でフードを後ろにする'])
    CallFunction("DadaPlayMotion", ['chr0122_c11', 'AniEv39121', INT(0), LoadVar("VAR_1"), '', 'AniAttachWeapon', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_53")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_54", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv42740 ： 皿とフォークを持っている(立ち)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv42740', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_54")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_55", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv42740 ： 皿とフォークを持っている(立ち)'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv42740', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_55")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_56", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： AniEv42740 ： 皿とフォークを持っている(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv42740', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_56")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_57", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv42745', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_57")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_58", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv42745', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_58")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_59", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : フェリ ： AniEv42745 ： フォークで手に持っている皿から何かを食べる(立ち)'])
    CallFunction("DadaPlayMotion", ['chr5003', 'AniEv42745', INT(0), LoadVar("VAR_1"), '', 'AniAttachE09eat11E30eat01', 'AniDetachE09eat11E30eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_59")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_60", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv43545 ： ワゴンを運ぶ(chr5323 ロザリー開発主任)'])
    CallFunction("DadaPlayMotion", ['chr5323', 'AniEv43545', INT(0), LoadVar("VAR_1"), '', 'AniAttachE34evt03Game', 'AniDetachE34evt03Game', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_60")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_61", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アルティナ ： AniEv44050 ： ボウルの生地をかき混ぜる'])
    CallFunction("DadaPlayMotion", ['chr5121', 'AniEv44050', INT(0), LoadVar("VAR_1"), '', 'AniAttachE48eat02E48eat01', 'AniDetachE48eat02E48eat01', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_61")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_62", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv44535 ： タロットをめくる(chr0313 ベルモッティ)'])
    CallFunction("DadaPlayMotion", ['chr0313', 'AniEv44535', INT(0), LoadVar("VAR_1"), 'AniSitWait', 'AniAttachE48evt06', 'AniDetachE48evt06', '', '', 'g00isu01', 'g04kag03', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_62")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_63", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv50030 ： デッキチェアに寝そべっている'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv50030', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 't20isu02', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_63")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_64", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ケビン ： AniEv50031 ： デッキチェアに寝そべった状態からツッコミ'])
    CallFunction("DadaPlayMotion", ['chr0126', 'AniEv50031', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 't20isu02', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_64")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_65", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv50130 ： ヨルダが寝ているベッドの横でベッドに突っ伏して寝ている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv50130', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', 'c00kag16', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_65")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_66", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： AniEv50135 ： 手すりにそっと手を添えている'])
    CallFunction("DadaPlayMotion", ['chr5001', 'AniEv50135', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_66")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_67", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ラピス ： AniEv50140 ： カペル＝オリジンと有線接続した状態で操作している'])
    CallFunction("DadaPlayMotion", ['chr5122', 'AniEv50140', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0477Hips', 'AniDetachEqu0477Hips', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_67")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_68", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : カンパネルラ ： AniEv50180 ： 右前方の立体ウィンドウを右手でタッチする'])
    CallFunction("DadaPlayMotion", ['chr0307', 'AniEv50180', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'g00isu01', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_68")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_69", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リィン ： AniEv55205 ： ティルフィングSのコックピットに座っている'])
    CallFunction("DadaPlayMotion", ['chr0123', 'AniEv55205', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'e4400', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_69")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_70", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : クロウ ： AniEv55205 ： ティルフィングXのコックピットに座っている'])
    CallFunction("DadaPlayMotion", ['chr0124', 'AniEv55205', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'e4400', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_70")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_71", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv55205 ： エクスキャリバーのコックピットに座っている(chr5401_c00 エミリア)'])
    CallFunction("DadaPlayMotion", ['chr5401_c00', 'AniEv55205', INT(0), LoadVar("VAR_1"), '', '', '', '', '', 'e4400', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_71")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_72", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アニエス ： AniEv55220 ： ゲネシスを持って運転中の車のシートに座っている'])
    CallFunction("DadaPlayMotion", ['chr5001_c15', 'AniEv55220', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0301', 'AniDetachEqu0301', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_72")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_73", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_73")

    JumpWhenFalse("Loc_74", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_75')

    Label("Loc_74")

    JumpWhenFalse("Loc_76", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_77')
    JUMP('Loc_75')

    Label("Loc_76")

    JumpWhenFalse("Loc_78", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_79", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_79")

    JUMP('Loc_75')

    Label("Loc_78")

    JUMP('Loc_51')

    Label("Loc_75")

    JUMP('Loc_77')

    Label("Loc_51")

    JumpWhenFalse("Loc_80", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_80")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xa44d
    set_current_function("DadaPlay0508")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv04100 ： 拳法構え(chr0320 ファン)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0320', UNDEF(0x0), 'AniEv04100', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv04101 ： 拳法の攻撃(chr0320 ファン)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0320', UNDEF(0x0), 'AniEv04101', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv30160r ： ショットガン持ち走り(chr0660 警官)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0660', UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0), 'AniDetachEqu0212', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv30161 ： ショットガンを撃つ(chr0660 警官)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0660', UNDEF(0x0), 'AniEv30161', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0), 'AniDetachEqu0212', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31135w ： 舞台上でサーベルを持って歩く', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31135w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 大君 ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0130_c10', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr5321 ハミルトン博士)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5321_c00', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40915 ： ザイファで通信しながらボトルドリンクを持っている(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv40915', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0468Equ0300_c07', UNDEF(0x0), 'AniDetachEqu0468Equ0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40916 ： ザイファで通信しながらボトルドリンクを飲む(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv40916', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0468Equ0300_c07', UNDEF(0x0), 'AniDetachEqu0468Equ0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40920 ： ザイファを持ちつつ弱った状態の待機', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40920', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40920w ： ザイファを持ちつつ弱った状態の歩き', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40920w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40925 ： ザイファをしまいつつよろめいた体を立て直す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40925', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40930 ： ザイファを持ちつつへたり込む(chr5319 エスメレー准教授)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv40930', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c07', UNDEF(0x0), 'AniDetachEqu0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv41055 ： アルバムを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv41055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachE48evt02', UNDEF(0x0), 'AniDetachE48evt02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv41055w ： アルバムを持って歩く(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv41055w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt02', UNDEF(0x0), 'AniDetachE48evt02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43575 ： コンパクトを開いて持っている(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43575', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00', UNDEF(0x0), 'AniDetachEqu0452_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43576 ： コンパクトを畳む(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43576', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00', UNDEF(0x0), 'AniDetachEqu0452_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43577 ： コンパクトを持ちながら白いカードを壁に投げる(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43577', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00Equ0038', UNDEF(0x0), 'AniDetachEqu0452_c00Equ0038', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エグゼキューターの右腕 ： AniEvAPL10 ： 斬られた腕が転がっている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['mon3013_c11', UNDEF(0x0), 'AniEvAPL10', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エグゼキューターの右腕 ： AniEvAPL11 ： ナノマシンが空中に解けるようなイメージで消滅する', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['mon3013_c11', UNDEF(0x0), 'AniEvAPL11', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv04100 ： 拳法構え(chr0320 ファン)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0320', UNDEF(0x0), 'AniEv04100', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv04101 ： 拳法の攻撃(chr0320 ファン)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0320', UNDEF(0x0), 'AniEv04101', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv30160r ： ショットガン持ち走り(chr0660 警官)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0660', UNDEF(0x0), 'AniEv30160r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0), 'AniDetachEqu0212', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv30161 ： ショットガンを撃つ(chr0660 警官)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0660', UNDEF(0x0), 'AniEv30161', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0212', UNDEF(0x0), 'AniDetachEqu0212', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31135w ： 舞台上でサーベルを持って歩く', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31135w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 大君 ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0130_c10', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アイーダ ： AniEv40825 ： 懐から白いレプリカを取り出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5301_c10', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr5321 ハミルトン博士)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5321_c00', UNDEF(0x0), 'AniEv40825', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0360', UNDEF(0x0), 'AniDetachEqu0360', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40915 ： ザイファで通信しながらボトルドリンクを持っている(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv40915', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0468Equ0300_c07', UNDEF(0x0), 'AniDetachEqu0468Equ0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40916 ： ザイファで通信しながらボトルドリンクを飲む(chr5401_c00 エミリア)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5401_c00', UNDEF(0x0), 'AniEv40916', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0468Equ0300_c07', UNDEF(0x0), 'AniDetachEqu0468Equ0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40920 ： ザイファを持ちつつ弱った状態の待機', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40920', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40920w ： ザイファを持ちつつ弱った状態の歩き', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40920w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リゼット ： AniEv40925 ： ザイファをしまいつつよろめいた体を立て直す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5005', UNDEF(0x0), 'AniEv40925', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300', UNDEF(0x0), 'AniDetachEqu0300', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv40930 ： ザイファを持ちつつへたり込む(chr5319 エスメレー准教授)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5319', UNDEF(0x0), 'AniEv40930', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0300_c07', UNDEF(0x0), 'AniDetachEqu0300_c07', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv41055 ： アルバムを持っている(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv41055', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachE48evt02', UNDEF(0x0), 'AniDetachE48evt02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv41055w ： アルバムを持って歩く(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv41055w', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachE48evt02', UNDEF(0x0), 'AniDetachE48evt02', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43575 ： コンパクトを開いて持っている(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43575', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00', UNDEF(0x0), 'AniDetachEqu0452_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43576 ： コンパクトを畳む(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43576', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00', UNDEF(0x0), 'AniDetachEqu0452_c00', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv43577 ： コンパクトを持ちながら白いカードを壁に投げる(chr5326 ドミニク)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5326', UNDEF(0x0), 'AniEv43577', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0452_c00Equ0038', UNDEF(0x0), 'AniDetachEqu0452_c00Equ0038', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エグゼキューターの右腕 ： AniEvAPL10 ： 斬られた腕が転がっている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['mon3013_c11', UNDEF(0x0), 'AniEvAPL10', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : エグゼキューターの右腕 ： AniEvAPL11 ： ナノマシンが空中に解けるようなイメージで消滅する', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['mon3013_c11', UNDEF(0x0), 'AniEvAPL11', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0508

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

    Label("Loc_107")

    JumpWhenFalse("Loc_81", lowerthan(LoadVar("VAR_0"), INT(22)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_82", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv04100 ： 拳法構え(chr0320 ファン)'])
    CallFunction("DadaPlayMotion", ['chr0320', 'AniEv04100', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_82")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_83", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv04101 ： 拳法の攻撃(chr0320 ファン)'])
    CallFunction("DadaPlayMotion", ['chr0320', 'AniEv04101', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_83")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_84", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv30160r ： ショットガン持ち走り(chr0660 警官)'])
    CallFunction("DadaPlayMotion", ['chr0660', 'AniEv30160r', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0212', 'AniDetachEqu0212', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_84")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_85", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv30161 ： ショットガンを撃つ(chr0660 警官)'])
    CallFunction("DadaPlayMotion", ['chr0660', 'AniEv30161', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0212', 'AniDetachEqu0212', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_85")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_86", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31135w ： 舞台上でサーベルを持って歩く'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31135w', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0461', 'AniDetachEqu0461', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_86")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_87", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 大君 ： AniEv40825 ： 懐から白いレプリカを取り出す'])
    CallFunction("DadaPlayMotion", ['chr0130_c10', 'AniEv40825', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_87")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_88", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アイーダ ： AniEv40825 ： 懐から白いレプリカを取り出す'])
    CallFunction("DadaPlayMotion", ['chr5301_c10', 'AniEv40825', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_88")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_89", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv40825 ： 懐から白いレプリカを取り出す(chr5321 ハミルトン博士)'])
    CallFunction("DadaPlayMotion", ['chr5321_c00', 'AniEv40825', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0360', 'AniDetachEqu0360', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_89")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_90", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv40915 ： ザイファで通信しながらボトルドリンクを持っている(chr5401_c00 エミリア)'])
    CallFunction("DadaPlayMotion", ['chr5401_c00', 'AniEv40915', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0468Equ0300_c07', 'AniDetachEqu0468Equ0300_c07', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_90")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_91", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv40916 ： ザイファで通信しながらボトルドリンクを飲む(chr5401_c00 エミリア)'])
    CallFunction("DadaPlayMotion", ['chr5401_c00', 'AniEv40916', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0468Equ0300_c07', 'AniDetachEqu0468Equ0300_c07', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_91")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_92", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv40920 ： ザイファを持ちつつ弱った状態の待機'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv40920', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300', 'AniDetachEqu0300', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_92")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_93", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv40920w ： ザイファを持ちつつ弱った状態の歩き'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv40920w', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300', 'AniDetachEqu0300', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_93")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_94", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リゼット ： AniEv40925 ： ザイファをしまいつつよろめいた体を立て直す'])
    CallFunction("DadaPlayMotion", ['chr5005', 'AniEv40925', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300', 'AniDetachEqu0300', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_94")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_95", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv40930 ： ザイファを持ちつつへたり込む(chr5319 エスメレー准教授)'])
    CallFunction("DadaPlayMotion", ['chr5319', 'AniEv40930', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0300_c07', 'AniDetachEqu0300_c07', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_95")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_96", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv41055 ： アルバムを持っている(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv41055', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachE48evt02', 'AniDetachE48evt02', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_96")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_97", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv41055w ： アルバムを持って歩く(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv41055w', INT(0), LoadVar("VAR_1"), '', 'AniAttachE48evt02', 'AniDetachE48evt02', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_97")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_98", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv43575 ： コンパクトを開いて持っている(chr5326 ドミニク)'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv43575', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0452_c00', 'AniDetachEqu0452_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_98")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_99", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv43576 ： コンパクトを畳む(chr5326 ドミニク)'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv43576', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0452_c00', 'AniDetachEqu0452_c00', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_99")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_100", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv43577 ： コンパクトを持ちながら白いカードを壁に投げる(chr5326 ドミニク)'])
    CallFunction("DadaPlayMotion", ['chr5326', 'AniEv43577', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0452_c00Equ0038', 'AniDetachEqu0452_c00Equ0038', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_100")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_101", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : エグゼキューターの右腕 ： AniEvAPL10 ： 斬られた腕が転がっている'])
    CallFunction("DadaPlayMotion", ['mon3013_c11', 'AniEvAPL10', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_101")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_102", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : エグゼキューターの右腕 ： AniEvAPL11 ： ナノマシンが空中に解けるようなイメージで消滅する'])
    CallFunction("DadaPlayMotion", ['mon3013_c11', 'AniEvAPL11', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_102")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_103", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_103")

    JumpWhenFalse("Loc_104", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_105')

    Label("Loc_104")

    JumpWhenFalse("Loc_106", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_107')
    JUMP('Loc_105')

    Label("Loc_106")

    JumpWhenFalse("Loc_108", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_109", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_109")

    JUMP('Loc_105')

    Label("Loc_108")

    JUMP('Loc_81')

    Label("Loc_105")

    JUMP('Loc_107')

    Label("Loc_81")

    JumpWhenFalse("Loc_110", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_110")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xb169
    set_current_function("DadaPlay0603")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： AniEv50120 ： アーロンがヴァンの部屋の窓をバンと開ける', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv50120', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : アーロン ： AniEv50120 ： アーロンがヴァンの部屋の窓をバンと開ける', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0002', UNDEF(0x0), 'AniEv50120', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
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

    Label("Loc_117")

    JumpWhenFalse("Loc_111", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_112", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : アーロン ： AniEv50120 ： アーロンがヴァンの部屋の窓をバンと開ける'])
    CallFunction("DadaPlayMotion", ['chr0002', 'AniEv50120', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_112")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_113", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_113")

    JumpWhenFalse("Loc_114", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_115')

    Label("Loc_114")

    JumpWhenFalse("Loc_116", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_117')
    JUMP('Loc_115')

    Label("Loc_116")

    JumpWhenFalse("Loc_118", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_119", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_119")

    JUMP('Loc_115')

    Label("Loc_118")

    JUMP('Loc_111')

    Label("Loc_115")

    JUMP('Loc_117')

    Label("Loc_111")

    JumpWhenFalse("Loc_120", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_120")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xb359
    set_current_function("DadaPlay0610")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31135 ： 舞台上でサーベルを持って立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31135', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31136 ： 舞台上でサーベルを上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31136', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31136_2 ： 舞台上でサーベルを上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31136_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31140 ： 舞台上でマスケット銃を持って立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31140', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31140r ： 舞台上でマスケット銃を持って走る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31140r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31141 ： 舞台上でマスケット銃を上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31141', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv40946 ： ザイファを左手で持ちつつ右手を上に突き出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv40946', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachPhoneLeftHand', UNDEF(0x0), 'AniDetachPhoneLeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv71020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv71020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90104 ： パドルを下げて持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90104', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90104 ： パドルを下げて持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90104', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90105 ： パドルを上げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90105', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90105 ： パドルを上げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90105', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90105End ： パドルを上げた状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90105End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90105End ： パドルを上げた状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90105End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31135 ： 舞台上でサーベルを持って立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31135', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31136 ： 舞台上でサーベルを上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31136', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31136_2 ： 舞台上でサーベルを上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31136_2', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0461', UNDEF(0x0), 'AniDetachEqu0461', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31140 ： 舞台上でマスケット銃を持って立つ', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31140', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31140r ： 舞台上でマスケット銃を持って走る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31140r', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv31141 ： 舞台上でマスケット銃を上に掲げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv31141', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0236', UNDEF(0x0), 'AniDetachEqu0236', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv40946 ： ザイファを左手で持ちつつ右手を上に突き出す', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv40946', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachPhoneLeftHand', UNDEF(0x0), 'AniDetachPhoneLeftHand', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : ヴァン ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0000', UNDEF(0x0), 'AniEv71020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る(chr5311 ユメ)', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5311', UNDEF(0x0), 'AniEv71020', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniSitWait', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90104 ： パドルを下げて持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90104', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90104 ： パドルを下げて持っている', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90104', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90105 ： パドルを上げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90105', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90105 ： パドルを上げる', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90105', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'AniWait', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般男性 ： AniEv90105End ： パドルを上げた状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0500', UNDEF(0x0), 'AniEv90105End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : 一般女性 ： AniEv90105End ： パドルを上げた状態から戻る', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr5502', UNDEF(0x0), 'AniEv90105End', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), 'AniAttachEqu0482', UNDEF(0x0), 'AniDetachEqu0482', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0610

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

    Label("Loc_141")

    JumpWhenFalse("Loc_121", lowerthan(LoadVar("VAR_0"), INT(16)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_122", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31135 ： 舞台上でサーベルを持って立つ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31135', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0461', 'AniDetachEqu0461', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_122")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_123", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31136 ： 舞台上でサーベルを上に掲げる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31136', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0461', 'AniDetachEqu0461', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_123")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_124", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31136_2 ： 舞台上でサーベルを上に掲げる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31136_2', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0461', 'AniDetachEqu0461', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_124")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_125", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31140 ： 舞台上でマスケット銃を持って立つ'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31140', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0236', 'AniDetachEqu0236', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_125")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_126", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31140r ： 舞台上でマスケット銃を持って走る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31140r', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0236', 'AniDetachEqu0236', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_126")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_127", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv31141 ： 舞台上でマスケット銃を上に掲げる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv31141', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0236', 'AniDetachEqu0236', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_127")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_128", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リィン ： AniEv40946 ： ザイファを左手で持ちつつ右手を上に突き出す'])
    CallFunction("DadaPlayMotion", ['chr0123', 'AniEv40946', INT(0), LoadVar("VAR_1"), '', 'AniAttachPhoneLeftHand', 'AniDetachPhoneLeftHand', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_128")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_129", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : ヴァン ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る'])
    CallFunction("DadaPlayMotion", ['chr0000', 'AniEv71020', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_129")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_130", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv71020 ： ユメがヴァンの服の袖（または腕）を引っ張る(chr5311 ユメ)'])
    CallFunction("DadaPlayMotion", ['chr5311', 'AniEv71020', INT(0), LoadVar("VAR_1"), 'AniSitWait', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_130")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_131", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv90104 ： パドルを下げて持っている'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv90104', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_131")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_132", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv90104 ： パドルを下げて持っている'])
    CallFunction("DadaPlayMotion", ['chr5502', 'AniEv90104', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_132")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_133", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv90105 ： パドルを上げる'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv90105', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_133")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_134", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv90105 ： パドルを上げる'])
    CallFunction("DadaPlayMotion", ['chr5502', 'AniEv90105', INT(0), LoadVar("VAR_1"), 'AniWait', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_134")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_135", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般男性 ： AniEv90105End ： パドルを上げた状態から戻る'])
    CallFunction("DadaPlayMotion", ['chr0500', 'AniEv90105End', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_135")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_136", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : 一般女性 ： AniEv90105End ： パドルを上げた状態から戻る'])
    CallFunction("DadaPlayMotion", ['chr5502', 'AniEv90105End', INT(0), LoadVar("VAR_1"), '', 'AniAttachEqu0482', 'AniDetachEqu0482', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_136")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_137", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_137")

    JumpWhenFalse("Loc_138", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_139')

    Label("Loc_138")

    JumpWhenFalse("Loc_140", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_141')
    JUMP('Loc_139')

    Label("Loc_140")

    JumpWhenFalse("Loc_142", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_143", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_143")

    JUMP('Loc_139')

    Label("Loc_142")

    JUMP('Loc_121')

    Label("Loc_139")

    JUMP('Loc_141')

    Label("Loc_121")

    JumpWhenFalse("Loc_144", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_144")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xbd1b
    set_current_function("DadaPlay0819")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55285 ： アクセルを吹かし身をかがめて急加速', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55285', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ' : リィン ： AniEv55285 ： アクセルを吹かし身をかがめて急加速', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = ['chr0123', UNDEF(0x0), 'AniEv55285', UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions DadaPlay0819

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

    Label("Loc_151")

    JumpWhenFalse("Loc_145", lowerthan(LoadVar("VAR_0"), INT(2)))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_146", equal(LoadVar("VAR_0"), LoadVar("VAR_1")))
    Command("Cmd_system_0B", [LoadVar("VAR_1"), ' : リィン ： AniEv55285 ： アクセルを吹かし身をかがめて急加速'])
    CallFunction("DadaPlayMotion", ['chr0123', 'AniEv55285', INT(0), LoadVar("VAR_1"), '', '', '', '', '', '', '', ''])
    AssignVar("VAR_3", LoadResult(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_146")

    AssignVar("VAR_3", add(LoadVar("VAR_1"), INT(1)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_3")
    JumpWhenFalse("Loc_147", greateroreq(LoadVar("VAR_0"), LoadVar("VAR_1")))
    AssignVar("VAR_3", INT(3))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")

    Label("Loc_147")

    JumpWhenFalse("Loc_148", equal(LoadVar("VAR_2"), INT(0)))
    AssignVar("VAR_3", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")
    JUMP('Loc_149')

    Label("Loc_148")

    JumpWhenFalse("Loc_150", equal(LoadVar("VAR_2"), INT(1)))
    JUMP('Loc_151')
    JUMP('Loc_149')

    Label("Loc_150")

    JumpWhenFalse("Loc_152", equal(LoadVar("VAR_2"), INT(2)))
    JumpWhenFalse("Loc_153", nonequal(LoadVar("VAR_0"), INT(1)))
    AssignVar("VAR_3", subtract(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_3")

    Label("Loc_153")

    JUMP('Loc_149')

    Label("Loc_152")

    JUMP('Loc_145')

    Label("Loc_149")

    JUMP('Loc_151')

    Label("Loc_145")

    JumpWhenFalse("Loc_154", nonequal(Load32(2), ''))
    CallFunction("chr_release", [add(INT(40000), INT(100))])

    Label("Loc_154")

    CallFunction("TALK_END", [])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xbf0b
    set_current_function("PlayTestEv00001")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c03', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71650', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71650', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71650', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71650', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c03', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71650', UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv71650', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71650', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv71650', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayTestEv00001

    CallFunction("camera_lookat", [INT(0), INT(1), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000_c15', '', INT(4)])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5001_c03', '', INT(4)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), FLOAT(-0.5), INT(0), INT(0), INT(0)])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv71650'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv71650'])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniSitWait', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniSitWait', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv71650', INT(0), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv71650', INT(0), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()

    compile()

script()