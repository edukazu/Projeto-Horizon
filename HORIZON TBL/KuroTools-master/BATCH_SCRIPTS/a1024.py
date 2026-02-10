from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1024",
	varin= [],
	varout= [],
    )
    add_function(
	name= "BASKETBALL_START",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ChangeParty",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "CheckEquip",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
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
	name= "EVENT_FINALIZE",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EVENT_NEXT",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EV_BigBossBattle",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_BossBattle",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_GrendelBattle",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MG_BASKETBALL_ACTIVITY",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MG_BASKETBALL_ACTIVITY_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MG_BASKETBALL_TEST",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MG_BASKETBALL_TEST_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MgBasketball",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_MgBasketballCharaTest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_NoGameOverBattle",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestCamera",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestCurveMove",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestJumpMove",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestLook",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestMove",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestMove2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestMove3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestMoveToChr",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestMoveToChrPos",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestOnDeadEvent",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestRollingMove",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestSlopeMove",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_TestTurnTo",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_WorkBattle",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_autosave_point",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EventJump",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FC_TestEffect",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "FC_TestString",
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
	name= "MG_BasketballTest",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MV_RouteMoveNearBattle",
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
	name= "SetHollowCoreLevel",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "SetOrbment",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "StatusUp",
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
	name= "TK_Front1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TK_Front2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Tbox_SET",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestAddCraft",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestChrClone",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestMaterial",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestOpenNote",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "TestVoice",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "btl_is_battle",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0xa)],
	output_args = [INT(65535), ''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_monster_set_level",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_sboost_gauge_add_value",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_fov",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "camera_lookat_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_lookat_chr2",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_rotate_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_change_skin",
	input_args  = [UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(0)],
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
	name= "chr_create_clone",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_add",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_reset",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_curve_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_get_jump_max_height_time_remain",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_jump_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_animeclip_group",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_dir",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_look_reset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_forward",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_move_to_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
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
	name= "chr_replace_material",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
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
	name= "chr_set_move_easing",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_rim_power",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_specular",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_stealth",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "chr_status_add_craft",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_check_arts",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_check_artsdriver",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_check_equip",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_check_hollowcore",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_check_quartz",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_clear_craft",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_remove_craft",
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
	name= "chr_status_set_artsdriver",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_set_quartz_slot_all_unlock",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_status_set_quartz_slot_level",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_turn_to",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_move",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_wait_turn_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_close_wait_event_jump_menu",
	input_args  = [UNDEF(0x5), UNDEF(0x5), UNDEF(0x5)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_event_jump_menu",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "debug_monster_select_menu",
	input_args  = [UNDEF(0x2)],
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
	name= "effect_release",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_transform",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_stop",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_wait",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "fade_in",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_out",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "fade_wait",
	input_args  = [UNDEF(0x9)],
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
	name= "global_work",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_add",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "item_set_hollow_core_level",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_event_box_set_enable",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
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
	name= "map_set_heal_obj",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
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
	name= "mes_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_coordinate",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_popup_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_popup_reset_pos",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_reset_coordinate",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "minigame_wait",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "on_dead",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "party_apply_charas",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "party_reset_max_count",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "party_set_max_count",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_voice",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)],
	b0= 0x1,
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

    add_function(
	name= "wait_terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xb4bc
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
#original file addr: 0xb4ce
    set_current_function("set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_flag

    Command("Cmd_system_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb4e4
    set_current_function("reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag

    Command("Cmd_system_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb4fa
    set_current_function("wait_terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions wait_terminate

    Command("Cmd_system_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb515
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
#original file addr: 0xb52b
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
#original file addr: 0xb555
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
#original file addr: 0xb570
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
#original file addr: 0xb58b
    set_current_function("chr_look_dir")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_dir

    Command("Cmd_characters_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb5b0
    set_current_function("chr_look_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_reset

    Command("Cmd_characters_08", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb5cb
    set_current_function("chr_move_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to

    Command("Cmd_characters_09", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb5ff
    set_current_function("chr_move_forward")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_forward

    Command("Cmd_characters_0A", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb629
    set_current_function("chr_wait_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_move

    Command("Cmd_characters_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb63f
    set_current_function("chr_stop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_move

    Command("Cmd_characters_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb65a
    set_current_function("chr_set_move_easing")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_move_easing

    Command("Cmd_characters_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb67a
    set_current_function("chr_turn_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_turn_to

    Command("Cmd_characters_0E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb6a4
    set_current_function("chr_curve_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_reset

    Command("Cmd_characters_11", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb6ba
    set_current_function("chr_curve_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_add

    Command("Cmd_characters_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb6df
    set_current_function("chr_curve_to")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_curve_to

    Command("Cmd_characters_13", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb704
    set_current_function("chr_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_color

    Command("Cmd_characters_14", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb738
    set_current_function("chr_set_specular")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_specular

    Command("Cmd_characters_16", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb771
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
#original file addr: 0xb79b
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
#original file addr: 0xb7ca
    set_current_function("camera_rotate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate

    Command("Cmd_camera_02", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb7f9
    set_current_function("camera_distance")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_distance

    Command("Cmd_camera_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb81e
    set_current_function("camera_fov")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_fov

    Command("Cmd_camera_04", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb843
    set_current_function("fade_in")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_in

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb868
    set_current_function("fade_out")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_out

    Command("Cmd_unknown_1_00", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb88d
    set_current_function("fade_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions fade_wait

    Command("Cmd_unknown_1_event_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8a3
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
#original file addr: 0xb8b0
    set_current_function("mes_popup_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_popup_close_wait

    Command("Cmd_text_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8c6
    set_current_function("global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions global_work

    Command("Cmd_system_0C", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8d8
    set_current_function("debug_monster_select_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions debug_monster_select_menu

    Command("Cmd_unknown_4_0B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8ee
    set_current_function("debug_event_jump_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

#Instructions debug_event_jump_menu

    Command("Cmd_unknown_4_0C", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb8fb
    set_current_function("debug_close_wait_event_jump_menu")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(10), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions debug_close_wait_event_jump_menu

    Command("Cmd_unknown_4_0D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb917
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
#original file addr: 0xb92d
    set_current_function("map_event_box_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_event_box_set_enable

    Command("Cmd_map_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb948
    set_current_function("map_set_heal_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(52), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_heal_obj

    Command("Cmd_map_34", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb96d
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
#original file addr: 0xb992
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
#original file addr: 0xb9a8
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
#original file addr: 0xb9bf
    set_current_function("chr_load_animeclip_group")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(35), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_load_animeclip_group

    Command("Cmd_characters_23", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xb9da
    set_current_function("chr_move_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(67), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_move_to_chr

    Command("Cmd_characters_43", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xba09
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
#original file addr: 0xba42
    set_current_function("chr_set_rim_power")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(106), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_rim_power

    Command("Cmd_characters_6A", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xba71
    set_current_function("chr_set_stealth")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_stealth

    Command("Cmd_characters_6B", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xba96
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
#original file addr: 0xbab1
    set_current_function("chr_create_clone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_clone

    Command("Cmd_characters_70", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbad1
    set_current_function("chr_jump_to_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(115), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_jump_to_chr

    Command("Cmd_characters_73", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb05
    set_current_function("chr_get_jump_max_height_time_remain")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(117), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_get_jump_max_height_time_remain

    Command("Cmd_characters_75", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb17
    set_current_function("chr_set_display_name")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(120), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_display_name

    Command("Cmd_characters_78", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb32
    set_current_function("chr_wait_turn_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(135), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_wait_turn_ratio

    Command("Cmd_characters_87", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb4d
    set_current_function("chr_replace_material")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(142), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_replace_material

    Command("Cmd_characters_8E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb68
    set_current_function("chr_is_exist")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_is_exist

    Command("Cmd_characters_97", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb7a
    set_current_function("chr_change_skin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(158), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_change_skin

    Command("Cmd_characters_9E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbb9a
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
#original file addr: 0xbbba
    set_current_function("chr_status_clear_craft")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_clear_craft

    Command("Cmd_battlestatus_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbbd0
    set_current_function("chr_status_add_craft")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_add_craft

    Command("Cmd_battlestatus_02", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbbe7
    set_current_function("chr_status_remove_craft")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_remove_craft

    Command("Cmd_battlestatus_21", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc02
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
#original file addr: 0xbc1d
    set_current_function("chr_status_check_arts")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_arts

    Command("Cmd_battlestatus_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc34
    set_current_function("chr_status_check_equip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_equip

    Command("Cmd_battlestatus_0A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc4b
    set_current_function("chr_status_check_quartz")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_quartz

    Command("Cmd_battlestatus_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc62
    set_current_function("chr_status_set_quartz_slot_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set_quartz_slot_level

    Command("Cmd_battlestatus_0E", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc87
    set_current_function("chr_status_set_quartz_slot_all_unlock")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set_quartz_slot_all_unlock

    Command("Cmd_battlestatus_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbc9d
    set_current_function("chr_status_set_artsdriver")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_set_artsdriver

    Command("Cmd_battlestatus_11", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbcbd
    set_current_function("chr_status_check_artsdriver")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_artsdriver

    Command("Cmd_battlestatus_13", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbcd4
    set_current_function("chr_status_check_hollowcore")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_check_hollowcore

    Command("Cmd_battlestatus_16", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbceb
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
#original file addr: 0xbd01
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
#original file addr: 0xbd21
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
#original file addr: 0xbd3c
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
#original file addr: 0xbd52
    set_current_function("party_apply_charas")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_apply_charas

    Command("Cmd_party_06", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbd68
    set_current_function("party_set_max_count")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_set_max_count

    Command("Cmd_party_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbd83
    set_current_function("party_reset_max_count")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_reset_max_count

    Command("Cmd_party_0F", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbd99
    set_current_function("camera_lookat_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr

    Command("Cmd_camera_0F", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbdd2
    set_current_function("camera_lookat_chr2")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_lookat_chr2

    Command("Cmd_camera_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe0b
    set_current_function("camera_rotate_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_rotate_chr

    Command("Cmd_camera_11", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe3f
    set_current_function("btl_monster_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_create

    Command("Cmd_btl_11", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe5b
    set_current_function("btl_monster_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_release

    Command("Cmd_btl_12", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe71
    set_current_function("btl_monster_reset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_reset

    Command("Cmd_btl_13", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbe91
    set_current_function("btl_monster_set_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_monster_set_level

    Command("Cmd_btl_15", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbeac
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
#original file addr: 0xbecc
    set_current_function("btl_sboost_gauge_add_value")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(31), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_sboost_gauge_add_value

    Command("Cmd_btl_1F", [INT(1), LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbee8
    set_current_function("btl_is_battle")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_is_battle

    Command("Cmd_btl_20", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbefa
    set_current_function("minigame_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions minigame_wait

    Command("Cmd_unknown_11_01", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbf07
    set_current_function("BASKETBALL_START")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(27), UNDEF(0x0), INT(0), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions BASKETBALL_START

    Command("Cmd_unknown_11_00", [INT(6), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xbf41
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
#original file addr: 0xbf6b
    set_current_function("TALK_END")
    add_struct(
	id = 124,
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
#original file addr: 0xbfb4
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
#original file addr: 0xbfd3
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
#original file addr: 0xbffa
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
#original file addr: 0xc012
    set_current_function("EVENT_NEXT")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EVENT_NEXT

    CallFunctionFromAnotherScript("system", "OnEventNext", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc036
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
#original file addr: 0xc03f
    set_current_function("mes_popup_reset_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

#Instructions mes_popup_reset_pos

    Command("Cmd_text_05", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc04c
    set_current_function("mes_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_close_wait

    Command("Cmd_text_09", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc062
    set_current_function("mes_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_coordinate

    Command("Cmd_text_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc087
    set_current_function("mes_reset_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

#Instructions mes_reset_coordinate

    Command("Cmd_text_0B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc094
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
#original file addr: 0xc0b9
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
#original file addr: 0xc0d9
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
#original file addr: 0xc103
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
#original file addr: 0xc119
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
#original file addr: 0xc12b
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
#original file addr: 0xc13d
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
#original file addr: 0xc158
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
#original file addr: 0xc16a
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
#original file addr: 0xc18f
    set_current_function("effect_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_release

    Command("Cmd_unknown_5_01", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc1af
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
#original file addr: 0xc1de
    set_current_function("effect_stop")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_stop

    Command("Cmd_unknown_5_03", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc203
    set_current_function("effect_set_transform")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform

    Command("Cmd_unknown_5_04", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc24b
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
#original file addr: 0xc2a2
    set_current_function("effect_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_wait

    Command("Cmd_unknown_5_0C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc2bd
    set_current_function("sound_play_voice")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_voice

    Command("Cmd_sound_20", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc2f1
    set_current_function("item_add")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_add

    Command("Cmd_unknown_6_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc311
    set_current_function("item_set_hollow_core_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(16), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions item_set_hollow_core_level

    Command("Cmd_unknown_6_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc331
    set_current_function("Init")
    add_struct(
	id = 133,
	nb_sth1 = 0x0,
	array2 = ['t_mon_a1024', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(167), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 130,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

#Instructions Init

    AssignVar("VAR_0", '遠藤部屋です')
    POP2(1)
    CallFunction("map_load_mons_table", ['t_mon_a1024'])
    CallFunction("flag", [INT(152)])
    JumpWhenFalse("Loc_2", isfalse(LoadResult(0)))
    CallFunction("set_flag", [INT(152)])
    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(2), INT(-1), INT(0)])
    CallFunction("party_join", [INT(21), INT(-1), INT(0)])
    CallFunction("party_join", [INT(151), INT(-1), INT(0)])
    CallFunction("party_join", [INT(18), INT(-1), INT(0)])
    CallFunction("chr_status_add_arts", [INT(1), INT(167)])
    CallFunction("chr_status_set_quartz_slot_all_unlock", [INT(0)])
    CallFunction("chr_status_set_quartz_slot_all_unlock", [INT(1)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    CallFunction("chr_status_set", [INT(0), INT(0), INT(5)])
    CallFunction("chr_status_set", [INT(0), INT(1), INT(0)])
    CallFunction("btl_sboost_gauge_add_value", [INT(100)])
    CallFunction("btl_sboost_gauge_add_value", [INT(100)])
    CallFunction("item_add", [INT(20), INT(10), INT(0)])

    Label("Loc_2")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc524
    set_current_function("Reinit")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), 'Combat Tests', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40100), UNDEF(0x0), 'a1024.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), 'system test', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40101), UNDEF(0x0), 'a1024.TK_Front1', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), 'chr9990', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), 'event testing', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [INT(40102), UNDEF(0x0), 'a1024.TK_Front2', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 134,
	nb_sth1 = 0x0,
	array2 = ['HealObj00', UNDEF(0x0), INT(1), UNDEF(0x0), INT(153), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunction("chr_create", [INT(40100), 'chr9990', '', INT(0)])
    CallFunction("chr_set_display_name", [INT(40100), 'Testes de Combate'])
    CallFunction("chr_set_pos", [INT(40100), INT(-1), INT(0), INT(0), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40100), 'a1024.TK_Front'])
    CallFunction("chr_create", [INT(40101), 'chr9990', '', INT(0)])
    CallFunction("chr_set_display_name", [INT(40101), 'teste de sistema'])
    CallFunction("chr_set_pos", [INT(40101), INT(2), INT(0), INT(0), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40101), 'a1024.TK_Front1'])
    CallFunction("chr_create", [INT(40102), 'chr9990', '', INT(0)])
    CallFunction("chr_set_display_name", [INT(40102), 'teste de evento'])
    CallFunction("chr_set_pos", [INT(40102), INT(5), INT(0), INT(0), INT(180)])
    CallFunction("chr_set_talk_event", [INT(40102), 'a1024.TK_Front2'])
    CallFunction("Tbox_SET", [])
    CallFunction("map_set_heal_obj", ['HealObj00', INT(1), INT(153), INT(0)])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc710
    set_current_function("Tbox_SET")
#Instructions Tbox_SET

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xc719
    set_current_function("TK_Front")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat test 1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat Test 2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Combat test 4 (slope)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'boss battle', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'megabattle', UNDEF(0x0), INT(101), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Grendel Battle (T) \\', UNDEF(0x0), INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vs. Grendel', UNDEF(0x0), INT(113), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'No Game Over Game', UNDEF(0x0), INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Defeat the enemy and the event begins.', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Initialize monster placement', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Repopulate monsters', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Go to a0403', UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'cattle test', UNDEF(0x0), INT(900), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Working character combat >>', UNDEF(0x0), INT(8000), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Enemy Selection >>', UNDEF(0x0), INT(9000), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_01_01', UNDEF(0x0), 'btl_test', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_02_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(25.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(45.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_04_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(49980), UNDEF(0x0), 'Kill me!', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a0403', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = ['', UNDEF(0x0)],
    )

#Instructions TK_Front

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(20), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Teste de combate 1', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Teste de Combate 2', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de combate 4 (declive)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'batalha de chefe', INT(100)])
    CallFunction("menu_additem", [INT(0), 'megabatalha', INT(101)])
    CallFunction("menu_additem", [INT(0), 'Batalha Grendel (T) \\', INT(112)])
    CallFunction("menu_additem", [INT(0), 'vs. Grendel', INT(113)])
    CallFunction("menu_additem", [INT(0), 'Jogo Sem Game Over', INT(130)])
    CallFunction("menu_additem", [INT(0), 'Derrote o inimigo e o evento começa.', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Inicializar colocação de monstros', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Repopular monstros', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Ir para a0403', INT(800)])
    CallFunction("menu_additem", [INT(0), 'teste de gado', INT(900)])
    CallFunction("menu_additem", [INT(0), 'Combate de personagem de trabalho >>', INT(8000)])
    CallFunction("menu_additem", [INT(0), 'Seleção de Inimigo >>', INT(9000)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_3", LoadResult(0))
    CallFunction("TALK_END", [])
    JUMP('Loc_4')

    Label("Loc_3")

    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_5", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_6", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_7", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_8", equal(LoadResult(0), INT(100)))
    JumpWhenTrue("Loc_9", equal(LoadResult(0), INT(101)))
    JumpWhenTrue("Loc_10", equal(LoadResult(0), INT(112)))
    JumpWhenTrue("Loc_11", equal(LoadResult(0), INT(113)))
    JumpWhenTrue("Loc_12", equal(LoadResult(0), INT(130)))
    JumpWhenTrue("Loc_13", equal(LoadResult(0), INT(14)))
    JumpWhenTrue("Loc_14", equal(LoadResult(0), INT(15)))
    JumpWhenTrue("Loc_15", equal(LoadResult(0), INT(16)))
    JumpWhenTrue("Loc_16", equal(LoadResult(0), INT(800)))
    JumpWhenTrue("Loc_17", equal(LoadResult(0), INT(900)))
    JumpWhenTrue("Loc_18", equal(LoadResult(0), INT(8000)))
    JumpWhenTrue("Loc_19", equal(LoadResult(0), INT(9000)))
    JUMP('Loc_4')

    Label("Loc_5")

    CallFunction("TALK_END", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(40.0), INT(0)])
    CallFunction("btl_start", ['BT_AREA_01_01', 'btl_test', or1(INT(16), INT(512))])
    JUMP('Loc_4')

    Label("Loc_6")

    CallFunction("TALK_END", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(40.0), FLOAT(0.0), FLOAT(25.0), INT(0)])
    CallFunction("btl_start", ['BT_AREA_02_01', '', or1(INT(16), INT(512))])
    JUMP('Loc_4')

    Label("Loc_7")

    CallFunction("TALK_END", [])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(25.0), FLOAT(0.0), FLOAT(45.0), INT(0)])
    CallFunction("btl_start", ['BT_AREA_04_01', '', or1(INT(16), INT(512))])
    JUMP('Loc_4')

    Label("Loc_8")

    CallFunction("TALK_END", [])
    CallFunction("EV_BossBattle", [])
    JUMP('Loc_4')

    Label("Loc_9")

    CallFunction("TALK_END", [])
    CallFunction("EV_BigBossBattle", [])
    JUMP('Loc_4')

    Label("Loc_10")

    CallFunction("EV_GrendelBattle", [INT(0)])
    JUMP('Loc_4')

    Label("Loc_11")

    CallFunction("EV_GrendelBattle", [INT(1)])
    JUMP('Loc_4')

    Label("Loc_12")

    CallFunction("EV_NoGameOverBattle", [])
    JUMP('Loc_4')

    Label("Loc_13")

    CallFunction("TALK_END", [])
    CallFunction("set_flag", [INT(150)])
    Command("Cmd_text_00", [INT(49980), 'Me mata!'])
    CallFunction("wait_prompt", [])
    JUMP('Loc_4')

    Label("Loc_14")

    CallFunction("btl_monster_reset", [or1(INT(2), INT(4)), INT(65535), ''])
    CallFunction("TALK_END", [])
    JUMP('Loc_4')

    Label("Loc_15")

    CallFunction("btl_monster_reset", [INT(16), INT(65535), ''])
    CallFunction("TALK_END", [])
    JUMP('Loc_4')

    Label("Loc_16")

    Command("Cmd_map_00", ['a0403'])
    JUMP('Loc_4')

    Label("Loc_17")

    CallFunction("TALK_END", [])
    CallFunction("chr_set_pos", [INT(65533), INT(10), INT(0), INT(0), INT(0)])
    JUMP('Loc_4')

    Label("Loc_18")

    CallFunction("EV_WorkBattle", [])
    JUMP('Loc_4')

    Label("Loc_19")

    CallFunction("TALK_END", [])
    CallFunction("debug_monster_select_menu", [''])
    JUMP('Loc_4')

    Label("Loc_4")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xcdda
    set_current_function("TK_Front1")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'character test', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects Testing >>', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Rim specular test 1', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Rim Specular Test 2', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'material test', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Party Change >>', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Status Permanent Upgrade >>', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hollow core level setting >>', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Ovement setting >>', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Equipment and quartz confirmation >>', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Craft Acquisition Test >>', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Notebook unlock >>', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr_create_clone >>', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'voice test >>', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Front1

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(16), INT(24)])
    CallFunction("menu_additem", [INT(0), 'teste de personagem', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de Efeitos >>', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Teste especular de borda 1', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Teste Especular de Borda 2', INT(4)])
    CallFunction("menu_additem", [INT(0), 'teste de material', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Mudança de Grupo >>', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Upgrade Permanente de Status >>', INT(7)])
    CallFunction("menu_additem", [INT(0), 'config nível do núcleo oco >>', INT(8)])
    CallFunction("menu_additem", [INT(0), 'config de movimento >>', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Confirmação de equip e quartzo >>', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Teste de Aquisição de Craft >>', INT(11)])
    CallFunction("menu_additem", [INT(0), 'desbloqueio do Caderno >>', INT(12)])
    CallFunction("menu_additem", [INT(0), 'chr_create_clone >>', INT(13)])
    CallFunction("menu_additem", [INT(0), 'teste de voz >>', INT(14)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_20", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_21", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_22", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_23", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_24", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_25", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_26", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_27", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_28", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_29", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_30", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_31", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_32", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_33", equal(LoadResult(0), INT(13)))
    JumpWhenTrue("Loc_34", equal(LoadResult(0), INT(14)))
    JUMP('Loc_20')

    Label("Loc_21")

    CallFunction("FC_TestString", [])
    JUMP('Loc_20')

    Label("Loc_22")

    CallFunction("FC_TestEffect", [])
    JUMP('Loc_20')

    Label("Loc_23")

    CallFunction("chr_set_color", [INT(65533), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_specular", [INT(65533), INT(1), INT(1), INT(1), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_rim_power", [INT(65533), INT(0), FLOAT(0.0), INT(3), INT(0), INT(0)])
    JUMP('Loc_20')

    Label("Loc_24")

    CallFunction("chr_set_specular", [INT(65533), INT(3), INT(3), INT(3), FLOAT(0.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_rim_power", [INT(65533), INT(5), FLOAT(0.0), INT(3), INT(0), INT(0)])
    JUMP('Loc_20')

    Label("Loc_25")

    CallFunction("TestMaterial", [])
    JUMP('Loc_20')

    Label("Loc_26")

    CallFunction("ChangeParty", [])
    JUMP('Loc_20')

    Label("Loc_27")

    CallFunction("StatusUp", [])
    JUMP('Loc_20')

    Label("Loc_28")

    CallFunction("SetHollowCoreLevel", [])
    JUMP('Loc_20')

    Label("Loc_29")

    CallFunction("SetOrbment", [])
    JUMP('Loc_20')

    Label("Loc_30")

    CallFunction("CheckEquip", [])
    JUMP('Loc_20')

    Label("Loc_31")

    CallFunction("TestAddCraft", [])
    JUMP('Loc_20')

    Label("Loc_32")

    CallFunction("TestOpenNote", [])
    JUMP('Loc_20')

    Label("Loc_33")

    CallFunction("TestChrClone", [])
    JUMP('Loc_20')

    Label("Loc_34")

    CallFunction("TestVoice", [])
    JUMP('Loc_20')

    Label("Loc_20")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xd36c
    set_current_function("TestMaterial")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Freeze', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Stealth', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'stealth release', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Freeze', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Stealth', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'stealth release', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions TestMaterial

    CallFunction("menu_create", [INT(1), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(1), 'Resetar', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Congelar', INT(1)])
    CallFunction("menu_additem", [INT(1), 'Furtividade', INT(2)])
    CallFunction("menu_additem", [INT(1), 'liberar furtividade', INT(3)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_35", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_36", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_37", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_38", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_39", equal(LoadResult(0), INT(3)))
    JUMP('Loc_35')

    Label("Loc_36")

    CallFunction("chr_replace_material", [INT(65533), INT(0)])
    JUMP('Loc_35')

    Label("Loc_37")

    CallFunction("chr_replace_material", [INT(65533), INT(1)])
    JUMP('Loc_35')

    Label("Loc_38")

    CallFunction("chr_set_stealth", [INT(65533), FLOAT(0.5999999046325684), FLOAT(1.0), INT(2)])
    CallFunction("chr_set_stealth", [INT(2), FLOAT(0.5999999046325684), FLOAT(1.0), INT(2)])
    JUMP('Loc_35')

    Label("Loc_39")

    CallFunction("chr_set_stealth", [INT(65533), FLOAT(0.0), FLOAT(1.0), INT(2)])
    JUMP('Loc_35')

    Label("Loc_35")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xd5a6
    set_current_function("ChangeParty")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Party switching test just before the event battle', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Return to normal party', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reset maximum party size', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Maximum number of party members is 5 (characters after the maximum number will be reserved)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reserve members as appropriate.', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Party switching test just before the event battle', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Return to normal party', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reset maximum party size', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Maximum number of party members is 5 (characters after the maximum number will be reserved)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reserve members as appropriate.', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 154,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 156,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 151,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions ChangeParty

    CallFunction("menu_create", [INT(1), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(1), 'Teste de troca de grupo logo antes da batalha de evento', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Retornar ao grupo normal', INT(1)])
    CallFunction("menu_additem", [INT(1), 'Resetar tamanho máximo do grupo', INT(2)])
    CallFunction("menu_additem", [INT(1), 'Número máximo de membros do grupo é 5 (personagens após o número máximo ficarão na reserva)', INT(3)])
    CallFunction("menu_additem", [INT(1), 'Membros da reserva conforme apropriado.', INT(4)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_40", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_41", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_42", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_43", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_44", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_45", equal(LoadResult(0), INT(4)))
    JUMP('Loc_40')

    Label("Loc_41")

    CallFunction("party_clear", [INT(3)])
    CallFunction("party_join", [INT(15), INT(3), INT(0)])
    CallFunction("party_set_leader", [INT(15), INT(-1)])
    CallFunction("party_change", [INT(3)])
    CallFunction("party_apply_charas", [INT(0)])
    JUMP('Loc_40')

    Label("Loc_42")

    CallFunction("party_change", [INT(0)])
    CallFunction("party_apply_charas", [INT(0)])
    JUMP('Loc_40')

    Label("Loc_43")

    CallFunction("party_reset_max_count", [INT(0)])
    JUMP('Loc_40')

    Label("Loc_44")

    CallFunction("party_set_max_count", [INT(5), INT(0)])
    JUMP('Loc_40')

    Label("Loc_45")

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(0), INT(-1), INT(0)])
    CallFunction("party_join", [INT(1), INT(-1), INT(0)])
    CallFunction("party_join", [INT(2), INT(-1), INT(0)])
    CallFunction("party_join", [INT(3), INT(-1), INT(64)])
    CallFunction("party_set_leader", [INT(0), INT(-1)])
    CallFunction("party_change", [INT(0)])
    CallFunction("party_apply_charas", [INT(0)])
    JUMP('Loc_40')

    Label("Loc_40")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xd91c
    set_current_function("StatusUp")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's MAXHP UP", UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's STR UP", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's DEF UP", UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's ATS UP", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's ADF UP", UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's SPD UP", UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(20), UNDEF(0x0), INT(100000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(21), UNDEF(0x0), INT(20000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(22), UNDEF(0x0), INT(30000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(24), UNDEF(0x0), INT(50000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(27), UNDEF(0x0), INT(60000), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's MAXHP UP", UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's STR UP", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's DEF UP", UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's ATS UP", UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's ADF UP", UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Feri's SPD UP", UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(20), UNDEF(0x0), INT(100000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(21), UNDEF(0x0), INT(20000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(22), UNDEF(0x0), INT(30000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(23), UNDEF(0x0), INT(40000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(24), UNDEF(0x0), INT(50000), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(27), UNDEF(0x0), INT(60000), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions StatusUp

    CallFunction("menu_create", [INT(0), INT(0), INT(16), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Aumento de HP MÁX da Feri', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Aumento de FOR da Feri', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Aumento de DEF da Feri', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Aumento de ATS da Feri', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Aumento de ADF da Feri', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Aumento de VEL da Feri', INT(6)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_46", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_47", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_48", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_49", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_50", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_51", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_52", equal(LoadResult(0), INT(6)))
    JUMP('Loc_46')

    Label("Loc_47")

    CallFunction("chr_status_set", [INT(2), INT(20), INT(100000)])
    JUMP('Loc_46')

    Label("Loc_48")

    CallFunction("chr_status_set", [INT(2), INT(21), INT(20000)])
    JUMP('Loc_46')

    Label("Loc_49")

    CallFunction("chr_status_set", [INT(2), INT(22), INT(30000)])
    JUMP('Loc_46')

    Label("Loc_50")

    CallFunction("chr_status_set", [INT(2), INT(23), INT(40000)])
    JUMP('Loc_46')

    Label("Loc_51")

    CallFunction("chr_status_set", [INT(2), INT(24), INT(50000)])
    JUMP('Loc_46')

    Label("Loc_52")

    CallFunction("chr_status_set", [INT(2), INT(27), INT(60000)])
    JUMP('Loc_46')

    Label("Loc_46")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xdbe8
    set_current_function("SetHollowCoreLevel")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van equipped with Arts Driver "Strom".', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Core: Mare's Level 3", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Core: Aim's Level 3", UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3411), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(3300), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(3304), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van equipped with Arts Driver "Strom".', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Core: Mare's Level 3", UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Core: Aim's Level 3", UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3411), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(3300), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 131,
	nb_sth1 = 0x0,
	array2 = [INT(3304), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SetHollowCoreLevel

    CallFunction("menu_create", [INT(0), INT(0), INT(16), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Van equipado com Arts Driver "Strom".', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Núcleo: Nível 3 da Mare', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Núcleo: Nível 3 do Aim', INT(5)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_53", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_54", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_55", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_56", equal(LoadResult(0), INT(3)))
    JUMP('Loc_53')

    Label("Loc_54")

    CallFunction("chr_status_set_artsdriver", [INT(0), INT(3411), INT(1)])
    JUMP('Loc_53')

    Label("Loc_55")

    CallFunction("item_set_hollow_core_level", [INT(3300), INT(3), INT(0)])
    JUMP('Loc_53')

    Label("Loc_56")

    CallFunction("item_set_hollow_core_level", [INT(3304), INT(5), INT(0)])
    JUMP('Loc_53')

    Label("Loc_53")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xddb5
    set_current_function("SetOrbment")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Close All Orbment Slots', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Open All Orbment Slots to LV1', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Open All Orbment Slots to LV2', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Close All Orbment Slots', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Open All Orbment Slots to LV1', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Open All Orbment Slots to LV2', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(2), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions SetOrbment

    CallFunction("menu_create", [INT(0), INT(0), INT(16), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Fechar Todos os Slots do Orbment', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Abrir Todos os Slots do Orbment para NV1', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Abrir Todos os Slots do Orbment para NV2', INT(3)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_57", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_58", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_59", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_60", equal(LoadResult(0), INT(3)))
    JUMP('Loc_57')

    Label("Loc_58")

    CallFunction("chr_status_set_quartz_slot_level", [INT(0), INT(16), INT(0), INT(1)])
    JUMP('Loc_57')

    Label("Loc_59")

    CallFunction("chr_status_set_quartz_slot_level", [INT(0), INT(16), INT(1), INT(1)])
    JUMP('Loc_57')

    Label("Loc_60")

    CallFunction("chr_status_set_quartz_slot_level", [INT(0), INT(16), INT(2), INT(1)])
    JUMP('Loc_57')

    Label("Loc_57")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xdf94
    set_current_function("CheckEquip")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Equipped or not (PLAYER, initial weapon)', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with quartz (PLAYER, defense 2)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with a hollow core (PLAYER, Hollow Core: Pokel)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with Arts Driver (PLAYER, Water)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether or not the user has the Arts (PLAYER, SKILL_ARTS_EARTH_00)', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3701), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3401), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Possession.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not in possession', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Equipped or not (PLAYER, initial weapon)', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with quartz (PLAYER, defense 2)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with a hollow core (PLAYER, Hollow Core: Pokel)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether equipped with Arts Driver (PLAYER, Water)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Whether or not the user has the Arts (PLAYER, SKILL_ARTS_EARTH_00)', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3701), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3307), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(3401), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Equipped with.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not equipped', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Possession.', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Not in possession', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CheckEquip

    CallFunction("menu_create", [INT(1), INT(0), INT(0), INT(24)])
    CallFunction("menu_additem", [INT(1), 'Equipado ou não (JOGADOR, arma inicial)', INT(0)])
    CallFunction("menu_additem", [INT(1), 'Se está equipado com quartzo (JOGADOR, defesa 2)', INT(1)])
    CallFunction("menu_additem", [INT(1), 'Se está equipado com um núcleo oco (JOGADOR, Hollow Core: Pokel)', INT(2)])
    CallFunction("menu_additem", [INT(1), 'Se está equipado com Arts Driver (JOGADOR, Água)', INT(3)])
    CallFunction("menu_additem", [INT(1), 'Whether or not the user has the Arts (PLAYER, SKILL_ARTS_EARTH_00)', INT(4)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_61", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_62", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_63", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_64", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_65", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_66", equal(LoadResult(0), INT(4)))
    JUMP('Loc_61')

    Label("Loc_62")

    CallFunction("chr_status_check_equip", [INT(65533), INT(400)])
    JumpWhenFalse("Loc_67", LoadResult(0))
    Command("Cmd_text_00", [INT(65533), 'Equipado com.'])
    JUMP('Loc_68')

    Label("Loc_67")

    Command("Cmd_text_00", [INT(65533), 'Não equipado'])

    Label("Loc_68")

    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    JUMP('Loc_61')

    Label("Loc_63")

    CallFunction("chr_status_check_quartz", [INT(65533), INT(3701)])
    JumpWhenFalse("Loc_69", LoadResult(0))
    Command("Cmd_text_00", [INT(65533), 'Equipado com.'])
    JUMP('Loc_70')

    Label("Loc_69")

    Command("Cmd_text_00", [INT(65533), 'Não equipado'])

    Label("Loc_70")

    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    JUMP('Loc_61')

    Label("Loc_64")

    CallFunction("chr_status_check_hollowcore", [INT(65533), INT(3307)])
    JumpWhenFalse("Loc_71", LoadResult(0))
    Command("Cmd_text_00", [INT(65533), 'Equipado com.'])
    JUMP('Loc_72')

    Label("Loc_71")

    Command("Cmd_text_00", [INT(65533), 'Não equipado'])

    Label("Loc_72")

    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    JUMP('Loc_61')

    Label("Loc_65")

    CallFunction("chr_status_check_artsdriver", [INT(65533), INT(3401)])
    JumpWhenFalse("Loc_73", LoadResult(0))
    Command("Cmd_text_00", [INT(65533), 'Equipado com.'])
    JUMP('Loc_74')

    Label("Loc_73")

    Command("Cmd_text_00", [INT(65533), 'Não equipado'])

    Label("Loc_74")

    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    JUMP('Loc_61')

    Label("Loc_66")

    CallFunction("chr_status_check_arts", [INT(65533), INT(100)])
    JumpWhenFalse("Loc_75", LoadResult(0))
    Command("Cmd_text_00", [INT(65533), 'Posse.'])
    JUMP('Loc_76')

    Label("Loc_75")

    Command("Cmd_text_00", [INT(65533), 'Não em posse'])

    Label("Loc_76")

    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    JUMP('Loc_61')

    Label("Loc_61")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xe3dc
    set_current_function("TK_Front2")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(16), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'event jumping >>', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Linear translation test', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Straight line movement test (stuck in character)', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Linear movement test (stuck on object)', UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'move_to_chr test', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'move_to_chr_pos test', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Curve movement test', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'jump test', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Rolling Test', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'rotation test', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'gradient test', UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Camera Test', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Neck Test', UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'basket character test', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'basket', UNDEF(0x0), INT(101), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x2,
	array2 = ['EV_TestMove', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x2,
	array2 = ['EV_TestMove2', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x2,
	array2 = ['EV_TestMove3', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x2,
	array2 = ['EV_TestMoveToChr', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 25,
	nb_sth1 = 0x2,
	array2 = ['EV_TestMoveToChrPos', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
	nb_sth1 = 0x2,
	array2 = ['EV_TestCurveMove', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 19,
	nb_sth1 = 0x2,
	array2 = ['EV_TestJumpMove', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x2,
	array2 = ['EV_TestRollingMove', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x2,
	array2 = ['EV_TestTurnTo', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 28,
	nb_sth1 = 0x2,
	array2 = ['EV_TestSlopeMove', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_TestCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_TestLook', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0), 'EV_MgBasketball', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(241), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Front2

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    CallFunction("menu_create", [INT(0), INT(0), INT(16), INT(24)])
    CallFunction("menu_additem", [INT(0), 'pulo de evento >>', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Teste de translação linear', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento em linha reta (preso no personagem)', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento linear (preso no objeto)', INT(6)])
    CallFunction("menu_additem", [INT(0), 'move_to_chr test', INT(7)])
    CallFunction("menu_additem", [INT(0), 'move_to_chr_pos test', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Teste de movimento em curva', INT(9)])
    CallFunction("menu_additem", [INT(0), 'teste de pulo', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Teste de Rolamento', INT(11)])
    CallFunction("menu_additem", [INT(0), 'teste de rotação', INT(12)])
    CallFunction("menu_additem", [INT(0), 'teste de gradiente', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Teste de Câmera', INT(20)])
    CallFunction("menu_additem", [INT(0), 'Teste de Pescoço', INT(30)])
    CallFunction("menu_additem", [INT(0), 'teste de personagem de basquete', INT(100)])
    CallFunction("menu_additem", [INT(0), 'basquete', INT(101)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_77", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_78", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_79", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_80", equal(LoadResult(0), INT(5)))
    JumpWhenTrue("Loc_81", equal(LoadResult(0), INT(6)))
    JumpWhenTrue("Loc_82", equal(LoadResult(0), INT(7)))
    JumpWhenTrue("Loc_83", equal(LoadResult(0), INT(8)))
    JumpWhenTrue("Loc_84", equal(LoadResult(0), INT(9)))
    JumpWhenTrue("Loc_85", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_86", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_87", equal(LoadResult(0), INT(12)))
    JumpWhenTrue("Loc_88", equal(LoadResult(0), INT(15)))
    JumpWhenTrue("Loc_89", equal(LoadResult(0), INT(20)))
    JumpWhenTrue("Loc_90", equal(LoadResult(0), INT(30)))
    JumpWhenTrue("Loc_91", equal(LoadResult(0), INT(100)))
    JumpWhenTrue("Loc_92", equal(LoadResult(0), INT(101)))
    JUMP('Loc_77')

    Label("Loc_78")

    CallFunction("EventJump", [])
    JUMP('Loc_77')

    Label("Loc_79")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestMove", [])
    JUMP('Loc_77')

    Label("Loc_80")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestMove2", [])
    JUMP('Loc_77')

    Label("Loc_81")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestMove3", [])
    JUMP('Loc_77')

    Label("Loc_82")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestMoveToChr", [])
    JUMP('Loc_77')

    Label("Loc_83")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestMoveToChrPos", [])
    JUMP('Loc_77')

    Label("Loc_84")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestCurveMove", [])
    JUMP('Loc_77')

    Label("Loc_85")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestJumpMove", [])
    JUMP('Loc_77')

    Label("Loc_86")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestRollingMove", [])
    JUMP('Loc_77')

    Label("Loc_87")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestTurnTo", [])
    JUMP('Loc_77')

    Label("Loc_88")

    CallFunction("TALK_END", [])
    CallFunctionFromAnotherScript2("", "EV_TestSlopeMove", [])
    JUMP('Loc_77')

    Label("Loc_89")

    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_TestCamera'])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    JUMP('Loc_77')

    Label("Loc_90")

    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_TestLook'])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    JUMP('Loc_77')

    Label("Loc_91")

    CallFunction("EV_MgBasketballCharaTest", [])
    JUMP('Loc_77')

    Label("Loc_92")

    Command("Cmd_system_03", [INT(65535), INT(241), 'EV_MgBasketball'])
    CallFunction("wait_terminate", [INT(65535), INT(241)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    Label("Loc_77")

    CallFunction("TALK_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0xe99c
    set_current_function("EventJump")
    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x2,
	array2 = ['debug.FC_EventJump', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x2,
	array2 = ['debug.FC_EventJump', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EventJump

    CallFunction("debug_event_jump_menu", [])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(0))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    CallFunction("debug_close_wait_event_jump_menu", [LoadInt(-28), LoadInt(-16), LoadInt(-16)])
    JumpWhenFalse("Loc_93", LoadResult(0))
    CallFunction("TALK_END", [])
    JUMP('Loc_94')

    Label("Loc_93")

    CallFunctionFromAnotherScript2("debug", "FC_EventJump", [LoadVar("VAR_0"), LoadVar("VAR_2"), LoadVar("VAR_1")])

    Label("Loc_94")

    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    POP(12)
    Return()
#-------------------------
#original file addr: 0xea49
    set_current_function("EV_BossBattle")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'mon1000', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64989), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'mon1000', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64989), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

#Instructions EV_BossBattle

    CallFunction("btl_monster_create", [INT(64989), 'mon1000', 'BT_AREA_03_01'])
    Command("SetAnimation", [INT(64989), INT(2), 'AniWait'])
    CallFunction("chr_set_pos", [INT(64989), FLOAT(-40.0), FLOAT(0.0), FLOAT(30.0), INT(180)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-40.0), FLOAT(0.0), FLOAT(20.0), INT(0)])
    CallFunction("btl_start", ['BT_AREA_03_01', '', INT(16)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xeb06
    set_current_function("EV_BigBossBattle")
    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'mon9999_2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64989), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.38800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'mon9999_2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64989), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.38800048828125), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), INT(65536), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

#Instructions EV_BigBossBattle

    CallFunction("btl_monster_create", [INT(64989), 'mon9999_2', 'BT_AREA_03_01'])
    Command("SetAnimation", [INT(64989), INT(2), 'AniWait'])
    CallFunction("chr_set_pos", [INT(64989), FLOAT(-40.0), FLOAT(0.0), FLOAT(40.38800048828125), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-40.0), FLOAT(0.0), FLOAT(20.0), INT(0)])
    CallFunction("chr_set_flag", [INT(64989), INT(65536)])
    CallFunction("btl_start", ['BT_AREA_03_01', '', INT(16)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xebde
    set_current_function("EV_GrendelBattle")
    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'chr0010', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'chr0114', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(33.19200134277344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 152,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 153,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 155,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 150,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'chr0010', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), 'chr0114', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(64989), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(33.19200134277344), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

#Instructions EV_GrendelBattle

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(15), INT(-1), INT(0)])
    CallFunction("party_join", [INT(2), INT(-1), INT(0)])
    CallFunction("party_set_leader", [INT(2), INT(-1)])
    CallFunction("party_apply_charas", [INT(0)])
    JumpWhenFalse("Loc_95", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("btl_monster_create", [INT(64989), 'chr0010', 'BT_AREA_03_01'])
    JUMP('Loc_96')

    Label("Loc_95")

    CallFunction("btl_monster_create", [INT(64989), 'chr0114', 'BT_AREA_03_01'])

    Label("Loc_96")

    CallFunction("chr_set_pos", [INT(64989), FLOAT(-40.0), FLOAT(0.0), FLOAT(33.19200134277344), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-40.0), FLOAT(0.0), FLOAT(20.0), INT(0)])
    CallFunction("TALK_END", [])
    CallFunction("btl_start", ['BT_AREA_03_01', '', INT(16)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xed52
    set_current_function("EV_NoGameOverBattle")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_01_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_01_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

#Instructions EV_NoGameOverBattle

    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(0.0), FLOAT(40.0), INT(0)])
    CallFunction("TALK_END", [])
    CallFunction("btl_start", ['BT_AREA_01_01', '', or1(INT(16), INT(1024))])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xedbf
    set_current_function("EV_WorkBattle")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0113:walter', UNDEF(0x0), INT(113), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0114: Alexandre.', UNDEF(0x0), INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0304:Kurogane', UNDEF(0x0), INT(304), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5118:Lucrezia', UNDEF(0x0), INT(5118), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0121: gardenmaster (hood)', UNDEF(0x0), INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0122:ix & chr5120:yorda', UNDEF(0x0), INT(5120), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0302: Sherid & chr05300: Naje', UNDEF(0x0), INT(302), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'MON9996: Sneak Gunner.', UNDEF(0x0), INT(9996), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'mon0023:Medium size monster', UNDEF(0x0), INT(10023), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0010: Grendel Zorga', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'MON1118: Grendel Zorga SIN', UNDEF(0x0), INT(11118), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0002', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0010', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0113', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0114', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0115', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0116', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0117_b1', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0121', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0121_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0304_e2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5115', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5116', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5118_e2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(158), UNDEF(0x0), 'chr0122_0', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), 'chr5120_0', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5301', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), 'chr0302', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), 'chr5300', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon9996', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon0023', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon1118', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon2003', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon2014', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0), FLOAT(-41.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0113:walter', UNDEF(0x0), INT(113), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0114: Alexandre.', UNDEF(0x0), INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0304:Kurogane', UNDEF(0x0), INT(304), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5118:Lucrezia', UNDEF(0x0), INT(5118), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0121: gardenmaster (hood)', UNDEF(0x0), INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0122:ix & chr5120:yorda', UNDEF(0x0), INT(5120), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0302: Sherid & chr05300: Naje', UNDEF(0x0), INT(302), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'MON9996: Sneak Gunner.', UNDEF(0x0), INT(9996), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'mon0023:Medium size monster', UNDEF(0x0), INT(10023), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr0010: Grendel Zorga', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'MON1118: Grendel Zorga SIN', UNDEF(0x0), INT(11118), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0002', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0010', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0113', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0114', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0115', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0116', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0117_b1', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0121', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0121_c00', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr0304_e2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5115', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5116', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5118_e2', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(158), UNDEF(0x0), 'chr0122_0', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), 'chr5120_0', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'chr5301', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(108), UNDEF(0x0), 'chr0302', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), 'chr5300', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon9996', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon0023', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon1118', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon2003', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), 'mon2014', UNDEF(0x0), 'BT_AREA_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40106), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40106), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40107), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40107), UNDEF(0x0), FLOAT(-41.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-40.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_03_01', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_WorkBattle

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_create", [INT(1), INT(0), INT(20), INT(24)])
    CallFunction("menu_additem", [INT(1), 'chr0113:walter', INT(113)])
    CallFunction("menu_additem", [INT(1), 'chr0114: Alexandre.', INT(114)])
    CallFunction("menu_additem", [INT(1), 'chr0304:Kurogane', INT(304)])
    CallFunction("menu_additem", [INT(1), 'chr5118:Lucrezia', INT(5118)])
    CallFunction("menu_additem", [INT(1), 'chr0121: mestre do jardim (capuz)', INT(121)])
    CallFunction("menu_additem", [INT(1), 'chr0122:ix & chr5120:yorda', INT(5120)])
    CallFunction("menu_additem", [INT(1), 'chr0302: Sherid & chr05300: Naje', INT(302)])
    CallFunction("menu_additem", [INT(1), 'MON9996: Atirador Furtivo.', INT(9996)])
    CallFunction("menu_additem", [INT(1), 'mon0023:Monstro de tamanho médio', INT(10023)])
    CallFunction("menu_additem", [INT(1), 'chr0010: Grendel Zorga', INT(10)])
    CallFunction("menu_additem", [INT(1), 'MON1118: Grendel Zorga SIN', INT(11118)])
    CallFunction("menu_open", [INT(1), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(1)])
    CallFunction("btl_monster_release", [INT(40106)])
    CallFunction("btl_monster_release", [INT(40107)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_97", isfalse(LoadResult(0)))
    AssignVar("VAR_2", LoadVar("VAR_1"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_98", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_99", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_100", equal(LoadResult(0), INT(113)))
    JumpWhenTrue("Loc_101", equal(LoadResult(0), INT(114)))
    JumpWhenTrue("Loc_102", equal(LoadResult(0), INT(115)))
    JumpWhenTrue("Loc_103", equal(LoadResult(0), INT(116)))
    JumpWhenTrue("Loc_104", equal(LoadResult(0), INT(117)))
    JumpWhenTrue("Loc_105", equal(LoadResult(0), INT(121)))
    JumpWhenTrue("Loc_106", equal(LoadResult(0), INT(304)))
    JumpWhenTrue("Loc_107", equal(LoadResult(0), INT(5115)))
    JumpWhenTrue("Loc_108", equal(LoadResult(0), INT(5116)))
    JumpWhenTrue("Loc_109", equal(LoadResult(0), INT(5118)))
    JumpWhenTrue("Loc_110", equal(LoadResult(0), INT(5120)))
    JumpWhenTrue("Loc_111", equal(LoadResult(0), INT(5301)))
    JumpWhenTrue("Loc_112", equal(LoadResult(0), INT(302)))
    JumpWhenTrue("Loc_113", equal(LoadResult(0), INT(9996)))
    JumpWhenTrue("Loc_114", equal(LoadResult(0), INT(10023)))
    JumpWhenTrue("Loc_115", equal(LoadResult(0), INT(11118)))
    JumpWhenTrue("Loc_116", equal(LoadResult(0), INT(12003)))
    JumpWhenTrue("Loc_117", equal(LoadResult(0), INT(12014)))
    JUMP('Loc_118')

    Label("Loc_98")

    CallFunction("btl_monster_create", [INT(40106), 'chr0002', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_99")

    CallFunction("btl_monster_create", [INT(40106), 'chr0010', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_100")

    CallFunction("btl_monster_create", [INT(40106), 'chr0113', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_101")

    CallFunction("btl_monster_create", [INT(40106), 'chr0114', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_102")

    CallFunction("btl_monster_create", [INT(40106), 'chr0115', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_103")

    CallFunction("btl_monster_create", [INT(40106), 'chr0116', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_104")

    CallFunction("btl_monster_create", [INT(40106), 'chr0117_b1', 'BT_AREA_03_01'])
    CallFunction("btl_monster_set_level", [INT(40106), INT(20)])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_105")

    CallFunction("btl_monster_create", [INT(40106), 'chr0121', 'BT_AREA_03_01'])
    CallFunction("chr_change_skin", [INT(40106), 'chr0121_c00', INT(0)])
    CallFunction("btl_monster_set_level", [INT(40106), INT(20)])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_106")

    CallFunction("btl_monster_create", [INT(40106), 'chr0304_e2', 'BT_AREA_03_01'])
    CallFunction("btl_monster_set_level", [INT(40106), INT(20)])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_107")

    CallFunction("btl_monster_create", [INT(40106), 'chr5115', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_108")

    CallFunction("btl_monster_create", [INT(40106), 'chr5116', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_109")

    CallFunction("btl_monster_create", [INT(40106), 'chr5118_e2', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_110")

    CallFunction("btl_monster_create", [INT(158), 'chr0122_0', 'BT_AREA_03_01'])
    CallFunction("btl_monster_create", [INT(159), 'chr5120_0', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_111")

    CallFunction("btl_monster_create", [INT(40106), 'chr5301', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_112")

    CallFunction("btl_monster_create", [INT(108), 'chr0302', 'BT_AREA_03_01'])
    CallFunction("btl_monster_create", [INT(112), 'chr5300', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_113")

    CallFunction("btl_monster_create", [INT(40106), 'mon9996', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_114")

    CallFunction("btl_monster_create", [INT(40106), 'mon0023', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_115")

    CallFunction("btl_monster_create", [INT(40106), 'mon1118', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_116")

    CallFunction("btl_monster_create", [INT(40106), 'mon2003', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_117")

    CallFunction("btl_monster_create", [INT(40106), 'mon2014', 'BT_AREA_03_01'])
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_2")
    JUMP('Loc_118')

    Label("Loc_118")

    JumpWhenFalse("Loc_119", LoadVar("VAR_0"))
    CallFunction("TALK_END", [])
    CallFunction("chr_is_exist", [INT(40106)])
    JumpWhenFalse("Loc_120", LoadResult(0))
    Command("SetAnimation", [INT(40106), INT(2), 'AniWait'])
    CallFunction("chr_set_pos", [INT(40106), FLOAT(-40.0), FLOAT(0.0), FLOAT(30.0), INT(180)])

    Label("Loc_120")

    CallFunction("chr_is_exist", [INT(40107)])
    JumpWhenFalse("Loc_121", LoadResult(0))
    Command("SetAnimation", [INT(40107), INT(2), 'AniWait'])
    CallFunction("chr_set_pos", [INT(40107), FLOAT(-41.0), FLOAT(0.0), FLOAT(30.0), INT(180)])

    Label("Loc_121")

    CallFunction("chr_set_pos", [INT(65533), FLOAT(-40.0), FLOAT(0.0), FLOAT(20.0), INT(0)])
    CallFunction("btl_start", ['BT_AREA_03_01', '', or1(INT(16), INT(512))])

    Label("Loc_119")

    JUMP('Loc_122')

    Label("Loc_97")

    CallFunction("TALK_END", [])

    Label("Loc_122")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0xf708
    set_current_function("EV_autosave_point")
    add_struct(
	id = 132,
	nb_sth1 = 0x0,
	array2 = ['EV_autosave_point', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_autosave_point

    CallFunction("map_event_box_set_enable", ['EV_autosave_point', INT(0)])
    AssignVar("VAR_0", 'EV_autosave_point')
    POP2(1)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf734
    set_current_function("on_dead")
    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(240), UNDEF(0x0), 'EV_TestOnDeadEvent', UNDEF(0x0)],
    )

#Instructions on_dead

    CallFunction("flag", [INT(150)])
    JumpWhenFalse("Loc_123", LoadResult(0))
    CallFunction("btl_is_battle", [INT(1)])
    JumpWhenFalse("Loc_124", LoadResult(0))
    AssignVar("VAR_0", 'ターンバトル中')
    POP2(1)

    Label("Loc_124")

    CallFunction("btl_is_battle", [INT(2)])
    JumpWhenFalse("Loc_125", LoadResult(0))
    AssignVar("VAR_0", 'フィールドバトル中')
    POP2(1)

    Label("Loc_125")

    CallFunction("chr_info", [INT(65534), INT(0)])
    JumpWhenFalse("Loc_126", equal(LoadResult(0), INT(49980)))
    AssignVar("VAR_0", '指定キャラが死んだ')
    POP2(1)
    CallFunction("set_flag", [INT(13)])
    CallFunction("set_flag", [INT(14)])
    Command("Cmd_system_03", [INT(65535), INT(240), 'EV_TestOnDeadEvent'])
    JUMP('Loc_123')

    Label("Loc_126")

    AssignVar("VAR_0", 'なんか死んだ')
    POP2(1)

    Label("Loc_123")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf821
    set_current_function("EV_TestOnDeadEvent")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(65533), UNDEF(0x0), 'Enemy is dead and an event occurs.', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(65535), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

#Instructions EV_TestOnDeadEvent

    CallFunction("EVENT_BEGIN", [INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat_chr", [INT(65533), '', INT(0), FLOAT(1.5), INT(0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(1.0), INT(90), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.0), FLOAT(0.0), INT(3), INT(-1)])
    Command("Cmd_text_00", [INT(65533), 'Inimigo morto e um evento ocorre.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_reset_pos", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    CallFunction("EVENT_END", [])
    CallFunction("btl_monster_reset", [INT(1), INT(65535), ''])
    CallFunction("reset_flag", [INT(14)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xf98f
    set_current_function("EV_TestMove")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

#Instructions EV_TestMove

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(5.0), FLOAT(180.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_move_to", [INT(40103), FLOAT(6.0), FLOAT(0.0), FLOAT(8.0), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfac4
    set_current_function("EV_TestMove2")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

#Instructions EV_TestMove2

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_move_to", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(8.0), FLOAT(1.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfbf9
    set_current_function("EV_TestMove3")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(11.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

#Instructions EV_TestMove3

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(-8.0), FLOAT(0.0), FLOAT(8.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_move_to", [INT(40103), FLOAT(-8.0), FLOAT(0.0), FLOAT(11.0), INT(8), INT(1), INT(16)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfcda
    set_current_function("EV_TestMoveToChr")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(40104), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40103), UNDEF(0x0), '<#E_0#B_0#M_4>', UNDEF(0x0), '<K>the end', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_TestMoveToChr

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_move_to_chr", [INT(40103), INT(40104), FLOAT(1.0), FLOAT(0.5), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    Command("Cmd_text_00", [INT(40103), '<#E_0#B_0#M_4>', '<K>o fim'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    CallFunction("mes_popup_reset_pos", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfe54
    set_current_function("EV_TestMoveToChrPos")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(40104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40103), UNDEF(0x0), '<#E_0#B_0#M_4>', UNDEF(0x0), '<K>the end', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_TestMoveToChrPos

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("chr_turn_to", [INT(40104), INT(45), INT(0), INT(0), INT(3)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("chr_set_flag", [INT(40103), INT(4)])
    CallFunction("chr_move_to_chr_pos", [INT(40103), INT(40104), INT(0), INT(0), INT(1), FLOAT(4.0), INT(1), INT(0)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(1.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    Command("Cmd_text_00", [INT(40103), '<#E_0#B_0#M_4>', '<K>o fim'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    CallFunction("mes_popup_reset_pos", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10022
    set_current_function("EV_TestCurveMove")
    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(1), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

#Instructions EV_TestCurveMove

    CallFunction("chr_create", [INT(40103), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(7.0), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(5.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_curve_reset", [INT(40103)])
    CallFunction("chr_curve_add", [INT(40103), FLOAT(6.0), FLOAT(0.0), FLOAT(6.0)])
    CallFunction("chr_curve_add", [INT(40103), FLOAT(8.0), FLOAT(0.0), FLOAT(8.0)])
    CallFunction("chr_curve_to", [INT(40103), FLOAT(0.7999999523162842), INT(1), INT(8)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(3.0)])
    CallFunction("chr_wait_move", [INT(40103)])
    CallFunction("chr_curve_to", [INT(40103), negative(FLOAT(0.7999999523162842)), INT(1), INT(8)])
    CallFunction("chr_wait_move", [INT(40103)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101e5
    set_current_function("EV_TestJumpMove")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(6.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(40104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(512), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(40104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_TestJumpMove

    CallFunction("chr_release", [INT(40103)])
    CallFunction("chr_release", [INT(40104)])
    CallFunction("chr_create", [INT(40103), 'chr5112', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5001', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(6.799999237060547), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_jump_to_chr", [INT(40103), INT(40104), FLOAT(0.5), FLOAT(2.5), FLOAT(10.0), INT(0), INT(512)])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("chr_get_jump_max_height_time_remain", [INT(40103)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("wait", [LoadVar("VAR_0")])
    CallFunction("chr_jump_to_chr", [INT(40103), INT(40104), FLOAT(0.5), FLOAT(0.0), FLOAT(0.5), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_stop_move", [INT(40103), INT(0)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x103af
    set_current_function("EV_TestRollingMove")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(6.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(7.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'btl_rolling', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

#Instructions EV_TestRollingMove

    CallFunction("chr_release", [INT(40103)])
    CallFunction("chr_release", [INT(40104)])
    CallFunction("chr_create", [INT(40103), 'chr5112', '', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5001', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(6.799999237060547), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(7.0), FLOAT(0.0), FLOAT(3.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_play_animeclip", [INT(40103), 'btl_rolling', FLOAT(0.0), INT(2), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", FLOAT(14.0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_move_forward", [INT(40103), INT(6), LoadVar("VAR_0"), INT(0), INT(8)])
    CallFunction("chr_set_move_easing", [INT(40103), FLOAT(0.0), FLOAT(0.8499999046325684)])
    CallFunction("chr_wait_move", [INT(40103)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x10541
    set_current_function("EV_TestTurnTo")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'chr5112', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(6.799999237060547), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(170.0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(40103), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniWait', UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40103), UNDEF(0x0), '<#E_0#B_0#M_4>', UNDEF(0x0), '<K>the end', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_TestTurnTo

    CallFunction("chr_release", [INT(40103)])
    CallFunction("chr_create", [INT(40103), 'chr5112', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(6.799999237060547), FLOAT(0.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_turn_to", [INT(40103), INT(90), FLOAT(170.0), INT(16), INT(3)])
    CallFunction("chr_wait_turn_ratio", [INT(40103), FLOAT(0.5)])
    Command("SetAnimation", [INT(40103), INT(3), 'AniWait'])
    CallFunction("wait", [FLOAT(1.0)])
    Command("Cmd_text_00", [INT(40103), '<#E_0#B_0#M_4>', '<K>o fim'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    CallFunction("mes_popup_reset_pos", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10688
    set_current_function("EV_TestSlopeMove")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), '', UNDEF(0x0), 'mon9996', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40104), UNDEF(0x0), FLOAT(25.718994140625), UNDEF(0x0), FLOAT(1.1979999542236328), UNDEF(0x0), FLOAT(1.4089999198913574), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), FLOAT(25.871994018554688), UNDEF(0x0), FLOAT(0.559999942779541), UNDEF(0x0), FLOAT(-3.1869993209838867), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), 'btl_wait', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0), INT(40104), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(40103), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40103), UNDEF(0x0), '<#E_0#B_0#M_4>', UNDEF(0x0), '<K>the end', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 145,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 146,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_TestSlopeMove

    CallFunction("chr_release", [INT(40103)])
    CallFunction("chr_release", [INT(40104)])
    CallFunction("chr_create", [INT(40103), '', 'mon9996', INT(0)])
    CallFunction("chr_create", [INT(40104), 'chr5001', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40104), FLOAT(25.718994140625), FLOAT(1.1979999542236328), FLOAT(1.4089999198913574), FLOAT(180.0)])
    CallFunction("chr_set_pos", [INT(40103), FLOAT(25.871994018554688), FLOAT(0.559999942779541), FLOAT(-3.1869993209838867), FLOAT(0.0)])
    CallFunction("chr_play_animeclip", [INT(40103), 'btl_wait', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("chr_set_flag", [INT(40103), INT(4)])
    CallFunction("chr_move_to_chr", [INT(40103), INT(40104), FLOAT(10.0), FLOAT(0.09999999403953552), INT(1), INT(0)])
    CallFunction("chr_wait_move", [INT(40103)])
    Command("Cmd_text_00", [INT(40103), '<#E_0#B_0#M_4>', '<K>o fim'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_popup_close_wait", [INT(65535)])
    CallFunction("mes_popup_reset_pos", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10853
    set_current_function("EV_TestCamera")
    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(6.399999618530273), UNDEF(0x0), FLOAT(352.7279052734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.559999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_TestCamera

    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat_chr2", [INT(65534), '', FLOAT(-0.0), FLOAT(1.5999999046325684), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65534), FLOAT(6.399999618530273), FLOAT(352.7279052734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.559999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("wait", [INT(2)])
    CallFunction("reset_flag", [INT(3)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10970
    set_current_function("EV_TestLook")
    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.023999996483325958), UNDEF(0x0), FLOAT(1.484999656677246), UNDEF(0x0), FLOAT(0.008999999612569809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.006999999284744263), UNDEF(0x0), FLOAT(1.484999656677246), UNDEF(0x0), FLOAT(0.02499999850988388), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(9.170997619628906), UNDEF(0x0), FLOAT(179.51995849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2049999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'Reset', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'look down', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'turn to the left', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-90.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

#Instructions EV_TestLook

    CallFunction("camera_lookat_chr", [INT(65533), '', FLOAT(-0.023999996483325958), FLOAT(1.484999656677246), FLOAT(0.008999999612569809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(65533), '', FLOAT(0.006999999284744263), FLOAT(1.484999656677246), FLOAT(0.02499999850988388), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(65533), FLOAT(9.170997619628906), FLOAT(179.51995849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2049999237060547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])

    Label("Loc_133")

    JumpWhenFalse("Loc_127", INT(1))
    CallFunction("menu_create", [INT(1), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [INT(1), 'Resetar', INT(0)])
    CallFunction("menu_additem", [INT(1), 'olhar para baixo', INT(1)])
    CallFunction("menu_additem", [INT(1), 'virar para a esquerda', INT(2)])
    CallFunction("menu_open", [INT(1), INT(100), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(1)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(1)])
    CallFunction("menu_is_canceled", [INT(1)])
    JumpWhenFalse("Loc_128", LoadResult(0))
    POP(4)
    JUMP('Loc_127')
    JUMP('Loc_129')

    Label("Loc_128")

    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_130", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_131", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_132", equal(LoadResult(0), INT(2)))
    JUMP('Loc_129')

    Label("Loc_130")

    CallFunction("chr_look_reset", [INT(65533), FLOAT(0.0)])
    JUMP('Loc_129')

    Label("Loc_131")

    CallFunction("chr_look_dir", [INT(65533), FLOAT(-90.0), FLOAT(0.0), FLOAT(0.009999997913837433)])
    JUMP('Loc_129')

    Label("Loc_132")

    CallFunction("chr_look_dir", [INT(65533), FLOAT(0.0), FLOAT(90.0), FLOAT(0.009999997913837433)])
    JUMP('Loc_129')

    Label("Loc_129")

    POP(4)
    JUMP('Loc_133')

    Label("Loc_127")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10c54
    set_current_function("EV_MgBasketballCharaTest")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0002', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0004', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0112', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0120', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5003', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr5005', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5007', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5110', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), 'chr5114', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr5117', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), 'chr5119', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(-64), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'this.AniMgBasketInit', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'this.AniMgBasketStand', UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.66099548339844), UNDEF(0x0), FLOAT(2.929999351501465), UNDEF(0x0), FLOAT(-63.4219970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.799999237060547), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.462997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'being burnt out', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'OF: Dribbling', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'OF: Shoot', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Standby', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Block', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Steal', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Quit', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40301), UNDEF(0x0), 'chr0000', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40302), UNDEF(0x0), 'chr0002', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40303), UNDEF(0x0), 'chr0004', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40304), UNDEF(0x0), 'chr0112', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40305), UNDEF(0x0), 'chr0120', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40306), UNDEF(0x0), 'chr5001', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40307), UNDEF(0x0), 'chr5003', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40308), UNDEF(0x0), 'chr5005', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40309), UNDEF(0x0), 'chr5007', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40310), UNDEF(0x0), 'chr5110', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40311), UNDEF(0x0), 'chr5114', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40312), UNDEF(0x0), 'chr5117', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(40313), UNDEF(0x0), 'chr5119', UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(-64), UNDEF(0x0), INT(180), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'this.AniMgBasketInit', UNDEF(0x0)],
    )

    add_struct(
	id = 162,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'this.AniMgBasketStand', UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.66099548339844), UNDEF(0x0), FLOAT(2.929999351501465), UNDEF(0x0), FLOAT(-63.4219970703125), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-5.799999237060547), UNDEF(0x0), FLOAT(1.3999996185302734), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(13.462997436523438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'being burnt out', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'OF: Dribbling', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'OF: Shoot', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Standby', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Block', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'DF: Steal', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Quit', UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 141,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(100), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 138,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65000), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65001), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(65003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 157,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions EV_MgBasketballCharaTest

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(12))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(0))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    AssignVar("VAR_4", UNDEF(0x0))
    AssignVar("VAR_5", INT(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_5")
    AssignVar("VAR_5", UNDEF(0x0))
    CallFunction("chr_set_flag", [INT(65000), INT(2)])
    CallFunction("chr_set_flag", [INT(65001), INT(2)])
    CallFunction("chr_set_flag", [INT(65002), INT(2)])
    CallFunction("chr_set_flag", [INT(65003), INT(2)])
    CallFunction("chr_create", [INT(40301), 'chr0000', '', INT(0)])
    CallFunction("chr_create", [INT(40302), 'chr0002', '', INT(0)])
    CallFunction("chr_create", [INT(40303), 'chr0004', '', INT(0)])
    CallFunction("chr_create", [INT(40304), 'chr0112', '', INT(0)])
    CallFunction("chr_create", [INT(40305), 'chr0120', '', INT(0)])
    CallFunction("chr_create", [INT(40306), 'chr5001', '', INT(0)])
    CallFunction("chr_create", [INT(40307), 'chr5003', '', INT(0)])
    CallFunction("chr_create", [INT(40308), 'chr5005', '', INT(0)])
    CallFunction("chr_create", [INT(40309), 'chr5007', '', INT(0)])
    CallFunction("chr_create", [INT(40310), 'chr5110', '', INT(0)])
    CallFunction("chr_create", [INT(40311), 'chr5114', '', INT(0)])
    CallFunction("chr_create", [INT(40312), 'chr5117', '', INT(0)])
    CallFunction("chr_create", [INT(40313), 'chr5119', '', INT(0)])
    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")

    Label("Loc_135")

    JumpWhenFalse("Loc_134", lowerthan(LoadVar("VAR_0"), LoadVar("VAR_2")))
    AssignVar("VAR_6", add(INT(40301), LoadVar("VAR_0")))
    SetVarToAnotherVarValue("VAR_3", input="VAR_6")
    CallFunction("chr_set_pos", [LoadVar("VAR_3"), add(INT(55), LoadVar("VAR_0")), INT(0), INT(-64), INT(180)])
    CallFunction("chr_load_animeclip_group", [LoadVar("VAR_3"), INT(30)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'this.AniMgBasketInit'])
    CallFunction("wait_terminate", [LoadVar("VAR_3"), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'this.AniMgBasketStand'])
    AssignVar("VAR_6", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")
    JUMP('Loc_135')

    Label("Loc_134")

    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(60.66099548339844), FLOAT(2.929999351501465), FLOAT(-63.4219970703125), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-5.799999237060547), FLOAT(1.3999996185302734), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(13.462997436523438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])

    Label("Loc_147")

    JumpWhenFalse("Loc_136", INT(1))
    CallFunction("menu_create", [LoadVar("VAR_1"), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'estando esgotado', INT(0)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'AT: Driblando', INT(1)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'AT: Arremessar', INT(2)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'DF: Aguardando', INT(3)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'DF: Bloquear', INT(4)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'DF: Roubar', INT(5)])
    CallFunction("menu_additem", [LoadVar("VAR_1"), 'Sair', INT(100)])
    CallFunction("menu_set_cursor_pos", [LoadVar("VAR_1"), LoadVar("VAR_4")])
    CallFunction("menu_open", [LoadVar("VAR_1"), INT(100), INT(-1), INT(0), ''])
    AssignVar("VAR_6", UNDEF(0x0))
    CallFunction("menu_wait", [LoadVar("VAR_1")])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_6", input="VAR_7")
    CallFunction("menu_get_cursor_pos", [LoadVar("VAR_1")])
    AssignVar("VAR_7", LoadResult(0))
    SetVarToAnotherVarValue("VAR_4", input="VAR_7")
    CallFunction("menu_close", [LoadVar("VAR_1")])
    CallFunction("menu_is_canceled", [LoadVar("VAR_1")])
    JumpWhenFalse("Loc_137", or3(LoadResult(0), equal(LoadVar("VAR_6"), INT(100))))
    POP(4)
    JUMP('Loc_136')

    Label("Loc_137")

    AssignVar("VAR_7", '')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    AssignVar("VAR_7", LoadVar("VAR_6"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_138", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_139", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_140", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_141", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_142", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_143", equal(LoadResult(0), INT(5)))
    JUMP('Loc_144')

    Label("Loc_138")

    AssignVar("VAR_7", 'this.AniMgBasketStand')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_139")

    AssignVar("VAR_7", 'this.AniMgBasketWait')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_140")

    AssignVar("VAR_7", 'this.AniMgBasketShoot')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_141")

    AssignVar("VAR_7", 'this.AniMgBasketDfWait')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_142")

    AssignVar("VAR_7", 'this.AniMgBasketDfBlockUpJump')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_143")

    AssignVar("VAR_7", 'this.AniMgBasketDfStealLeft')
    SetVarToAnotherVarValue("VAR_5", input="VAR_7")
    JUMP('Loc_144')

    Label("Loc_144")

    JumpWhenFalse("Loc_145", nonequal(LoadVar("VAR_5"), ''))
    AssignVar("VAR_7", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_7")

    Label("Loc_146")

    JumpWhenFalse("Loc_145", lowerthan(LoadVar("VAR_0"), LoadVar("VAR_2")))
    Command("SetAnimation", [add(INT(40301), LoadVar("VAR_0")), INT(2), LoadVar("VAR_5")])
    AssignVar("VAR_7", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_7")
    JUMP('Loc_146')

    Label("Loc_145")

    POP(4)
    JUMP('Loc_147')

    Label("Loc_136")

    AssignVar("VAR_6", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")

    Label("Loc_149")

    JumpWhenFalse("Loc_148", lowerthan(LoadVar("VAR_0"), LoadVar("VAR_2")))
    CallFunction("chr_release", [add(INT(40301), LoadVar("VAR_0"))])
    AssignVar("VAR_6", add(LoadVar("VAR_0"), INT(1)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_6")
    JUMP('Loc_149')

    Label("Loc_148")

    CallFunction("chr_reset_flag", [INT(65000), INT(2)])
    CallFunction("chr_reset_flag", [INT(65001), INT(2)])
    CallFunction("chr_reset_flag", [INT(65002), INT(2)])
    CallFunction("chr_reset_flag", [INT(65003), INT(2)])
    CallFunction("reset_flag", [INT(3)])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x11493
    set_current_function("EV_MgBasketball")
    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>It\'s "1-on-1 basketball."', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(197), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [INT(197), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MgBasketball

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(-1))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(-1))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", INT(-1))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", INT(-1))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>É "basquete 1 contra 1".'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_reset_coordinate", [])
    CallFunction("BASKETBALL_START", [INT(1), INT(197), LoadVar("VAR_2"), LoadVar("VAR_3"), LoadVar("VAR_0"), LoadVar("VAR_1"), or1(INT(1), INT(2))])
    CallFunction("minigame_wait", [])
    CallFunction("fade_in", [FLOAT(0.5), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("global_work", [INT(197)])
    JumpWhenFalse("Loc_150", equal(LoadResult(0), INT(1)))
    AssignVar("VAR_4", 'バスケ：勝ち')
    POP2(1)
    JUMP('Loc_151')

    Label("Loc_150")

    CallFunction("global_work", [INT(197)])
    JumpWhenFalse("Loc_152", equal(LoadResult(0), INT(2)))
    AssignVar("VAR_4", 'バスケ：負け')
    POP2(1)
    JUMP('Loc_151')

    Label("Loc_152")

    CallFunction("global_work", [INT(197)])
    JumpWhenFalse("Loc_153", equal(LoadResult(0), INT(3)))
    AssignVar("VAR_4", 'バスケ：引き分け')
    POP2(1)
    JUMP('Loc_151')

    Label("Loc_153")

    AssignVar("VAR_4", 'バスケ：キャンセル')
    POP2(1)

    Label("Loc_151")

    CallFunction("TALK_END", [])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0x11659
    set_current_function("EV_MG_BASKETBALL_TEST")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(9994), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MG_BASKETBALL_TEST

    CallFunction("EVENT_BEGIN", [INT(9994)])
    CallFunction("MG_BasketballTest", [])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11695
    set_current_function("EV_MG_BASKETBALL_TEST_END")
    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(9995), UNDEF(0x0)],
    )

#Instructions EV_MG_BASKETBALL_TEST_END

    CallFunction("EVENT_NEXT", [INT(9995), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x116b9
    set_current_function("EV_MG_BASKETBALL_ACTIVITY")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5000), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MG_BASKETBALL_ACTIVITY

    CallFunction("EVENT_BEGIN", [INT(5000)])
    CallFunction("MG_BasketballTest", [])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x116f5
    set_current_function("EV_MG_BASKETBALL_ACTIVITY_END")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_MG_BASKETBALL_ACTIVITY_END

    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1170d
    set_current_function("MG_BasketballTest")
    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.52198791503906), UNDEF(0x0), FLOAT(1.803999900817871), UNDEF(0x0), FLOAT(-60.01799011230469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9010000228881836), UNDEF(0x0), FLOAT(106.552978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.96299934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(60.899993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-52.33000183105469), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Basketball 1-on-1."', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(197), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [FLOAT(60.52198791503906), UNDEF(0x0), FLOAT(1.803999900817871), UNDEF(0x0), FLOAT(-60.01799011230469), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.9010000228881836), UNDEF(0x0), FLOAT(106.552978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.96299934387207), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(60.899993896484375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-52.33000183105469), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 144,
	nb_sth1 = 0x0,
	array2 = [INT(-1), UNDEF(0x0), INT(820), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), INT(177), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Basketball 1-on-1."', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 147,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(197), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 148,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions MG_BasketballTest

    CallFunction("fade_in", [FLOAT(0.19999998807907104), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("camera_lookat", [FLOAT(60.52198791503906), FLOAT(1.803999900817871), FLOAT(-60.01799011230469), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.9010000228881836), FLOAT(106.552978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(7.96299934387207), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(65533), FLOAT(60.899993896484375), FLOAT(0.0), FLOAT(-52.33000183105469), FLOAT(180.0)])
    CallFunction("mes_coordinate", [INT(-1), INT(820), add(INT(800), INT(96)), INT(177)])
    Command("Cmd_text_08", [INT(65535), '<C1>Basquete 1 contra 1."'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_reset_coordinate", [])
    CallFunction("BASKETBALL_START", [INT(1), INT(197), INT(-1), INT(-1), INT(65535), INT(65535), or1(INT(1), INT(2))])
    CallFunction("minigame_wait", [])
    CallFunction("fade_out", [FLOAT(0.5), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11907
    set_current_function("MV_RouteMoveNearBattle")
    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(37.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(23.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), FLOAT(53.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(23.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0)],
    )

#Instructions MV_RouteMoveNearBattle


    Label("Loc_155")

    JumpWhenFalse("Loc_154", INT(1))
    CallFunction("chr_move_to", [INT(65534), FLOAT(37.0), FLOAT(0.0), FLOAT(23.0), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("chr_wait_move", [INT(65534)])
    CallFunction("chr_move_to", [INT(65534), FLOAT(53.0), FLOAT(0.0), FLOAT(23.0), FLOAT(2.0), INT(2), INT(0)])
    CallFunction("chr_wait_move", [INT(65534)])
    JUMP('Loc_155')

    Label("Loc_154")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x119bc
    set_current_function("FC_TestString")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Line 1 0123 456 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 2 ABCD', UNDEF(0x0), INT(10), UNDEF(0x0), 'EFGHEJKLMNOPQRSTUVWXYZ ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 3 abcd efghejklmnopqrstuvwxyz ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 4 -+:;. ,@', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), 'Line 1 0123 456 ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 2 ABCD', UNDEF(0x0), INT(10), UNDEF(0x0), 'EFGHEJKLMNOPQRSTUVWXYZ ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 3 abcd efghejklmnopqrstuvwxyz ', UNDEF(0x0), INT(10), UNDEF(0x0), 'Line 4 -+:;. ,@', UNDEF(0x0)],
    )

    add_struct(
	id = 161,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 143,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions FC_TestString

    Command("Cmd_text_08", [INT(65535), 'Linha 1 0123 456 ', INT(10), 'Linha 2 ABCD', INT(10), 'EFGHEJKLMNOPQRSTUVWXYZ ', INT(10), 'Linha 3 abcd efghejklmnopqrstuvwxyz ', INT(10), 'Linha 4 -+:;. ,@'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11a2b
    set_current_function("FC_TestEffect")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (playback + immediate discard)', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (playback + discard on exit)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (Play + Discard at End + Replay)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (effects on fields)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (exits immediately after effects playback)', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evbom003', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(51), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(115), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (playback + immediate discard)', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (playback + discard on exit)', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (Play + Discard at End + Replay)', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (effects on fields)', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Effects (exits immediately after effects playback)', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(5031), UNDEF(0x0), 'battle_sys/test00', UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(17), UNDEF(0x0), INT(65533), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Up_Point', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/evbom003', UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(500), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(500), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(51), UNDEF(0x0), INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 160,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(115), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions FC_TestEffect

    CallFunction("menu_create", [INT(0), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Efeitos (reprodução + descarte imediato)', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Efeitos (reprodução + descarte na saída)', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Efeitos (Reproduzir + Descarte no Fim + Replay)', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Efeitos (efeitos nos campos)', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Efeitos (sai imediatamente após reprodução de efeitos)', INT(4)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_156", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_157", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_158", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_159", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_160", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_161", equal(LoadResult(0), INT(4)))
    JUMP('Loc_156')

    Label("Loc_157")

    CallFunction("effect_load", [INT(65533), INT(5031), 'battle_sys/test00', INT(0)])
    CallFunction("effect_play", [INT(65533), INT(5031), INT(17), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65533), INT(17), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Up_Point', INT(3)])
    CallFunction("effect_wait", [INT(65533), INT(17)])
    CallFunction("effect_release", [INT(65533), INT(5031), INT(0)])
    JUMP('Loc_156')

    Label("Loc_158")

    CallFunction("effect_load", [INT(65533), INT(5031), 'battle_sys/test00', INT(0)])
    CallFunction("effect_play", [INT(65533), INT(5031), INT(17), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65533), INT(17), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Up_Point', INT(3)])
    CallFunction("effect_release", [INT(65533), INT(5031), INT(1)])
    JUMP('Loc_156')

    Label("Loc_159")

    CallFunction("effect_load", [INT(65533), INT(5031), 'battle_sys/test00', INT(0)])
    CallFunction("effect_play", [INT(65533), INT(5031), INT(17), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65533), INT(17), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Up_Point', INT(3)])
    CallFunction("effect_release", [INT(65533), INT(5031), INT(1)])
    CallFunction("wait", [FLOAT(1.0)])
    AssignVar("VAR_1", '破棄予約後は読込も再生もされない')
    POP2(1)
    CallFunction("effect_load", [INT(65533), INT(5031), 'battle_sys/test00', INT(0)])
    CallFunction("effect_attach_chr", [INT(65533), INT(17), INT(65533), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Up_Point', INT(3)])
    JUMP('Loc_156')

    Label("Loc_160")

    CallFunction("effect_load", [INT(65535), INT(3001), 'event/evbom003', INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(500), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(500), FLOAT(2.0), FLOAT(0.0), FLOAT(1.0), INT(0), INT(0), INT(0), INT(2), INT(2), INT(2)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunction("effect_release", [INT(65535), INT(3001), INT(0)])
    JUMP('Loc_156')

    Label("Loc_161")

    CallFunction("effect_play", [INT(65534), INT(51), INT(115), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("wait", [INT(1)])
    CallFunction("effect_stop", [INT(65534), INT(115), INT(1), FLOAT(0.0)])
    JUMP('Loc_156')

    Label("Loc_156")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1209a
    set_current_function("TestAddCraft")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: All crafts destroyed', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Stun Slash Acquisition', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Magna Slash', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Magna Slash II', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Aerial Buster', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: All crafts destroyed.', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: Acquisition of Procyon Fang', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: Procyon Fang destruction.', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2000), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2001), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2002), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2003), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2511), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2511), UNDEF(0x0)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: All crafts destroyed', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Stun Slash Acquisition', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Magna Slash', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Magna Slash II', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van: Acquisition of Aerial Buster', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: All crafts destroyed.', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: Acquisition of Procyon Fang', UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Feri: Procyon Fang destruction.', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2000), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2001), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2002), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2003), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2511), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2511), UNDEF(0x0)],
    )

#Instructions TestAddCraft


    Label("Loc_174")

    JumpWhenFalse("Loc_162", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Van: Todos os crafts destruídos', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Van: Aquisição de Stun Slash', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Van: Aquisição de Magna Slash', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Van: Aquisição de Magna Slash II', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Van: Aquisição de Aerial Buster', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Feri: Todos os crafts destruídos.', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Feri: Aquisição de Procyon Fang', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Feri: Destruição de Procyon Fang.', INT(12)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_163", isfalse(LoadResult(0)))
    AssignVar("VAR_1", LoadVar("VAR_0"))
    SAVERESULT(0)
    JumpWhenTrue("Loc_164", equal(LoadResult(0), INT(0)))
    JumpWhenTrue("Loc_165", equal(LoadResult(0), INT(1)))
    JumpWhenTrue("Loc_166", equal(LoadResult(0), INT(2)))
    JumpWhenTrue("Loc_167", equal(LoadResult(0), INT(3)))
    JumpWhenTrue("Loc_168", equal(LoadResult(0), INT(4)))
    JumpWhenTrue("Loc_169", equal(LoadResult(0), INT(10)))
    JumpWhenTrue("Loc_170", equal(LoadResult(0), INT(11)))
    JumpWhenTrue("Loc_171", equal(LoadResult(0), INT(12)))
    JUMP('Loc_172')

    Label("Loc_164")

    CallFunction("chr_status_clear_craft", [INT(0)])
    JUMP('Loc_172')

    Label("Loc_165")

    CallFunction("chr_status_add_craft", [INT(0), INT(2000)])
    JUMP('Loc_172')

    Label("Loc_166")

    CallFunction("chr_status_add_craft", [INT(0), INT(2001)])
    JUMP('Loc_172')

    Label("Loc_167")

    CallFunction("chr_status_add_craft", [INT(0), INT(2002)])
    JUMP('Loc_172')

    Label("Loc_168")

    CallFunction("chr_status_add_craft", [INT(0), INT(2003)])
    JUMP('Loc_172')

    Label("Loc_169")

    CallFunction("chr_status_clear_craft", [INT(2)])
    JUMP('Loc_172')

    Label("Loc_170")

    CallFunction("chr_status_add_craft", [INT(2), INT(2511)])
    JUMP('Loc_172')

    Label("Loc_171")

    CallFunction("chr_status_remove_craft", [INT(2), INT(2511)])
    JUMP('Loc_172')

    Label("Loc_172")

    JUMP('Loc_173')

    Label("Loc_163")

    POP(4)
    JUMP('Loc_162')

    Label("Loc_173")

    POP(4)
    JUMP('Loc_174')

    Label("Loc_162")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x123e1
    set_current_function("TestOpenNote")
    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(310), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(311), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(312), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(313), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(314), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(315), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(316), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(317), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(310), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(311), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(312), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(313), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(314), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(315), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(316), UNDEF(0x0)],
    )

    add_struct(
	id = 158,
	nb_sth1 = 0x0,
	array2 = [INT(317), UNDEF(0x0)],
    )

#Instructions TestOpenNote

    CallFunction("set_flag", [INT(310)])
    CallFunction("set_flag", [INT(311)])
    CallFunction("set_flag", [INT(312)])
    CallFunction("set_flag", [INT(313)])
    CallFunction("set_flag", [INT(314)])
    CallFunction("set_flag", [INT(315)])
    CallFunction("set_flag", [INT(316)])
    CallFunction("set_flag", [INT(317)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12492
    set_current_function("TestChrClone")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c02', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(40000), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(3.5), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

#Instructions TestChrClone

    CallFunction("chr_change_skin", [INT(0), 'chr0000_c02', INT(0)])
    CallFunction("chr_create_clone", [INT(0), INT(40000), INT(4)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(3.5), FLOAT(-0.0), FLOAT(0.0), FLOAT(180.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1250a
    set_current_function("TestVoice")
    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hup.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'There!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Got 'em!", UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hell yeah!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Bah.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Oh, darn.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Not happening!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Nice!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Hah. Victory's mine.", UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van, you are awesome...!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 137,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hup.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'There!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Got 'em!", UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Hell yeah!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Bah.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Oh, darn.', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Not happening!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Nice!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Hah. Victory's mine.", UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 135,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Van, you are awesome...!', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 140,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 142,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 136,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 139,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 159,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions TestVoice

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")

    Label("Loc_177")

    JumpWhenFalse("Loc_175", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(10), INT(24)])
    CallFunction("menu_additem", [INT(0), 'Hop.', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Lá vai!', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Peguei!', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Com certeza!', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Bah.', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Ah, droga.', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Sem chance!', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Boa!', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Hah. A vitória é minha.', INT(0)])
    CallFunction("menu_additem", [INT(0), 'Van, você é demais...!', INT(0)])
    CallFunction("menu_open", [INT(0), INT(-1), INT(-1), INT(1), ''])
    AssignVar("VAR_1", UNDEF(0x0))
    CallFunction("menu_wait", [INT(0)])
    AssignVar("VAR_2", LoadResult(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    CallFunction("menu_close", [INT(0)])
    CallFunction("menu_is_canceled", [INT(0)])
    JumpWhenFalse("Loc_176", LoadResult(0))
    POP(4)
    JUMP('Loc_175')

    Label("Loc_176")

    CallFunction("sound_play_voice", [INT(65533), LoadVar("VAR_1"), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0)])
    POP(4)
    JUMP('Loc_177')

    Label("Loc_175")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    compile()

script()