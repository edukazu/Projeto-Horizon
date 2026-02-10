from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1112",
	varin= [['lastMenuSel', UNDEF(0x0)],['oldAsset', UNDEF(0x1)]],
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
	name= "PlayEv39000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv40520",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv40526",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv40580",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv41510",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv70025",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv74020",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75545",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75550",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75555",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75560",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75570",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv75630",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv82000",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayEv82085",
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
	name= "begin_async",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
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
	name= "chr_move_to_chr_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(1), INT(0)],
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
	name= "chr_turn_to_fit_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_animeclip_frame",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_turn",
	input_args  = [UNDEF(0x1)],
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
	name= "end_async",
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
	name= "event_maya_scene_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_detach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_load_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_release",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_set_origin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_wait_animeclip",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
#original file addr: 0xc958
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
#original file addr: 0xc96e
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
#original file addr: 0xc984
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
#original file addr: 0xc9ae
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
#original file addr: 0xc9c9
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
#original file addr: 0xc9e4
    set_current_function("chr_wait_turn")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn

    Command("Cmd_characters_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc9fa
    set_current_function("chr_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(26), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_animeclip_frame

    Command("Cmd_characters_1A", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xca1a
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
#original file addr: 0xca3a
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
#original file addr: 0xca69
    set_current_function("event_maya_scene_load_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_load_animeclip

    Command("Cmd_event_02", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xca89
    set_current_function("event_maya_scene_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_release

    Command("Cmd_event_03", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xca9f
    set_current_function("event_maya_scene_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_play_animeclip

    Command("Cmd_event_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcaba
    set_current_function("event_maya_scene_wait_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_wait_animeclip

    Command("Cmd_event_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcad0
    set_current_function("event_maya_scene_set_origin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_set_origin

    Command("Cmd_event_06", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcaff
    set_current_function("event_maya_scene_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_chr

    Command("Cmd_event_0B", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcb1f
    set_current_function("event_maya_scene_detach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_chr

    Command("Cmd_event_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcb3a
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
#original file addr: 0xcb47
    set_current_function("begin_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions begin_async

    Command("Cmd_system_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcb5d
    set_current_function("end_async")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

#Instructions end_async

    Command("Cmd_system_11", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcb6a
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
#original file addr: 0xcb77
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
#original file addr: 0xcb9c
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
#original file addr: 0xcbb2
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
#original file addr: 0xcbc9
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
#original file addr: 0xcbea
    set_current_function("chr_move_to_chr_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(68), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_chr_pos

    Command("Cmd_characters_44", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcc23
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
#original file addr: 0xcc3e
    set_current_function("chr_attach_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(140), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_chr

    Command("Cmd_characters_8C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcc6d
    set_current_function("chr_turn_to_fit_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(147), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to_fit_chr

    Command("Cmd_characters_93", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcc9c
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
#original file addr: 0xccc6
    set_current_function("TALK_END")
    add_struct(
	id = 39,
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
#original file addr: 0xcd0f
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
#original file addr: 0xcd18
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
#original file addr: 0xcd3d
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
#original file addr: 0xcd5d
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
#original file addr: 0xcd87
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
#original file addr: 0xcd9d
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
#original file addr: 0xcdaf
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
#original file addr: 0xcdc1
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
#original file addr: 0xcddc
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
#original file addr: 0xcdee
    set_current_function("Init")
#Instructions Init

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xcdf7
    set_current_function("Reinit")
    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1112.TKFront', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", '～部屋です')
    POP2(1)
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), INT(0), INT(0), INT(2), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1112.TKFront'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xce86
    set_current_function("TKFront")
    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '41510: Taking down an attache case while falling on his buttocks (chr0785 Gangster)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "39000: Aaron's weapon is played and blown away in a series of events.", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "40526: Aaron's series of Genesis receptions.", UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '82085:Quatre and Agnès jump on XEROS.', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '82000: Olympia jumping on the right arm of an angel doll holding Genesis in her left hand', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '74020: Van gets up while Yumé runs in, jumps and hugs him.', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "70025: Tourist A grabs Saara's arm in a sequence of events.", UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40520: Viola picks up Genesis and throws it', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '40580: A set of Dantès to be skipped Genesis.', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "75545: Alexandre goes around the skids _in Zin's case", UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "75550: Alexandre goes around to see if he can find a way around _Rixia's case", UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "75555: Alexandre goes around when he sees a chance _Cao's case", UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "75560: Alexandre goes around to see if he can find a way to get around _Shizuna's case", UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '75570: Alexandre comes around when he sees a chance _ Van is going to finish him off.', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '75630: Van vs. Qasim: swordplay to brinksmanship', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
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
	id = 9,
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

    Label("Loc_20")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(20), INT(32)])
    CallFunction("menu_additem", [INT(0), '41510: Abaixando uma maleta enquanto cai de bunda (chr0785 Gangster)', INT(1)])
    CallFunction("menu_additem", [INT(0), '39000: A arma do Aaron é usada e voa longe numa sequência de eventos.', INT(2)])
    CallFunction("menu_additem", [INT(0), '40526: Série de recepções do Genesis pelo Aaron.', INT(3)])
    CallFunction("menu_additem", [INT(0), '82085:Quatre e Agnès pulam no XEROS.', INT(4)])
    CallFunction("menu_additem", [INT(0), '82000: Olympia pulando no braço direito de uma boneca anjo segurando o Genesis na mão esquerda', INT(5)])
    CallFunction("menu_additem", [INT(0), '74020: Van se levanta enquanto Yumé corre, pula e o abraça.', INT(6)])
    CallFunction("menu_additem", [INT(0), '70025: Turista A agarra o braço da Saara numa sequência de eventos.', INT(7)])
    CallFunction("menu_additem", [INT(0), '40520: Viola pega o Genesis e o arremessa', INT(8)])
    CallFunction("menu_additem", [INT(0), '40580: Um conjunto do Dantès para pular o Genesis.', INT(9)])
    CallFunction("menu_additem", [INT(0), "75545: Alexandre goes around the skids _in Zin's case", INT(10)])
    CallFunction("menu_additem", [INT(0), "75550: Alexandre goes around to see if he can find a way around _Rixia's case", INT(11)])
    CallFunction("menu_additem", [INT(0), "75555: Alexandre goes around when he sees a chance _Cao's case", INT(12)])
    CallFunction("menu_additem", [INT(0), "75560: Alexandre goes around to see if he can find a way to get around _Shizuna's case", INT(13)])
    CallFunction("menu_additem", [INT(0), '75570: Alexandre comes around when he sees a chance _ Van is going to finish him off.', INT(14)])
    CallFunction("menu_additem", [INT(0), '75630: Van vs. Qasim: disputa de espadas até o limite', INT(15)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(0)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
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
    JumpWhenFalse("Loc_4", equal(LoadVar("VAR_0"), INT(1)))
    CallFunction("PlayEv41510", [])

    Label("Loc_4")

    JumpWhenFalse("Loc_5", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("PlayEv39000", [])

    Label("Loc_5")

    JumpWhenFalse("Loc_6", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("PlayEv40526", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("PlayEv82085", [])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("PlayEv82000", [])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("PlayEv74020", [])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_0"), INT(7)))
    CallFunction("PlayEv70025", [])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_0"), INT(8)))
    CallFunction("PlayEv40520", [])

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("VAR_0"), INT(9)))
    CallFunction("PlayEv40580", [])

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_0"), INT(10)))
    CallFunction("PlayEv75545", [])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_0"), INT(11)))
    CallFunction("PlayEv75550", [])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("PlayEv75555", [])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_0"), INT(13)))
    CallFunction("PlayEv75560", [])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_0"), INT(14)))
    CallFunction("PlayEv75570", [])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_0"), INT(15)))
    CallFunction("PlayEv75630", [])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_2"), INT(0)))
    POP(4)
    JUMP('Loc_2')

    Label("Loc_19")

    POP(4)
    JUMP('Loc_20')

    Label("Loc_2")

    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xd3cd
    set_current_function("motionTest")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), INT(256), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [INT(40002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40002), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40002), UNDEF(0x0), '<#E_0#B_0#M_0>', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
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
    JumpWhenFalse("Loc_21", nonequal(Load32(1), LoadVar("PARAM_2")))
    CallFunction("chr_release", [INT(40002)])
    CallFunction("chr_create", [INT(40002), LoadVar("PARAM_2"), '', INT(0)])
    CallFunction("chr_set_flag", [INT(40002), or1(INT(16), INT(512))])
    CallFunction("chr_reset_flag", [INT(40002), INT(256)])
    CallFunction("chr_set_pos", [INT(40002), subtract(LoadVar("VAR_3"), INT(1)), LoadVar("VAR_4"), LoadVar("VAR_5"), INT(180)])

    Label("Loc_21")

    AssignVar("VAR_6", LoadVar("PARAM_2"))
    STORE32(1)
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(40002), LoadVar("PARAM_1")])
    Command("SetAnimation", [INT(40002), INT(2), LoadVar("PARAM_1"), INT(-1), INT(1), LoadVar("PARAM_0")])
    Command("Cmd_text_00", [INT(40002), '<#E_0#B_0#M_0>', LoadVar("PARAM_1")])
    CallFunction("wait_prompt", [])
    CallFunction("TALK_END", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xd621
    set_current_function("PlayTestEv00000")
    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvOzigi', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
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
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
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
#original file addr: 0xd829
    set_current_function("PlayEv41510")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0785', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e00kmo00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41510', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chrx000_m_ev41510_st_gs', UNDEF(0x0), 'ev41510_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chrx000_m_ev41510_gs', UNDEF(0x0), 'ev41510_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41510', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev41510_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0785', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e00kmo00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv41510', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chrx000_m_ev41510_st_gs', UNDEF(0x0), 'ev41510_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chrx000_m_ev41510_gs', UNDEF(0x0), 'ev41510_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE00kmo00', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv41510', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev41510_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachE00kmo00', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv41510

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0785', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'e00kmo00', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv41510'])
    CallFunction("event_maya_scene_load_animeclip", ['chrx000_m_ev41510_st_gs', 'ev41510_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chrx000_m_ev41510_gs', 'ev41510_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point2', INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachE00kmo00', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv41510', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev41510_st_gs', INT(0)])
    CallFunction("wait_f", [INT(11)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachE00kmo00', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xdb59
    set_current_function("PlayEv40526")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40526', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40527', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40530', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev40526_st_gs', UNDEF(0x0), 'ev40526_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev40526_gs', UNDEF(0x0), 'ev40526_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40530', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40526', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40526_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0301_c01', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40527', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40526', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40527', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40530', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev40526_st_gs', UNDEF(0x0), 'ev40526_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev40526_gs', UNDEF(0x0), 'ev40526_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40530', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40526', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40526_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0301_c01', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40527', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv40526

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0301_c01', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40526'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40527'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40530'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev40526_st_gs', 'ev40526_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev40526_gs', 'ev40526_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40530', INT(0), FLOAT(1.0), INT(0)])
    AssignVar("VAR_2", '激痛に襲われたように頭を押さえる')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachWeapon', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40526', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev40526_st_gs', INT(0)])
    AssignVar("VAR_2", 'ゲネシスを受け止める')
    POP2(1)
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(10), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(22), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachEqu0301_c01', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40527', INT(0), FLOAT(1.0), INT(0)])
    AssignVar("VAR_2", '前項の状態から叫ぶ')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xdfc8
    set_current_function("PlayEv39000")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0010_l', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0010_r', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39005', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39010', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39015', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39020', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39000_st_gs', UNDEF(0x0), 'ev39000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39000_gs', UNDEF(0x0), 'ev39000_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39005_st_gs', UNDEF(0x0), 'ev39005_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39005_gs', UNDEF(0x0), 'ev39005_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39010_st_gs', UNDEF(0x0), 'ev39010_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39010_gs', UNDEF(0x0), 'ev39010_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39015_st_gs', UNDEF(0x0), 'ev39015_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39015_gs', UNDEF(0x0), 'ev39015_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39020_st_gs', UNDEF(0x0), 'ev39020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39020_gs', UNDEF(0x0), 'ev39020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0010R', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39005', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39005_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0010L', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39010_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39015', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39015_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0010_l', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0010_r', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39005', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39010', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39015', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv39020', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39000_st_gs', UNDEF(0x0), 'ev39000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39000_gs', UNDEF(0x0), 'ev39000_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39005_st_gs', UNDEF(0x0), 'ev39005_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39005_gs', UNDEF(0x0), 'ev39005_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39010_st_gs', UNDEF(0x0), 'ev39010_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39010_gs', UNDEF(0x0), 'ev39010_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39015_st_gs', UNDEF(0x0), 'ev39015_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39015_gs', UNDEF(0x0), 'ev39015_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39020_st_gs', UNDEF(0x0), 'ev39020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0002_m_ev39020_gs', UNDEF(0x0), 'ev39020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0010R', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39005', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39005_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0010L', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39010_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39015', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39015_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv39020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev39020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv39000

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0010_l', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'equ0010_r', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39000'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39005'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39010'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39015'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv39020'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39000_st_gs', 'ev39000_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39000_gs', 'ev39000_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39005_st_gs', 'ev39005_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39005_gs', 'ev39005_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39010_st_gs', 'ev39010_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39010_gs', 'ev39010_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39015_st_gs', 'ev39015_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39015_gs', 'ev39015_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39020_st_gs', 'ev39020_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0002_m_ev39020_gs', 'ev39020_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point2', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachWeapon', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", '武器が弾かれ飛ばされる')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39000', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev39000_st_gs', INT(0)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(5), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachEqu0010R', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'タックルで吹き飛ばされ、もう片方の剣を落とす')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39005', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev39005_st_gs', INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachEqu0010L', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'よろよろと立ち上がる')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39010', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev39010_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", '二歩歩き、前を向いて倒れる')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39015', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev39015_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", '倒れ状態で手を伸ばす')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv39020', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev39020_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xe6fe
    set_current_function("PlayEv82085")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82085', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82085', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82085_st_gs', UNDEF(0x0), 'ev82085_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82085_gs', UNDEF(0x0), 'ev82085_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82090_gs', UNDEF(0x0), 'ev82090_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82095_gs', UNDEF(0x0), 'ev82095_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82095r_gs', UNDEF(0x0), 'ev82095r_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82085_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82085_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82090_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82095_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82095r_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82085', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82085', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82090', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82095r', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82085_st_gs', UNDEF(0x0), 'ev82085_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82085_gs', UNDEF(0x0), 'ev82085_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82090_gs', UNDEF(0x0), 'ev82090_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82095_gs', UNDEF(0x0), 'ev82095_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['rob0001_m_ev82095r_gs', UNDEF(0x0), 'ev82095r_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82085_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82085Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82085_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82090', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82090_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82095_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82095r', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82095r_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv82085

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'rob0001', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0004', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5001', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82085'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82085'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82090'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82090'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv82090'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv82095'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82095r'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82095r'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv82095r'])
    CallFunction("event_maya_scene_load_animeclip", ['rob0001_m_ev82085_st_gs', 'ev82085_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['rob0001_m_ev82085_gs', 'ev82085_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['rob0001_m_ev82090_gs', 'ev82090_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['rob0001_m_ev82095_gs', 'ev82095_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['rob0001_m_ev82095r_gs', 'ev82095r_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point2', INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'ＸＥＲＯＳにカトルが飛び乗る')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82085', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82085', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82085_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_detach_chr", [LoadVar("VAR_1"), INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'ＸＥＲＯＳにカトルが飛び乗るループ')
    POP2(1)
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point', LoadVar("VAR_1"), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82085Loop', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82085Loop', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82085_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    AssignVar("VAR_3", '前項の状態のＸＥＲＯＳにアニエスが乗る')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82090', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82090', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv82090', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82090_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_detach_chr", [LoadVar("VAR_2"), INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'ＸＥＲＯＳにカトルとアニエスが乗った状態')
    POP2(1)
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_2"), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82095', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82095', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv82095', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82095_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'ＸＥＲＯＳにカトルとアニエスが乗った状態で走る')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82095r', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82095r', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv82095r', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82095r_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xef4d
    set_current_function("PlayEv82000")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5116', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82001', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82001', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82000_st_gs', UNDEF(0x0), 'ev82000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82000_gs', UNDEF(0x0), 'ev82000_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82001_st_gs', UNDEF(0x0), 'ev82001_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82001_gs', UNDEF(0x0), 'ev82001_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSetFirstVersion', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0301_c02', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82001', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82001', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5116', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'rob0010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82000', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82001', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv82001', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82000_st_gs', UNDEF(0x0), 'ev82000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82000_gs', UNDEF(0x0), 'ev82000_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82001_st_gs', UNDEF(0x0), 'ev82001_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5116_m_ev82001_gs', UNDEF(0x0), 'ev82001_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniSetFirstVersion', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0301_c02', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82000', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev82000_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82001', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv82001', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv82000

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5116', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'rob0010', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82000'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82000'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv82001'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv82001'])
    CallFunction("event_maya_scene_load_animeclip", ['chr5116_m_ev82000_st_gs', 'ev82000_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5116_m_ev82000_gs', 'ev82000_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5116_m_ev82001_st_gs', 'ev82001_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5116_m_ev82001_gs', 'ev82001_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniSetFirstVersion', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", '左手にゲネシスを持つ天使人形の右腕に飛び乗るオランピア')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachEqu0301_c02', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82000', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82000', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev82000_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_1"), 'Game_Point', LoadVar("VAR_0"), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    AssignVar("VAR_3", '前項の状態から飛び立つ動作')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv82001', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv82001', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xf41c
    set_current_function("PlayEv74020")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74020', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74020', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74022', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74022', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74020_st_gs', UNDEF(0x0), 'ev74020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74020_gs', UNDEF(0x0), 'ev74020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74022_gs', UNDEF(0x0), 'ev74022_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev74020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74022', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74022', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev74020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74020', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74020', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74022', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv74022', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74020_st_gs', UNDEF(0x0), 'ev74020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74020_gs', UNDEF(0x0), 'ev74020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev74022_gs', UNDEF(0x0), 'ev74022_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev74020_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74022', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv74022', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev74020_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv74020

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(103)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5311', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv74020'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv74020'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv74022'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv74022'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev74020_st_gs', 'ev74020_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev74020_gs', 'ev74020_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev74022_gs', 'ev74022_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", 'ヴァンが立ち上がりつつユメが走り込んでジャンプして抱きつく')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv74020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv74020', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev74020_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_3", '前項の状態からユメがヴァンから離れる')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv74022', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv74022', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev74020_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvWait', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEvWait', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xf88b
    set_current_function("PlayEv70025")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5317', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5318', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0712', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e03kmo07', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70025', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70025', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70030_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70030_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035_2', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70025_st_gs', UNDEF(0x0), 'ev70025_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70025_gs', UNDEF(0x0), 'ev70025_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70030_st_gs', UNDEF(0x0), 'ev70030_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70030_gs', UNDEF(0x0), 'ev70030_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70035_st_gs', UNDEF(0x0), 'ev70035_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70035_gs', UNDEF(0x0), 'ev70035_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point4', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point5', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70025', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70025', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70025_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE03kmo07', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70030_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70030_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70030_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70035_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachE03kmo07', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70035_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5317', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5318', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0712', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'e03kmo07', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70025', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70025', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70030_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70030_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035_2', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv70035_2', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70025_st_gs', UNDEF(0x0), 'ev70025_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70025_gs', UNDEF(0x0), 'ev70025_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70030_st_gs', UNDEF(0x0), 'ev70030_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70030_gs', UNDEF(0x0), 'ev70030_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70035_st_gs', UNDEF(0x0), 'ev70035_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5003_m_ev70035_gs', UNDEF(0x0), 'ev70035_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point4', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point5', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70025', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70025', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70025_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachE03kmo07', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70030_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70030_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70030_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv70035_2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70035_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniDetachE03kmo07', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev70035_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv70025

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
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
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5003', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr5317', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5318', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr0503', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0712', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'e03kmo07', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv70025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv70025'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv70030_2'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv70030_2'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv70035'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv70035'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv70035_2'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_3"), 'AniEv70035'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_4"), 'AniEv70035_2'])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70025_st_gs', 'ev70025_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70025_gs', 'ev70025_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70030_st_gs', 'ev70030_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70030_gs', 'ev70030_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70035_st_gs', 'ev70035_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5003_m_ev70035_gs', 'ev70035_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_2"), 'Game_Point2', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_3"), 'Game_Point3', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_4"), 'Game_Point4', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_5"), 'Game_Point5', INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_6", '観光客Aがサァラの腕を掴む')
    POP2(1)
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv70025', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv70025', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev70025_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_6", '導力シーシャを持った観光客Bがシャヒーナの腕を掴む')
    POP2(1)
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_4"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniAttachE03kmo07', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv70030_2', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv70030_2', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev70030_st_gs', INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    AssignVar("VAR_6", '導力シーシャを持った観光客Bがシャヒーナの腕を掴む')
    POP2(1)
    CallFunction("chr_reset_flag", [LoadVar("VAR_0"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv70035', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv70035', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv70035_2', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv70035', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv70035_2', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev70035_st_gs', INT(0)])
    CallFunction("wait_f", [INT(30)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniDetachE03kmo07', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_5"), INT(2)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev70035_gs', INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    CallFunction("chr_release", [LoadVar("VAR_3")])
    CallFunction("chr_release", [LoadVar("VAR_4")])
    CallFunction("chr_release", [LoadVar("VAR_5")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x1014f
    set_current_function("PlayEv40520")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5115', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40520', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40525', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5115_m_ev40525_st_gs', UNDEF(0x0), 'ev40525_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5115_m_ev40525_gs', UNDEF(0x0), 'ev40525_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0301_c01', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40520', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40520', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40525', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40525_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5115', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40520', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40525', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5115_m_ev40525_st_gs', UNDEF(0x0), 'ev40525_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr5115_m_ev40525_gs', UNDEF(0x0), 'ev40525_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0301_c01', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40520', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40520', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40525', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40525_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv40520

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr5115', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0301_c01', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40520'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40525'])
    CallFunction("event_maya_scene_load_animeclip", ['chr5115_m_ev40525_st_gs', 'ev40525_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr5115_m_ev40525_gs', 'ev40525_gs', INT(0)])
    CallFunction("end_async", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachEqu0301_c01', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40520', INT(0), INT(1)])
    CallFunction("wait_f", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40520', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40525', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev40525_st_gs', INT(0)])
    AssignVar("VAR_2", 'ゲネシスを投げる')
    POP2(1)
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(37), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(45), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1055c
    set_current_function("PlayEv40580")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0116', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 't20isu01c', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40580', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40585', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40590', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40595', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_m_ev40595_st_gs', UNDEF(0x0), 'ev40595_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_m_ev40595_gs', UNDEF(0x0), 'ev40595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0301_c02LH', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40580', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40580', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40585', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40590', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40595', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40595_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0301_c02LH', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0116', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'equ0301_c02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 't20isu01c', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40580', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40585', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40590', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv40595', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_m_ev40595_st_gs', UNDEF(0x0), 'ev40595_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0116_m_ev40595_gs', UNDEF(0x0), 'ev40595_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniAttachEqu0301_c02LH', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40580', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40580', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40585', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40590', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv40595', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev40595_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniDetachEqu0301_c02LH', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv40580

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0116', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'equ0301_c02', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 't20isu01c', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40580'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40585'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40590'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv40595'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0116_m_ev40595_st_gs', 'ev40595_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0116_m_ev40595_gs', 'ev40595_gs', INT(0)])
    CallFunction("end_async", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniAttachEqu0301_c02LH', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40580', INT(0), INT(1)])
    CallFunction("wait_f", [INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("VAR_0"), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40580', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40585', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40590', INT(-1), INT(1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv40595', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev40595_st_gs', INT(0)])
    AssignVar("VAR_3", 'ゲネシスが弾き飛ばされ、地面に転がる')
    POP2(1)
    CallFunction("chr_wait_animeclip_frame", [LoadVar("VAR_0"), INT(17), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_1"), INT(2)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniDetachEqu0301_c02LH', INT(-1), INT(1), INT(1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x10a46
    set_current_function("PlayEv75545")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0111', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75545', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75545', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75545', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75545', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0111', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75545', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75545', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75545', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75545', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75545

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0111', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv31000Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75545'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv75545'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.40599989891052246), INT(0), FLOAT(2.226999282836914), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlDeadLoop', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv31000Loop', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    AssignVar("VAR_3", 'アレクサンドルが戦闘不能状態からアーロンの突きつけていた双剣を弾き飛ばしつつ側に回り込み頭部を殴ろうとする')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(1.299999713897705), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [LoadVar("VAR_2")])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75545', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv75545', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_3", '前項の状態のアレクサンドルにジンが打撃を与えた状態')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x10fc9
    set_current_function("PlayEv75550")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5113', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5113', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75550', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75550', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75550

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5113', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv31000Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75550'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75550'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv75550'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.40599989891052246), INT(0), FLOAT(2.226999282836914), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlDeadLoop', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv31000Loop', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    AssignVar("VAR_3", 'アレクサンドルが戦闘不能状態からアーロンの突きつけていた双剣を弾き飛ばしつつ側に回り込み頭部を殴ろうとする')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_1"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(2.5), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_1"), LoadVar("VAR_0"), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(1.5), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [LoadVar("VAR_1")])
    CallFunction("chr_wait_turn", [LoadVar("VAR_2")])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75550', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75550', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv75550', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_3", 'AniEv75540のアレクサンドルの攻撃をリーシャが止めた状態')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x1161a
    set_current_function("PlayEv75555")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0301', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75555', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75555', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0301', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75555', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75555', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75555', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75555

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0301', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv31000Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75555'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv75555'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.40599989891052246), INT(0), FLOAT(2.226999282836914), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlDeadLoop', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv31000Loop', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    AssignVar("VAR_3", 'アレクサンドルが戦闘不能状態からアーロンの突きつけていた双剣を弾き飛ばしつつ側に回り込み頭部を殴ろうとする')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(-0.5), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [LoadVar("VAR_2")])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75555', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv75555', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_3", '前項の状態のアレクサンドルにツァオが経絡を突く(chr0301 ツァオ)')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x11b9d
    set_current_function("PlayEv75560")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5117', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75560', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75560', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75560', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75560', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5117', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75560', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75560', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75560', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75560', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75560

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5117', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv31000Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75560'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEv75560'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.40599989891052246), INT(0), FLOAT(2.226999282836914), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlDeadLoop', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv31000Loop', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    AssignVar("VAR_3", 'アレクサンドルが戦闘不能状態からアーロンの突きつけていた双剣を弾き飛ばしつつ側に回り込み頭部を殴ろうとする')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(-0.5999999046325684), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [LoadVar("VAR_2")])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75560', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv75560', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_3", 'AniEv75540の状態のアレクサンドルにシズナが当て身を当てる')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x12120
    set_current_function("PlayEv75570")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75570', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvFieldAttack', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75570', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFieldAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0114', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv31000Loop', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75540', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75570', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEvFieldAttack', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0114_m_ev75540_gs', UNDEF(0x0), 'ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.40599989891052246), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(2.226999282836914), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvBtlDeadLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv31000Loop', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75540', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75540_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75570', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvFieldAttack', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75570

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", add(INT(40000), INT(102)))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0114', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0002', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr0000', '', or1(or1(INT(4), INT(8)), INT(2))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv31000Loop'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75540'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75570'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_2"), 'AniEvFieldAttack'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0114_m_ev75540_gs', 'ev75540_gs', INT(0)])
    CallFunction("end_async", [])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(0.40599989891052246), INT(0), FLOAT(2.226999282836914), INT(180)])
    CallFunction("chr_set_pos", [LoadVar("VAR_1"), INT(0), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEvBtlDeadLoop', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv31000Loop', INT(-1), INT(1)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75540', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75540_gs', INT(0)])
    AssignVar("VAR_3", 'アレクサンドルが戦闘不能状態からアーロンの突きつけていた双剣を弾き飛ばしつつ側に回り込み頭部を殴ろうとする')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("chr_set_flag", [LoadVar("VAR_1"), INT(2)])
    CallFunction("chr_reset_flag", [LoadVar("VAR_2"), INT(2)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_0"), LoadVar("VAR_0"), INT(-90), INT(0), INT(0), INT(3)])
    CallFunction("chr_move_to_chr_pos", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(0), INT(0), FLOAT(3.0), INT(0), INT(0), INT(65536)])
    CallFunction("chr_turn_to_fit_chr", [LoadVar("VAR_2"), LoadVar("VAR_0"), INT(180), INT(0), INT(0), INT(3)])
    CallFunction("chr_wait_turn", [LoadVar("VAR_2")])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75570', INT(-1), INT(1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEvFieldAttack', INT(-1), INT(1), INT(1)])
    AssignVar("VAR_3", 'AniEv75540の状態のアレクサンドルが膝をついて前のめりに倒れる')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    CallFunction("chr_release", [LoadVar("VAR_2")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0x126f7
    set_current_function("PlayEv75630")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0303', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75630', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75630', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75635', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75635', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75630_st_gs', UNDEF(0x0), 'ev75630_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75630_gs', UNDEF(0x0), 'ev75630_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75635_st_gs', UNDEF(0x0), 'ev75635_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75635_gs', UNDEF(0x0), 'ev75635_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0070', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75630', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75630', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75630_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2569999694824219), UNDEF(0x0), FLOAT(1.2789998054504395), UNDEF(0x0), FLOAT(5.802999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75635', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75635', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75635_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0303', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75630', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75630', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75635', UNDEF(0x0)],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'AniEv75635', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75630_st_gs', UNDEF(0x0), 'ev75630_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75630_gs', UNDEF(0x0), 'ev75630_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75635_st_gs', UNDEF(0x0), 'ev75635_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = ['chr0000_m_ev75635_gs', UNDEF(0x0), 'ev75635_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachWeapon', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(3), UNDEF(0x0), 'AniAttachEqu0070', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75630', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75630', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75630_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.2569999694824219), UNDEF(0x0), FLOAT(1.2789998054504395), UNDEF(0x0), FLOAT(5.802999496459961), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75635', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv75635', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = ['ev75635_st_gs', UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PlayEv75630

    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_flag", [INT(40000), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", add(INT(40000), INT(101)))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [LoadVar("VAR_0"), 'chr0000', '', or1(INT(4), INT(8))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0303', '', or1(INT(4), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75630'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75630'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_1"), 'AniEv75635'])
    CallFunction("chr_load_animeclip_by_anifunc", [LoadVar("VAR_0"), 'AniEv75635'])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev75630_st_gs', 'ev75630_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev75630_gs', 'ev75630_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev75635_st_gs', 'ev75635_st_gs', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['chr0000_m_ev75635_gs', 'ev75635_gs', INT(0)])
    CallFunction("end_async", [])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(3), 'AniAttachWeapon', INT(-1), INT(1)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(3), 'AniAttachEqu0070', INT(-1), INT(1)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_0"), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [LoadVar("VAR_1"), 'Game_Point1', INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75630', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75630', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75630_st_gs', INT(0)])
    AssignVar("VAR_2", 'AniEv75630 ヴァン対カシム：剣劇から鍔迫り合い')
    POP2(1)
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("camera_lookat", [FLOAT(-0.2569999694824219), FLOAT(1.2789998054504395), FLOAT(5.802999496459961), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniEv75635', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv75635', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev75635_st_gs', INT(0)])
    AssignVar("VAR_2", 'AniEv75635 ヴァン対カシム：剣劇から鍔迫り合い2')
    POP2(1)
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_flag", [INT(40000), INT(2)])
    CallFunction("chr_release", [LoadVar("VAR_0")])
    CallFunction("chr_release", [LoadVar("VAR_1")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()

    compile()

script()