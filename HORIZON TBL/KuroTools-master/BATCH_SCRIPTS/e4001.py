from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "e4001",
	varin= [['avoice_btl_34_0008_timer', UNDEF(0x0)],['avoice_btl_34_0009_timer', UNDEF(0x0)],['avoice_btl_34_0009_step', UNDEF(0x0)]],
	varout= [],
    )
    add_function(
	name= "AV_BTL_34_0008",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "AV_BTL_34_0009",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "BreakObjRespawn",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EVENTBTL_NEXT_SEAMLESS",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(2.0)],
	b0= 0x1,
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
	name= "EVENT_BEGIN_SEAMLESS",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EVENT_END_FIELD_BTL",
	input_args  = [UNDEF(0x2)],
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
	name= "EVENT_FINALIZE_SEAMLESS",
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
	name= "EV_04_14_00_BG1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BG2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BG3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL1_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL1_MonsterNotify",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL1_ObjSetting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL1_btlend",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL2_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL2_MonsterNotify",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL2_ObjSetting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL2_btlend",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL3_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL_FlagReset",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL_FlagSet",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_14_00_BTL_Retry",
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
	name= "LPST_setting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_BTL_01",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_BTL_02",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_BTL_03",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_btl_01_ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_btl_02_ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MayaEvent04_14_00_btl_03_ChrDisp",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0)],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OBJECT_setting",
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
	name= "avoice_is_play",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "avoice_play",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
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
	name= "btl_clear_hp_stopper",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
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
	name= "btl_register_hp_stopper",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "btl_register_hp_stopper_ratio",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "btl_wait_monster_load",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_behind_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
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
	name= "camera_pitch",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_wait",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(-1)],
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
	name= "chr_reset_dynamic_bone",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(1), INT(1)],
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
	name= "chr_reset_light_rot",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_dynamic_bone_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0xa), UNDEF(0x9)],
	output_args = [FLOAT(0.0), '', INT(0)],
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
	name= "chr_set_light_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(-1)],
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
	name= "chr_status_get",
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
	name= "chr_status_setup_grendel",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "effect_attach_maya_scene_node",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_detach",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "effect_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "effect_set_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "effect_set_transform_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0xa), UNDEF(0x9)],
	output_args = ['', INT(3)],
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
	name= "end_async",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_entry_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_get_id",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_is_seamless_end",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_maya_scene_attach_camera",
	input_args  = [UNDEF(0x2), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "event_maya_scene_detach_camera",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "event_set_que",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "event_skip_enable",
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
	name= "game_is_zoc",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "get_deltatime",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_effect_set_enable",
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
	name= "map_obj_reset_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_flag",
	input_args  = [UNDEF(0x2), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_wait_delay_load",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_message_close",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(0)],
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
	name= "reset_flag",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "reset_flag_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_blur_set_camera",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_enable",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "screen_dof_set_focus_camera_look",
	input_args  = [UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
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
	name= "set_game_speed",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_play_se",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_se",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "wait_f",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0xfe30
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
#original file addr: 0xfe42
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
#original file addr: 0xfe58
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
#original file addr: 0xfe6e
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
#original file addr: 0xfe84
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
#original file addr: 0xfe9a
    set_current_function("reset_flag_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions reset_flag_range

    Command("Cmd_system_09", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xfeb5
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
#original file addr: 0xfedf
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
#original file addr: 0xfefa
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
#original file addr: 0xff15
    set_current_function("chr_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_alpha

    Command("Cmd_characters_15", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0xff3a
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
#original file addr: 0xff64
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
#original file addr: 0xff84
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
#original file addr: 0xffb3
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
#original file addr: 0xffe2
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
#original file addr: 0x10007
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
#original file addr: 0x1002c
    set_current_function("camera_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_wait

    Command("Cmd_camera_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10047
    set_current_function("camera_pitch")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_pitch

    Command("Cmd_camera_07", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1006c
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
#original file addr: 0x1008c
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
#original file addr: 0x100a2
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
#original file addr: 0x100bd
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
#original file addr: 0x100d3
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
#original file addr: 0x10102
    set_current_function("event_maya_scene_attach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_attach_camera

    Command("Cmd_event_09", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10122
    set_current_function("event_maya_scene_detach_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_maya_scene_detach_camera

    Command("Cmd_event_0A", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1013d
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
#original file addr: 0x1015d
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
#original file addr: 0x10182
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
#original file addr: 0x101a7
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
#original file addr: 0x101bd
    set_current_function("mes_message_close")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_message_close

    Command("Cmd_text_03", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x101d8
    set_current_function("sound_play_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_play_se

    Command("Cmd_sound_10", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10211
    set_current_function("sound_stop_se")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_se

    Command("Cmd_sound_14", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1022c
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
#original file addr: 0x10242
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
#original file addr: 0x1024f
    set_current_function("set_game_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_game_speed

    Command("Cmd_system_12", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10274
    set_current_function("get_deltatime")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(32), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions get_deltatime

    Command("Cmd_system_20", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10286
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
#original file addr: 0x10293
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
#original file addr: 0x102a9
    set_current_function("map_obj_set_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(35), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_flag

    Command("Cmd_map_23", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102c4
    set_current_function("map_obj_reset_flag")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(36), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_reset_flag

    Command("Cmd_map_24", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102df
    set_current_function("map_effect_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(78), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_effect_set_enable

    Command("Cmd_map_4E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x102fa
    set_current_function("map_wait_delay_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(80), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_wait_delay_load

    Command("Cmd_map_50", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10315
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
#original file addr: 0x1033a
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
#original file addr: 0x10350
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
#original file addr: 0x10367
    set_current_function("chr_set_dynamic_bone_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(95), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_influence

    Command("Cmd_characters_5F", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10391
    set_current_function("chr_reset_dynamic_bone")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(97), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_dynamic_bone

    Command("Cmd_characters_61", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x103b1
    set_current_function("chr_set_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(99), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_light_rot

    Command("Cmd_characters_63", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x103db
    set_current_function("chr_reset_light_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(100), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_reset_light_rot

    Command("Cmd_characters_64", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x103f1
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
#original file addr: 0x10411
    set_current_function("chr_status_get")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(31), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_get

    Command("Cmd_battlestatus_1F", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10428
    set_current_function("chr_status_setup_grendel")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(25), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_status_setup_grendel

    Command("Cmd_Auto_Fix_25_37", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10443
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
#original file addr: 0x10459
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
#original file addr: 0x10479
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
#original file addr: 0x10494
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
#original file addr: 0x104aa
    set_current_function("camera_behind_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(44), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_behind_chr

    Command("Cmd_camera_2C", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x104d0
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
#original file addr: 0x104ec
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
#original file addr: 0x104fe
    set_current_function("btl_register_hp_stopper")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(123), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_register_hp_stopper

    Command("Cmd_Auto_Fix_13_123", [INT(0), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10524
    set_current_function("btl_register_hp_stopper_ratio")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(123), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_register_hp_stopper_ratio

    Command("Cmd_Auto_Fix_13_123", [INT(1), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1054a
    set_current_function("btl_clear_hp_stopper")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(123), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_clear_hp_stopper

    Command("Cmd_Auto_Fix_13_123", [INT(2), LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10566
    set_current_function("btl_wait_monster_load")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(13), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions btl_wait_monster_load

    Command("Cmd_Auto_Fix_13_129", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1057c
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
#original file addr: 0x1059b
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
#original file addr: 0x105c2
    set_current_function("EVENT_END_FIELD_BTL")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd1', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventEnd2', UNDEF(0x0)],
    )

#Instructions EVENT_END_FIELD_BTL

    CallFunctionFromAnotherScript("system", "OnEventEnd1", [])
    CallFunction("btl_wait_monster_load", [LoadVar("PARAM_0")])
    CallFunctionFromAnotherScript("system", "OnEventEnd2", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x105ff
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
#original file addr: 0x10617
    set_current_function("EVENT_FINALIZE_SEAMLESS")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventFinalize', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EVENT_FINALIZE_SEAMLESS

    CallFunctionFromAnotherScript("system", "OnEventFinalize", [INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10635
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
#original file addr: 0x10659
    set_current_function("EVENT_BEGIN_SEAMLESS")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnEventBegin', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions EVENT_BEGIN_SEAMLESS

    CallFunctionFromAnotherScript("system", "OnEventBegin", [LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1067e
    set_current_function("event_skip_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(26), UNDEF(0x0)],
    )

#Instructions event_skip_enable

    Command("Cmd_event_1A", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1068b
    set_current_function("event_is_seamless_end")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(51), UNDEF(0x0)],
    )

#Instructions event_is_seamless_end

    Command("Cmd_event_33", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10694
    set_current_function("event_entry_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(29), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_entry_chr

    Command("Cmd_event_1D", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x106b4
    set_current_function("event_get_id")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(39), UNDEF(0x0)],
    )

#Instructions event_get_id

    Command("Cmd_event_27", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x106bd
    set_current_function("event_set_que")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(40), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions event_set_que

    Command("Cmd_event_28", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x106d8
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
#original file addr: 0x106fd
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
#original file addr: 0x1071d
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
#original file addr: 0x1074c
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
#original file addr: 0x10771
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
#original file addr: 0x107b9
    set_current_function("effect_set_transform_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_transform_chr

    Command("Cmd_unknown_5_05", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10810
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
#original file addr: 0x10867
    set_current_function("effect_attach_maya_scene_node")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_attach_maya_scene_node

    Command("Cmd_unknown_5_09", [LoadVar("PARAM_13"), LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_14", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x108be
    set_current_function("effect_detach")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(27), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_detach

    Command("Cmd_unknown_5_1B", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x108d9
    set_current_function("effect_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_alpha

    Command("Cmd_unknown_5_14", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10903
    set_current_function("effect_set_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_speed

    Command("Cmd_unknown_5_1E", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1092d
    set_current_function("screen_blur_set_camera")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_blur_set_camera

    Command("Cmd_unknown_8_01", [LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_9", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1096b
    set_current_function("screen_dof_set_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_enable

    Command("Cmd_unknown_8_05", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10981
    set_current_function("screen_dof_set_focus_camera_look")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_camera_look

    Command("Cmd_unknown_8_07", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1099c
    set_current_function("avoice_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_play

    Command("Cmd_activevoice_00", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x109b3
    set_current_function("avoice_is_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(20), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions avoice_is_play

    Command("Cmd_Auto_Fix_20_4", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x109c5
    set_current_function("game_is_zoc")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(28), UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

#Instructions game_is_zoc

    Command("Cmd_achievements_26", [])
    AssignVar("VAR_0", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x109ce
    set_current_function("EVENTBTL_NEXT_SEAMLESS")
    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), 'EVENTBTL_NEXT_SEAMLESS:既にイベント起動中です(', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), ')', UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(124), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(92), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(9210), UNDEF(0x0), INT(9229), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.ExecuteEventNext', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions EVENTBTL_NEXT_SEAMLESS

    CallFunction("event_get_id", [])
    JumpWhenFalse("Loc_0", equal(LoadResult(0), LoadVar("PARAM_1")))
    Command("Cmd_system_0A", ['EVENTBTL_NEXT_SEAMLESS:既にイベント起動中です(', LoadVar("PARAM_1"), ')'])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_0")

    AssignVar("VAR_2", 'EVENTBTL_NEXT_SEAMLESS開始')
    POP2(1)
    CallFunction("set_flag", [INT(124)])
    CallFunction("set_flag", [INT(24)])
    CallFunction("set_flag", [INT(8)])
    CallFunction("set_flag", [INT(13)])
    CallFunction("set_flag", [INT(22)])
    CallFunction("set_flag", [INT(14)])
    CallFunction("set_flag", [INT(92)])
    CallFunction("set_flag", [INT(86)])
    CallFunction("wait", [LoadVar("PARAM_0")])
    CallFunction("reset_flag", [INT(24)])
    CallFunction("reset_flag", [INT(8)])
    CallFunction("reset_flag", [INT(13)])
    CallFunction("reset_flag", [INT(22)])
    CallFunction("reset_flag", [INT(14)])
    CallFunction("reset_flag", [INT(86)])
    CallFunction("reset_flag_range", [INT(9210), INT(9229)])
    CallFunction("btl_is_battle", [INT(1)])
    JumpWhenFalse("Loc_1", LoadResult(0))
    CallFunction("event_set_que", [LoadVar("PARAM_1"), INT(1)])
    JUMP('Loc_2')

    Label("Loc_1")

    CallFunctionFromAnotherScript("system", "ExecuteEventNext", [LoadVar("PARAM_1"), INT(1)])

    Label("Loc_2")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10bc9
    set_current_function("Init")
    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = ['t_mon_e4001', UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_load_mons_table", ['t_mon_e4001'])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10be7
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

    add_struct(
	id = 30,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(302), UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    CallFunction("LPST_setting", [])
    CallFunction("OBJECT_setting", [])
    AssignVar("VAR_0", FLOAT(0.0))
    STORE32(0)
    AssignVar("VAR_0", FLOAT(0.0))
    STORE32(1)
    AssignVar("VAR_0", INT(0))
    STORE32(2)
    CallFunction("flag", [INT(302)])
    JumpWhenFalse("Loc_3", isfalse(LoadResult(0)))

    Label("Loc_3")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10c5b
    set_current_function("LPST_setting")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

#Instructions LPST_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_4", LoadResult(0))

    Label("Loc_4")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10c80
    set_current_function("OBJECT_setting")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32475), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32475), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32475), UNDEF(0x0)],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32475), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions OBJECT_setting

    CallFunction("flag", [INT(300)])
    JumpWhenFalse("Loc_5", LoadResult(0))
    CallFunction("flag", [INT(32475)])
    JumpWhenFalse("Loc_6", isfalse(LoadResult(0)))
    CallFunction("EV_04_14_00_BTL1_ObjSetting", [])

    Label("Loc_6")

    CallFunction("flag", [INT(32475)])
    JumpWhenFalse("Loc_5", LoadResult(0))
    CallFunction("EV_04_14_00_BTL2_ObjSetting", [])

    Label("Loc_5")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10cfc
    set_current_function("EV_04_14_00_BTL1_ObjSetting")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock10', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock11', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock12', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock13', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock10', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock11', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock12', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S1_rock13', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S2_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL1_ObjSetting

    CallFunction("map_obj_reset_flag", ['S1_base', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock00', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock01', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock02', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock03', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock04', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock05', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock06', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock07', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock08', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock09', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock10', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock11', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock12', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S1_rock13', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock00', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock01', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock02', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock03', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock04', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock05', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock06', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock07', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock08', INT(2048)])
    CallFunction("map_obj_set_flag", ['S2_rock09', INT(2048)])
    CallFunction("EV_04_14_00_BG1", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x10fd2
    set_current_function("EV_04_14_00_BTL2_ObjSetting")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock10', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock11', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock12', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock13', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock10', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock11', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock12', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['S1_rock13', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock00', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock01', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock02', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock03', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock04', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock05', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock06', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock07', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock08', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['S2_rock09', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL2_ObjSetting

    CallFunction("map_obj_set_flag", ['S1_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock00', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock01', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock02', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock03', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock04', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock05', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock06', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock07', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock08', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock09', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock10', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock11', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock12', INT(2048)])
    CallFunction("map_obj_set_flag", ['S1_rock13', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_base', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock00', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock01', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock02', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock03', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock04', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock05', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock06', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock07', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock08', INT(2048)])
    CallFunction("map_obj_reset_flag", ['S2_rock09', INT(2048)])
    CallFunction("EV_04_14_00_BG3", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x112a8
    set_current_function("EV_04_14_00_BG1")
    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P1_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BG1

    CallFunction("map_obj_reset_flag", ['P1_base', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P1_sky', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P1_rok1', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P1_rok2', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P1_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P1_vfx1', INT(1)])
    CallFunction("map_effect_set_enable", ['P1_vfx2', INT(1)])
    CallFunction("map_effect_set_enable", ['P1_vfx3', INT(1)])
    CallFunction("map_effect_set_enable", ['P1_vfx4', INT(1)])
    CallFunction("map_effect_set_enable", ['P1_vfx5', INT(1)])
    CallFunction("map_obj_set_flag", ['P2_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P2_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx5', INT(0)])
    CallFunction("map_obj_set_flag", ['P3_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P3_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx5', INT(0)])
    CallFunction("map_effect_set_enable", ['Laegjarn1', INT(1)])
    CallFunction("map_effect_set_enable", ['Laegjarn3', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11611
    set_current_function("EV_04_14_00_BG2")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P2_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P2_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P2_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P2_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P3_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BG2

    CallFunction("map_obj_set_flag", ['P1_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P1_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx5', INT(0)])
    CallFunction("map_obj_reset_flag", ['P2_base', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P2_sky', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P2_rok1', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P2_rok2', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P2_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P2_vfx1', INT(1)])
    CallFunction("map_effect_set_enable", ['P2_vfx2', INT(1)])
    CallFunction("map_effect_set_enable", ['P2_vfx3', INT(1)])
    CallFunction("map_effect_set_enable", ['P2_vfx4', INT(1)])
    CallFunction("map_effect_set_enable", ['P2_vfx5', INT(1)])
    CallFunction("map_obj_set_flag", ['P3_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P3_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P3_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P3_vfx5', INT(0)])
    CallFunction("map_effect_set_enable", ['Laegjarn1', INT(1)])
    CallFunction("map_effect_set_enable", ['Laegjarn3', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1197a
    set_current_function("EV_04_14_00_BG3")
    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P1_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P1_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['P2_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx3', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx4', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P2_vfx5', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_base', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_sky', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok1', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok2', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = ['P3_rok3', UNDEF(0x0), INT(2048), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx1', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx2', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx4', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['P3_vfx5', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = ['Laegjarn3', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BG3

    CallFunction("map_obj_set_flag", ['P1_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P1_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P1_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P1_vfx5', INT(0)])
    CallFunction("map_obj_set_flag", ['P2_base', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_sky', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok1', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok2', INT(2048)])
    CallFunction("map_obj_set_flag", ['P2_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P2_vfx1', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx2', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx3', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx4', INT(0)])
    CallFunction("map_effect_set_enable", ['P2_vfx5', INT(0)])
    CallFunction("map_obj_reset_flag", ['P3_base', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P3_sky', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P3_rok1', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P3_rok2', INT(2048)])
    CallFunction("map_obj_reset_flag", ['P3_rok3', INT(2048)])
    CallFunction("map_effect_set_enable", ['P3_vfx1', INT(1)])
    CallFunction("map_effect_set_enable", ['P3_vfx2', INT(1)])
    CallFunction("map_effect_set_enable", ['P3_vfx3', INT(1)])
    CallFunction("map_effect_set_enable", ['P3_vfx4', INT(1)])
    CallFunction("map_effect_set_enable", ['P3_vfx5', INT(1)])
    CallFunction("map_effect_set_enable", ['Laegjarn1', INT(0)])
    CallFunction("map_effect_set_enable", ['Laegjarn3', INT(1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11ce3
    set_current_function("EV_04_14_00_BTL1")
    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-8.0), UNDEF(0x0), FLOAT(0.9269998073577881), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.279998779296875), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.413000106811523), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(-0.5230000019073486), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(-0.18199998140335083), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL1

    CallFunction("party_clear", [INT(3)])
    CallFunction("party_join", [INT(15), INT(3), INT(0)])
    CallFunction("party_set_leader", [INT(15), INT(3)])
    CallFunction("party_change", [INT(3)])
    CallFunction("EVENT_BEGIN", [INT(1064)])
    CallFunction("camera_lookat", [FLOAT(-8.0), FLOAT(0.9269998073577881), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.279998779296875), FLOAT(90.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.413000106811523), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(15), '', '', INT(0)])
    CallFunction("chr_create", [INT(175), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("MayaEvent04_14_00_BTL_01", [INT(0), INT(1)])
    CallFunction("event_entry_chr", [INT(15), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(175), INT(0), INT(0)])
    CallFunction("chr_set_pos", [INT(15), FLOAT(-8.0), FLOAT(-0.5230000019073486), FLOAT(0.0), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(175), FLOAT(2.0), FLOAT(-0.18199998140335083), FLOAT(0.0), FLOAT(270.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("MayaEvent04_14_00_BTL_01", [INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE_SEAMLESS", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x11f98
    set_current_function("EV_04_14_00_BTL1_END")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(65531), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(400), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-9.775997161865234), UNDEF(0x0), FLOAT(-0.020999997854232788), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_04_14_00_BTL1', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(2186), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL1_END

    CallFunction("EV_04_14_00_BTL_FlagSet", [])
    CallFunction("chr_status_setup_grendel", [INT(0), INT(15)])
    CallFunction("chr_status_set", [INT(65531), INT(4), INT(0)])
    CallFunction("btl_sboost_gauge_add_value", [INT(400)])
    CallFunction("event_is_seamless_end", [])
    JumpWhenFalse("Loc_7", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-9.775997161865234), FLOAT(-0.020999997854232788), FLOAT(-0.0), FLOAT(90.0)])
    CallFunction("camera_rotate", [FLOAT(6.0), FLOAT(90.0), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    JUMP('Loc_8')

    Label("Loc_7")

    CallFunction("camera_behind_chr", [INT(65533), FLOAT(6.0), FLOAT(1.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_reset_flag", [INT(175), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [INT(15), or1(or1(INT(4), INT(8)), INT(16))])

    Label("Loc_8")

    CallFunction("EVENT_END_FIELD_BTL", ['BT_AREA_EV_04_14_00_BTL1'])
    CallFunction("btl_register_hp_stopper_ratio", [INT(175), INT(50), INT(0)])
    CallFunction("avoice_play", [INT(2186), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12168
    set_current_function("EV_04_14_00_BTL1_MonsterNotify")
    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(240), UNDEF(0x0), 'EV_04_14_00_BTL1_btlend', UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL1_MonsterNotify

    JumpWhenFalse("Loc_9", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("chr_info", [INT(65534), INT(10)])
    JumpWhenFalse("Loc_9", loweroreq(LoadResult(0), FLOAT(0.5)))
    Command("Cmd_system_03", [INT(65535), INT(240), 'EV_04_14_00_BTL1_btlend'])

    Label("Loc_9")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121c5
    set_current_function("EV_04_14_00_BTL1_btlend")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1065), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL1_btlend

    CallFunction("EVENTBTL_NEXT_SEAMLESS", [INT(1065), FLOAT(0.2999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x121e9
    set_current_function("EV_04_14_00_BTL2")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(1065), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL2

    CallFunction("EVENT_BEGIN_SEAMLESS", [INT(1065)])
    CallFunction("chr_create", [INT(15), '', '', INT(0)])
    CallFunction("chr_create", [INT(175), '', '', INT(0)])
    CallFunction("event_entry_chr", [INT(15), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(175), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("MayaEvent04_14_00_BTL_02", [INT(0), INT(1)])
    CallFunction("MayaEvent04_14_00_BTL_02", [INT(0), INT(0)])
    CallFunction("EVENT_FINALIZE_SEAMLESS", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12312
    set_current_function("EV_04_14_00_BTL2_END")
    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.046999990940093994), UNDEF(0x0), FLOAT(3.2669992446899414), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.272994995117188), UNDEF(0x0), FLOAT(-179.6319580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = ['BT_AREA_EV_04_14_00_BTL2', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(13), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL2_END

    CallFunction("EV_04_14_00_BTL_FlagSet", [])
    CallFunction("event_is_seamless_end", [])
    JumpWhenFalse("Loc_10", isfalse(LoadResult(0)))
    CallFunction("chr_set_pos", [INT(65533), FLOAT(0.0), FLOAT(-0.046999990940093994), FLOAT(3.2669992446899414), FLOAT(180.0)])
    CallFunction("camera_rotate", [FLOAT(16.272994995117188), FLOAT(-179.6319580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    JUMP('Loc_11')

    Label("Loc_10")

    CallFunction("camera_behind_chr", [INT(65533), FLOAT(6.0), FLOAT(1.0), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_reset_flag", [INT(175), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_reset_flag", [INT(15), or1(or1(INT(4), INT(8)), INT(16))])

    Label("Loc_11")

    CallFunction("EVENT_END_FIELD_BTL", ['BT_AREA_EV_04_14_00_BTL2'])
    CallFunction("btl_clear_hp_stopper", [INT(175)])
    CallFunction("btl_register_hp_stopper", [INT(175), INT(1), INT(0)])
    CallFunction("chr_status_set", [INT(175), INT(13), INT(50)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x124ac
    set_current_function("EV_04_14_00_BTL2_MonsterNotify")
    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65534), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), INT(240), UNDEF(0x0), 'EV_04_14_00_BTL2_btlend', UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL2_MonsterNotify

    JumpWhenFalse("Loc_12", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("chr_status_get", [INT(65534), INT(7)])
    JumpWhenFalse("Loc_12", loweroreq(LoadResult(0), INT(1)))
    Command("Cmd_system_03", [INT(65535), INT(240), 'EV_04_14_00_BTL2_btlend'])

    Label("Loc_12")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12509
    set_current_function("EV_04_14_00_BTL2_btlend")
    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(1066), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL2_btlend

    CallFunction("EVENTBTL_NEXT_SEAMLESS", [INT(1066), FLOAT(0.2999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1252d
    set_current_function("EV_04_14_00_BTL3")
    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(1066), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 33,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL3

    CallFunction("EVENT_BEGIN_SEAMLESS", [INT(1066)])
    CallFunction("chr_create", [INT(15), '', '', INT(0)])
    CallFunction("chr_create", [INT(175), '', '', INT(0)])
    CallFunction("event_entry_chr", [INT(15), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(175), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("MayaEvent04_14_00_BTL_03", [INT(0), INT(1)])
    CallFunction("MayaEvent04_14_00_BTL_03", [INT(0), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x12692
    set_current_function("EV_04_14_00_BTL3_END")
    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_14_00_BTL3_END

    CallFunction("EV_04_14_00_BTL_FlagReset", [])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x126c5
    set_current_function("MayaEvent04_14_00_BTL_01")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9054), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_01', UNDEF(0x0), 'ev_04_14_00_btl_01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_02', UNDEF(0x0), 'ev_04_14_00_btl_01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_03', UNDEF(0x0), 'ev_04_14_00_btl_01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_04', UNDEF(0x0), 'ev_04_14_00_btl_01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_05', UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_06', UNDEF(0x0), 'ev_04_14_00_btl_01_06', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_07', UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_00_BTL_05', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_00_BTL_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_22', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(360), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>This place... <w1000>So you shifted us?!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43679), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), 'Eff_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41498), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41218), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40774), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>This false world nears a new end, and beyond it, a', UNDEF(0x0), INT(10), UNDEF(0x0), 'new beginning.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43680), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40774), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40775), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0), INT(320), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>Man may not have been able to fell god, but a new', UNDEF(0x0), INT(10), UNDEF(0x0), 'dawn will come nonetheless.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43681), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9054), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_01', UNDEF(0x0), 'ev_04_14_00_btl_01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_02', UNDEF(0x0), 'ev_04_14_00_btl_01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_03', UNDEF(0x0), 'ev_04_14_00_btl_01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_04', UNDEF(0x0), 'ev_04_14_00_btl_01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_05', UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_06', UNDEF(0x0), 'ev_04_14_00_btl_01_06', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_01_07', UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_00_BTL_05', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_00_BTL_06', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_07', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_22', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(360), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>This place... <w1000>So you shifted us?!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43679), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(190), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(37), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), 'Eff_Point', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41178), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41176), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41498), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41218), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40774), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>This false world nears a new end, and beyond it, a', UNDEF(0x0), INT(10), UNDEF(0x0), 'new beginning.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43680), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40774), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40775), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_01_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_01_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0), INT(320), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<W500>Man may not have been able to fell god, but a new', UNDEF(0x0), INT(10), UNDEF(0x0), 'dawn will come nonetheless.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43681), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(100), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(200), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions MayaEvent04_14_00_BTL_01

    AssignVar("VAR_2", INT(11111))
    POP2(1)
    JumpWhenFalse("Loc_13", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9054)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_create", [INT(15), 'chr0009', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(175), 'chr0011', '', or1(or1(INT(4), INT(8)), INT(16))])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", LoadVar("PARAM_0"))
    CallFunction("begin_async", [INT(1)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_01', 'ev_04_14_00_btl_01_01', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_02', 'ev_04_14_00_btl_01_02', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_03', 'ev_04_14_00_btl_01_03', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_04', 'ev_04_14_00_btl_01_04', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_05', 'ev_04_14_00_btl_01_05', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_06', 'ev_04_14_00_btl_01_06', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_01_07', 'ev_04_14_00_btl_01_07', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3042), 'event/ev3my04_14_00_BTL_05', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3043), 'event/ev3my04_14_00_BTL_01', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3044), 'event/ev3my04_14_00_BTL_06', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3045), 'event/ev3my04_14_00_BTL_07', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3046), 'event/ev3my04_14_00_BTL_22', INT(1)])
    CallFunction("end_async", [])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_15")

    CallFunction("chr_set_flag", [INT(15), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(175), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("event_entry_chr", [INT(15), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(175), INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(15), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(175), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(90.0), INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(15), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(175), FLOAT(0.2999999523162842), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_light_rot", [INT(100), INT(360), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("screen_blur_set_camera", [INT(300), FLOAT(1.0), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(100.0), FLOAT(2.0), INT(0)])
    AssignVar("VAR_2", 'カット01_転移ゲートからグレンデルが落ちる')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("sound_play_se", [INT(42158), FLOAT(-12.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_01', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_01', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3042), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(541), 'Eff_Point', INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("sound_play_se", [INT(41281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(30), INT(0)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41126), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41172), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(37), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(542), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット02_宇宙へシフト')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_02', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_02', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3046), INT(545), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(545), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(40), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(545), FLOAT(1.0), FLOAT(5.0), INT(0)])
    Command("Cmd_text_06", [INT(15), INT(14), INT(15), '<W500>Este lugar... <w1000>Então você nos transportou?!', INT(11), INT(43679)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(190), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(545), INT(0), FLOAT(0.0)])
    AssignVar("VAR_2", 'カット03_シャダイの気配を察知')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_03', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_03', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(37), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(544), 'Eff_Point', INT(0), INT(0), INT(0), INT(90), INT(0), INT(0), INT(1), INT(1), INT(1), or1(INT(3), INT(256)), INT(0)])
    CallFunction("sound_play_se", [INT(41178), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41176), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット04_驚くグレンデル')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_04', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_04', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_f", [INT(15)])
    CallFunction("sound_play_se", [INT(41498), FLOAT(-7.0), INT(0), FLOAT(-0.09999999403953552), FLOAT(0.6499998569488525), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット05_シャダイの落下')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_05', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_05', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_01_05', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3044), INT(543), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(543), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(41218), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(30), INT(0)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(40774), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(60), INT(0)])
    Command("Cmd_text_06", [INT(175), INT(14), INT(15), '<W500>Este mundo falso se aproxima de um novo fim, e além dele, um', INT(10), 'novo começo.', INT(11), INT(43680)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット06_脚を見せる')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_06', INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_01_06', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("sound_play_se", [INT(40774), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait_f", [INT(40)])
    CallFunction("sound_play_se", [INT(40775), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3042), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3043), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3044), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3045), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3046), INT(0)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_2", 'カット07_夜明けは必ず実現する')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_01_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_01_07', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_01_07', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_01_07', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_set_light_rot", [INT(55), INT(320), FLOAT(2.5), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(175), INT(14), INT(15), '<W500>O homem pode não ter conseguido derrubar deus, mas um novo', INT(10), 'amanhecer virá mesmo assim.', INT(11), INT(43681)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(100), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(200), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("wait_f", [INT(35)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("sound_stop_se", [INT(42158), INT(1)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(1)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(15), FLOAT(1.0), FLOAT(0.09999999403953552), '', INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(175), FLOAT(1.0), FLOAT(0.09999999403953552), '', INT(0)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    JumpWhenFalse("Loc_16", LoadVar("PARAM_1"))
    CallFunction("debug_wait", [])
    CallFunction("chr_release", [INT(15)])
    CallFunction("chr_release", [INT(175)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("EVENT_END", [])

    Label("Loc_16")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13cbe
    set_current_function("MayaEvent04_14_00_btl_01_ChrDisp")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_00_btl_01_ChrDisp

    JumpWhenFalse("Loc_17", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_3"), INT(2)])
    JUMP('Loc_18')

    Label("Loc_17")

    CallFunction("chr_set_flag", [LoadVar("PARAM_3"), INT(2)])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_2"), INT(2)])
    JUMP('Loc_20')

    Label("Loc_19")

    CallFunction("chr_set_flag", [LoadVar("PARAM_2"), INT(2)])

    Label("Loc_20")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x13d4f
    set_current_function("MayaEvent04_14_00_BTL_02")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9055), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_01', UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_02', UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_03', UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_04', UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_05', UNDEF(0x0), 'ev_04_14_00_btl_02_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_06', UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'battle/atk_chr0009_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_00_BTL_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_00_BTL_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_00_BTL_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(239), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Too slow!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43756), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41546), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Gah!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43757), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(548), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41240), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(88), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Are you done already? After all that bluster?', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43758), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0), INT(320), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Heh. Not even close. Just figured you could use a', UNDEF(0x0), INT(10), UNDEF(0x0), 'little freebie.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43759), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9055), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_01', UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_02', UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_03', UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_04', UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_05', UNDEF(0x0), 'ev_04_14_00_btl_02_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_02_06', UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'battle/atk_chr0009_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_09', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_00_BTL_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_00_BTL_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_00_BTL_01', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(239), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(300), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Too slow!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43756), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41546), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41289), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Gah!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43757), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), FLOAT(-5.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(548), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41240), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(88), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Are you done already? After all that bluster?', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43758), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_02_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_02_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(55), UNDEF(0x0), INT(320), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Heh. Not even close. Just figured you could use a', UNDEF(0x0), INT(10), UNDEF(0x0), 'little freebie.', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43759), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_00_BTL_02

    JumpWhenFalse("Loc_21", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9055)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_create", [INT(15), 'chr0009', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(175), 'chr0011', '', or1(or1(INT(4), INT(8)), INT(16))])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", LoadVar("PARAM_0"))
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_01', 'ev_04_14_00_btl_02_01', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_02', 'ev_04_14_00_btl_02_02', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_03', 'ev_04_14_00_btl_02_03', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_04', 'ev_04_14_00_btl_02_04', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_05', 'ev_04_14_00_btl_02_05', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_02_06', 'ev_04_14_00_btl_02_06', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3043), 'event/ev3my04_14_00_BTL_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3044), 'battle/atk_chr0009_09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3045), 'event/ev3my04_14_00_BTL_08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3046), 'event/ev3my04_14_00_BTL_09', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3047), 'event/ev3my04_14_00_BTL_10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3048), 'event/ev3my04_14_00_BTL_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3049), 'event/ev3my04_14_00_BTL_01', INT(1)])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_23")

    CallFunction("chr_set_flag", [INT(15), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(175), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(15), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(175), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_light_rot", [INT(239), INT(150), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42158), FLOAT(-12.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("screen_blur_set_camera", [INT(300), FLOAT(1.0), INT(0), INT(0), INT(0), FLOAT(0.5), FLOAT(100.0), FLOAT(2.0), INT(0)])
    AssignVar("VAR_2", 'カット01_グレンデルの攻撃を回避し反撃')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_01', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_02_01', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_01', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(41376), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("sound_play_se", [INT(41376), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(20), INT(0)])
    CallFunction("sound_play_se", [INT(41376), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(25), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(544), INT(15), INT(0), FLOAT(0.2999999523162842), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(63), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3044), INT(543), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(543), INT(15), INT(0), FLOAT(1.6999998092651367), INT(0), INT(0), INT(0), INT(10), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(64), INT(0)])
    CallFunction("chr_set_flag", [INT(175), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(542), INT(175), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(175), INT(14), INT(15), 'Lento demais!', INT(11), INT(43756)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(70), INT(0)])
    CallFunction("chr_reset_flag", [INT(175), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(542), INT(175), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3047), INT(546), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(546), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'LeftHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41025), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(542), INT(0), FLOAT(0.0)])
    AssignVar("VAR_2", 'カット02_顔にシャダイの拳が刺さる')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_02', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_02_02', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_02', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41546), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41289), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット03_ ライズブレイカー')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_03', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_02_03', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_03', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    Command("Cmd_text_06", [INT(15), INT(14), INT(15), 'Gah!', INT(11), INT(43757)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3046), INT(545), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(545), INT(15), INT(0), FLOAT(0.0), INT(1), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41172), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41215), FLOAT(-5.0), FLOAT(0.5), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(545), INT(0), FLOAT(0.0)])
    AssignVar("VAR_2", 'カット04_グレンデルが別のデブリに着地')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_04', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_02_04', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_04', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("EV_04_14_00_BTL2_ObjSetting", [])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(35), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3048), INT(547), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(547), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(548), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(548), INT(15), INT(0), FLOAT(-0.19999998807907104), INT(0), INT(0), INT(130), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41126), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(41215), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(45), INT(0)])
    CallFunction("sound_play_se", [INT(41240), FLOAT(5.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(88), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(542), INT(175), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-7.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(90), INT(0)])
    CallFunction("chr_reset_flag", [INT(175), INT(2)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット05_ もう終わりか？')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_05', INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_05', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    Command("Cmd_text_06", [INT(175), INT(14), INT(15), 'Já acabou? Depois de toda aquela marra?', INT(11), INT(43758)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3043), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3044), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3045), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3046), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3047), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3048), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3049), INT(0)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    AssignVar("VAR_2", 'カット06_サービスしてやっただけだ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_02_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_02_06', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_02_06', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_02_06', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_set_light_rot", [INT(55), INT(320), FLOAT(1.5), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(15), INT(14), INT(15), 'Heh. Nem perto. Só achei que você poderia aceitar uma', INT(10), 'pequena colher de chá.', INT(11), INT(43759)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("sound_stop_se", [INT(42158), INT(1)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(1)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(15), FLOAT(1.0), FLOAT(0.2999999523162842), '', INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(175), FLOAT(1.0), FLOAT(0.2999999523162842), '', INT(0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    JumpWhenFalse("Loc_24", LoadVar("PARAM_1"))
    CallFunction("debug_wait", [])
    CallFunction("chr_release", [INT(15)])
    CallFunction("chr_release", [INT(175)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])

    Label("Loc_24")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x157d5
    set_current_function("MayaEvent04_14_00_btl_02_ChrDisp")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_00_btl_02_ChrDisp

    JumpWhenFalse("Loc_25", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_3"), INT(2)])
    JUMP('Loc_26')

    Label("Loc_25")

    CallFunction("chr_set_flag", [LoadVar("PARAM_3"), INT(2)])

    Label("Loc_26")

    JumpWhenFalse("Loc_27", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_2"), INT(2)])
    JUMP('Loc_28')

    Label("Loc_27")

    CallFunction("chr_set_flag", [LoadVar("PARAM_2"), INT(2)])

    Label("Loc_28")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x15866
    set_current_function("MayaEvent04_14_00_BTL_03")
    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9056), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_00', UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_01', UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_02', UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_03', UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_04', UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_05', UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_06', UNDEF(0x0), 'ev_04_14_00_btl_03_06', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_07', UNDEF(0x0), 'ev_04_14_00_btl_03_07', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_08', UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_09', UNDEF(0x0), 'ev_04_14_00_btl_03_09', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_10', UNDEF(0x0), 'ev_04_14_00_btl_03_10', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_11', UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_00_BTL_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_00_BTL_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_13', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_00_BTL_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_00_BTL_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_00_BTL_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), 'event/ev3prologue_40', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), 'event/ev3my04_14_00_BTL_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_00_BTL_16', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_00_BTL_17', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), 'event/ev3my04_14_00_BTL_18', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'e40rok10b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(239), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_00', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightFoot', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(548), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41473), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41218), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41039), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41240), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(48), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(175), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41414), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41109), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Guh...!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43687), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41103), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<S5>Payback time... <w1000>Take this!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43688), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_08', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41163), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), INT(553), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_09', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_09', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41073), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(550), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_10', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_10', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41473), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_11', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41124), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(9056), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'chr0009', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'chr0011', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_00', UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_01', UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_02', UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_03', UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_04', UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_05', UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_06', UNDEF(0x0), 'ev_04_14_00_btl_03_06', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_07', UNDEF(0x0), 'ev_04_14_00_btl_03_07', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_08', UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_09', UNDEF(0x0), 'ev_04_14_00_btl_03_09', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_10', UNDEF(0x0), 'ev_04_14_00_btl_03_10', UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_04_14_00_btl_03_11', UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/ev3my04_14_00_BTL_12', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/ev3my04_14_00_BTL_10', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), 'event/ev3my04_14_00_BTL_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), 'event/ev3my04_14_00_BTL_11', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), 'event/ev3my04_14_00_BTL_13', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), 'event/ev3my04_14_00_BTL_14', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), 'event/ev3my04_14_00_BTL_08', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), 'event/ev3my04_14_00_BTL_20', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), 'event/ev3prologue_40', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), 'event/ev3my04_14_00_BTL_15', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), 'event/ev3my04_14_00_BTL_16', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), 'event/ev3my04_14_00_BTL_17', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), 'event/ev3my04_14_00_BTL_18', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'e40rok10b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = ['gameCamera', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'Game_Point0', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'Game_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), 'Game_Point3', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(239), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_00', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_00', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightFoot', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(548), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41473), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41218), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.04999999701976776), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.009999997913837433), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(72), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(548), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_01', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41082), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41039), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.8499999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41240), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(48), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), INT(175), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-90), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41567), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41568), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41025), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_02', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_03', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_03', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(545), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41414), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41268), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_04', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_04', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(546), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(546), UNDEF(0x0), INT(15), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41109), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41049), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(35), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(175), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), 'Guh...!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43687), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.019999995827674866), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(45), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41172), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(545), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40602), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_05', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_05', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(38), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(544), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(544), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41215), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41103), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(43), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41376), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41048), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(50), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41042), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(547), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(547), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_06', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_06', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_07', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_07', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'LeftHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41177), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(15), UNDEF(0x0), INT(14), UNDEF(0x0), INT(15), UNDEF(0x0), '<S5>Payback time... <w1000>Take this!', UNDEF(0x0), INT(11), UNDEF(0x0), INT(43688), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(100), UNDEF(0x0), INT(150), UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_08', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_08', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41050), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(551), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(551), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), '', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41163), UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41126), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3054), UNDEF(0x0), INT(553), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(553), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'Head', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(60), UNDEF(0x0)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_09', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_09', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41073), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(550), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(175), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41124), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41448), UNDEF(0x0), FLOAT(-2.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_10', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_10', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3053), UNDEF(0x0), INT(552), UNDEF(0x0), INT(128), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(552), UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), 'RightHand_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41473), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41168), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(175), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = ['ev_04_14_00_btl_03_11', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), 'ev_04_14_00_btl_03_11', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(2.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41281), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41125), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(80), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41259), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41124), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(41173), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(110), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(550), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), INT(120), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(42158), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3044), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3045), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3046), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3047), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3048), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3049), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3050), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3051), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3052), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_00_BTL_03

    JumpWhenFalse("Loc_29", LoadVar("PARAM_1"))
    CallFunction("EVENT_BEGIN", [INT(9056)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    CallFunction("chr_create", [INT(15), 'chr0009', '', or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_create", [INT(175), 'chr0011', '', or1(or1(INT(4), INT(8)), INT(16))])

    Label("Loc_29")

    JumpWhenFalse("Loc_30", LoadVar("PARAM_0"))
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_00', 'ev_04_14_00_btl_03_00', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_01', 'ev_04_14_00_btl_03_01', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_02', 'ev_04_14_00_btl_03_02', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_03', 'ev_04_14_00_btl_03_03', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_04', 'ev_04_14_00_btl_03_04', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_05', 'ev_04_14_00_btl_03_05', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_06', 'ev_04_14_00_btl_03_06', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_07', 'ev_04_14_00_btl_03_07', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_08', 'ev_04_14_00_btl_03_08', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_09', 'ev_04_14_00_btl_03_09', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_10', 'ev_04_14_00_btl_03_10', INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_04_14_00_btl_03_11', 'ev_04_14_00_btl_03_11', INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3042), 'event/ev3my04_14_00_BTL_12', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3043), 'event/ev3my04_14_00_BTL_10', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3044), 'event/ev3my04_14_00_BTL_02', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3045), 'event/ev3my04_14_00_BTL_11', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3046), 'event/ev3my04_14_00_BTL_13', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3047), 'event/ev3my04_14_00_BTL_14', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3048), 'event/ev3my04_14_00_BTL_08', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3049), 'event/ev3my04_14_00_BTL_20', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3050), 'event/ev3prologue_40', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3051), 'event/ev3my04_14_00_BTL_15', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3052), 'event/ev3my04_14_00_BTL_16', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3053), 'event/ev3my04_14_00_BTL_17', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3054), 'event/ev3my04_14_00_BTL_18', INT(1)])

    Label("Loc_30")

    JumpWhenFalse("Loc_31", or2(equal(LoadVar("PARAM_1"), INT(0)), equal(LoadVar("PARAM_0"), INT(1))))
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_31")

    CallFunction("chr_create", [INT(40602), 'e40rok10b', '', or1(or1(or1(INT(8), INT(4)), INT(16)), INT(2))])
    CallFunction("chr_set_flag", [INT(15), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(175), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("event_maya_scene_attach_camera", ['gameCamera', INT(0), INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(15), 'Game_Point0', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(175), 'Game_Point1', INT(0)])
    CallFunction("event_maya_scene_attach_chr", [INT(40602), 'Game_Point3', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(15), FLOAT(0.7999999523162842), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(175), FLOAT(0.7999999523162842), FLOAT(0.0), '', INT(0)])
    CallFunction("chr_set_light_rot", [INT(239), INT(150), FLOAT(0.0), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(42158), FLOAT(-12.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    AssignVar("VAR_2", 'カット00_グレンデルが競り合いで負ける')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_00', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_00', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_00', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(542), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightFoot', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41025), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(552), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(552), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_speed", [INT(65535), INT(552), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(25), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3049), INT(548), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(548), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41473), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(38), INT(0)])
    CallFunction("sound_play_se", [INT(41218), FLOAT(-3.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(45), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3042), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(541), INT(15), INT(0), FLOAT(-0.19999998807907104), INT(0), INT(0), INT(130), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(-2.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41126), FLOAT(-4.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(50), INT(0)])
    CallFunction("set_game_speed", [FLOAT(0.04999999701976776), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.009999997913837433)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.19999998807907104), INT(1), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(72), INT(0)])
    CallFunction("chr_set_flag", [INT(175), INT(2)])
    CallFunction("effect_play", [INT(65535), INT(3044), INT(543), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(543), INT(175), INT(0), FLOAT(0.0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(-3.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(548), INT(0), FLOAT(0.0)])
    AssignVar("VAR_2", 'カット01_追い打ちをするシャダイ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_01', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_01', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_01', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(544), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(20), INT(0)])
    CallFunction("sound_play_se", [INT(41082), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41039), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.8499999046325684), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41240), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(48), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3044), INT(543), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(543), INT(175), FLOAT(1.5), FLOAT(0.0), INT(0), INT(0), INT(-90), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41567), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41568), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(542), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'LeftHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41025), FLOAT(0.0), FLOAT(0.2999999523162842), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット02_回し蹴りで受け流す')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_02', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_02', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_02', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(17), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3048), INT(547), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(547), INT(15), INT(0), INT(0), INT(1), INT(0), INT(50), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(20), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット03_シャダイのエネルギが逸らされる')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_03', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_03', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_03', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(5), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3046), INT(545), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(545), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41268), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41414), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("effect_set_speed", [INT(65535), INT(545), FLOAT(0.5), INT(0), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("chr_reset_flag", [INT(40602), INT(2)])
    CallFunction("sound_stop_se", [INT(41268), INT(1)])
    AssignVar("VAR_2", 'カット04_そのままグレンデルが反撃')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_04', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_04', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_04', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(552), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(552), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("effect_set_speed", [INT(65535), INT(552), FLOAT(1.1999998092651367), INT(0), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(30), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3047), INT(546), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(546), INT(15), FLOAT(-0.09999999403953552), INT(0), INT(2), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41109), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41049), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(35), INT(0)])
    Command("Cmd_text_06", [INT(175), INT(14), INT(15), 'Guh...!', INT(11), INT(43687)])
    CallFunction("set_game_speed", [FLOAT(0.2999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.019999995827674866)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.09999999403953552), INT(1), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(45), INT(0)])
    CallFunction("sound_play_se", [INT(41172), FLOAT(2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41173), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41215), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(545), INT(0), FLOAT(0.0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("chr_release", [INT(40602)])
    AssignVar("VAR_2", 'カット05_吹っ飛ばされるシャダイ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_05', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_05', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_05', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("chr_wait_animeclip_frame", [INT(175), INT(38), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3045), INT(544), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(544), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_stop_se", [INT(41215), INT(1)])
    CallFunction("sound_play_se", [INT(41103), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41376), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(43), INT(0)])
    CallFunction("sound_play_se", [INT(41376), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(1.299999713897705), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41048), FLOAT(0.0), FLOAT(0.09999999403953552), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(50), INT(0)])
    CallFunction("sound_play_se", [INT(41042), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(60), INT(0)])
    CallFunction("chr_reset_flag", [INT(15), INT(2)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3048), INT(547), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(547), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), '', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("set_game_speed", [FLOAT(0.5), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.19999998807907104), INT(1), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット06_予想外の速さに反応が遅れるシャダイ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_06', INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_06', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット07_借りは返すぜ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_07', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_07', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(552), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(552), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'LeftHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41177), FLOAT(-4.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    Command("Cmd_text_06", [INT(15), INT(14), INT(15), '<S5>Hora do troco... <w1000>Toma essa!', INT(11), INT(43688)])
    CallFunction("wait_f", [INT(30)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("chr_set_light_rot", [INT(100), INT(150), FLOAT(0.0), INT(0), INT(-1)])
    AssignVar("VAR_2", 'カット08_強烈な一撃を喰らうシャダイ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_08', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_08', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_08', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(41050), FLOAT(0.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(10), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3052), INT(551), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform_chr", [INT(65535), INT(551), INT(15), INT(0), FLOAT(-0.19999998807907104), INT(0), INT(0), INT(130), INT(0), INT(1), INT(1), INT(1), '', INT(3)])
    CallFunction("sound_play_se", [INT(41163), FLOAT(-4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41126), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3054), INT(553), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(553), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'Head', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(60), INT(0)])
    CallFunction("mes_message_close", [INT(65535), INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット09_シフトホールを生みだすシャダイ')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(0), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_09', INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_09', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(41073), FLOAT(-7.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(30), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3051), INT(550), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(550), INT(175), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(INT(3), INT(256))])
    CallFunction("sound_play_se", [INT(41124), FLOAT(-6.0), INT(0), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41448), FLOAT(-2.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット10_グレンデルがダブルスレッジハンマー')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_10', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_10', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3053), INT(552), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_chr", [INT(65535), INT(552), INT(15), INT(0), INT(0), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1), 'RightHand_Point', or1(or1(INT(3), INT(256)), INT(1024))])
    CallFunction("sound_play_se", [INT(41473), FLOAT(2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.1999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41168), FLOAT(2.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    AssignVar("VAR_2", 'カット11_転移するシャダイとグレンデル')
    POP2(1)
    CallFunction("MayaEvent04_14_00_btl_03_ChrDisp", [INT(15), INT(175), INT(1), INT(1)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_04_14_00_btl_03_11', INT(0)])
    CallFunction("chr_play_animeclip", [INT(15), 'ev_04_14_00_btl_03_11', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_play_animeclip", [INT(175), 'ev_04_14_00_btl_03_11', FLOAT(0.0), INT(2), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [INT(15), INT(1), INT(1)])
    CallFunction("chr_reset_dynamic_bone", [INT(175), INT(1), INT(1)])
    CallFunction("sound_play_se", [INT(41173), FLOAT(2.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(0.6999998092651367), INT(-1), INT(0), INT(-1)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(15), INT(0)])
    CallFunction("effect_detach", [INT(65535), INT(550)])
    CallFunction("chr_set_alpha", [INT(15), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_alpha", [INT(175), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("set_game_speed", [FLOAT(0.09999999403953552), FLOAT(0.09999999403953552), INT(3), INT(0)])
    CallFunction("wait_f", [INT(2)])
    CallFunction("sound_play_se", [INT(41281), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41125), FLOAT(8.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.09999999403953552), INT(3), INT(0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(80), INT(0)])
    CallFunction("sound_play_se", [INT(41259), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_play_se", [INT(41124), FLOAT(0.0), INT(0), FLOAT(0.0), FLOAT(0.7999999523162842), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(41173), FLOAT(0.2999999523162842)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(110), INT(0)])
    CallFunction("effect_stop", [INT(65535), INT(550), INT(0), FLOAT(0.0)])
    CallFunction("chr_wait_animeclip_frame", [INT(15), INT(120), INT(0)])
    CallFunction("sound_stop_se", [INT(42158), INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("event_maya_scene_wait_animeclip", [INT(0)])
    CallFunction("event_maya_scene_detach_camera", [INT(0), INT(1)])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("set_game_speed", [FLOAT(1.0), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])
    CallFunction("effect_release", [INT(65535), INT(3042), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3043), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3044), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3045), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3046), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3047), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3048), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3049), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3050), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3051), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3052), INT(0)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(0)])
    CallFunction("chr_reset_light_rot", [INT(-1)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(15), FLOAT(1.0), FLOAT(0.2999999523162842), '', INT(0)])
    CallFunction("chr_set_dynamic_bone_influence", [INT(175), FLOAT(1.0), FLOAT(0.2999999523162842), '', INT(0)])
    JumpWhenFalse("Loc_32", LoadVar("PARAM_1"))
    CallFunction("debug_wait", [])
    CallFunction("chr_release", [INT(15)])
    CallFunction("chr_release", [INT(175)])
    CallFunction("chr_reset_flag", [INT(65533), INT(2)])

    Label("Loc_32")

    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18b57
    set_current_function("MayaEvent04_14_00_btl_03_ChrDisp")
    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions MayaEvent04_14_00_btl_03_ChrDisp

    JumpWhenFalse("Loc_33", LoadVar("PARAM_1"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_3"), INT(2)])
    JUMP('Loc_34')

    Label("Loc_33")

    CallFunction("chr_set_flag", [LoadVar("PARAM_3"), INT(2)])

    Label("Loc_34")

    JumpWhenFalse("Loc_35", LoadVar("PARAM_0"))
    CallFunction("chr_reset_flag", [LoadVar("PARAM_2"), INT(2)])
    JUMP('Loc_36')

    Label("Loc_35")

    CallFunction("chr_set_flag", [LoadVar("PARAM_2"), INT(2)])

    Label("Loc_36")

    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18be8
    set_current_function("EV_04_14_00_BTL_Retry")
    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(1064), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL_Retry

    CallFunction("EVENT_NEXT", [INT(1064), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18c0c
    set_current_function("AV_BTL_34_0008")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1450), UNDEF(0x0)],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(2190), UNDEF(0x0)],
    )

#Instructions AV_BTL_34_0008

    CallFunction("flag", [INT(1450)])
    JumpWhenFalse("Loc_37", LoadResult(0))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_37")

    CallFunction("game_is_zoc", [])
    JumpWhenFalse("Loc_38", isfalse(LoadResult(0)))
    AssignVar("VAR_0", INT(0))
    STORE32(0)
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_38")

    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_39", LoadResult(0))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_39")

    AssignVar("VAR_0", Load32(0))
    CallFunction("get_deltatime", [INT(1)])
    AssignVar("VAR_0", add(TopVar("VAR_0"), LoadResult(0)))
    STORE32(0)
    JumpWhenFalse("Loc_40", lowerthan(Load32(0), FLOAT(1.0)))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_40")

    CallFunction("avoice_play", [INT(2190), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ce1
    set_current_function("AV_BTL_34_0009")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32475), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(32476), UNDEF(0x0)],
    )

    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [INT(1451), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(175), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), 'event/ev3my04_14_00_BTL_23', UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(-2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3001), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(-15), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(2191), UNDEF(0x0)],
    )

#Instructions AV_BTL_34_0009

    CallFunction("flag", [INT(32475)])
    AssignVar("VAR_0", isfalse(LoadResult(0)))
    CallFunction("flag", [INT(32476)])
    JumpWhenFalse("Loc_41", or3(TopVar("VAR_0"), LoadResult(0)))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_41")

    CallFunction("flag", [INT(1451)])
    JumpWhenFalse("Loc_42", LoadResult(0))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_42")

    CallFunction("avoice_is_play", [INT(0)])
    JumpWhenFalse("Loc_43", LoadResult(0))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_43")

    CallFunction("chr_info", [INT(175), INT(10)])
    JumpWhenFalse("Loc_44", greaterthan(LoadResult(0), FLOAT(0.19999998807907104)))
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    Label("Loc_44")

    JumpWhenFalse("Loc_45", equal(Load32(2), INT(0)))
    CallFunction("effect_load", [INT(65535), INT(3001), 'event/ev3my04_14_00_BTL_23', INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3001), INT(-2), INT(0), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(-2), INT(0), INT(2), INT(0), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_release", [INT(65535), INT(3001), INT(1)])
    AssignVar("VAR_0", INT(1))
    STORE32(2)
    JUMP('Loc_46')

    Label("Loc_45")

    JumpWhenFalse("Loc_47", equal(Load32(2), INT(1)))
    AssignVar("VAR_0", Load32(1))
    CallFunction("get_deltatime", [INT(1)])
    AssignVar("VAR_0", add(TopVar("VAR_0"), LoadResult(0)))
    STORE32(1)
    JumpWhenFalse("Loc_48", greaterthan(Load32(1), FLOAT(0.5)))
    CallFunction("camera_pitch", [INT(-15), FLOAT(1.0), INT(3), INT(-1)])
    AssignVar("VAR_0", INT(0))
    STORE32(1)
    AssignVar("VAR_0", INT(2))
    STORE32(2)

    Label("Loc_48")

    JUMP('Loc_46')

    Label("Loc_47")

    JumpWhenFalse("Loc_46", equal(Load32(2), INT(2)))
    AssignVar("VAR_0", Load32(1))
    CallFunction("get_deltatime", [INT(1)])
    AssignVar("VAR_0", add(TopVar("VAR_0"), LoadResult(0)))
    STORE32(1)
    JumpWhenFalse("Loc_46", greaterthan(Load32(1), FLOAT(2.0)))
    CallFunction("avoice_play", [INT(2191), INT(0)])

    Label("Loc_46")

    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18f76
    set_current_function("BreakObjRespawn")
#Instructions BreakObjRespawn

    AssignVar("VAR_0", INT(1))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18f7f
    set_current_function("EV_04_14_00_BTL_FlagSet")
    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(85), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(85), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL_FlagSet

    CallFunction("set_flag", [INT(14)])
    CallFunction("set_flag", [INT(114)])
    CallFunction("set_flag", [INT(85)])
    CallFunction("set_flag", [INT(86)])
    CallFunction("set_flag", [INT(90)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ff1
    set_current_function("EV_04_14_00_BTL_FlagReset")
    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(85), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(85), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(86), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [INT(90), UNDEF(0x0)],
    )

#Instructions EV_04_14_00_BTL_FlagReset

    CallFunction("reset_flag", [INT(14)])
    CallFunction("reset_flag", [INT(114)])
    CallFunction("reset_flag", [INT(85)])
    CallFunction("reset_flag", [INT(86)])
    CallFunction("reset_flag", [INT(90)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()